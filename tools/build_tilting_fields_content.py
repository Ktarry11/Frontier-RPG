#!/usr/bin/env python3
"""The Tilting Fields' creatures, rares, the three caves' bosses, encounter tables, loot, gathering and fishing (24-29).
Idempotent.

    PYTHONPATH=. python3 tools/build_tilting_fields_content.py [--dry]

Project doc claude/caelora_24_48_brief.md. Kyle, 14 Dec 2026: "Who's tipping them", and "Have some fun bro! Branch out".

    THE TILTING FIELDS (24-29)
      The Gatefield          the flower farm's pests, and a scarecrow the leaking crystal woke   rare: Old Bulbnose
      Bracewell Isle         the town's island: nothing spawns
      The Long Furrows       the grain belt's vermin, the fair's escaped stock, Gnawers coming up  rare: Champion Hogsworth
      The Leaning Acre       the orchard gone strange on its slope, burrowers in the tear         rare: The Orchard Mother
      The Millwater Isles    the crown's survey: constructs, engineers, the mill's own spirits     rare: Chief Surveyor Ilvo Hask
      The Sinking Pasture    the flock left behind, and the cold coming up from below            rare: The Rimefleece
      The Anchor Yards       the "salvage" crews, their cutters, and the dust bowl's own weather  rare: The Whirling Tithe
      The Seedvault (cave, 24-25)                                                               boss: The Pale Shoot
      Slip Hollow (cave, 26)                                                                    boss: Sapper-Sergeant Rook Hallam
      The Anchor Pit (cave, 28-29), the finale                                                  boss: Master Sapper Venna Crale

SPRITES. Everything stands in on art already drawn, from every set in the game (Kyle: "you can use non caelora textures
and tiles up there"), and names its own for a Fields creature sheet; sprite() takes it the moment it's on disk.

THE NUMBERS are the route's: rares at x1.8, the Pale Shoot and Rook Hallam x2.3, Venna Crale x2.5; ONE item per kill
from four, item level the creature's level + 3 (+ 2 for the Seedvault and Slip Hollow, + 3 for the Anchor Pit).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit  # noqa
from tools.build_return_voyage_content import dmg  # noqa: E402
from tools.build_plaguelands_dungeons_content import stun_hit, heal  # noqa: E402
from tools.build_white_expanse_content import build_loot, fishing  # noqa: E402

RARE_LOOT = ROOT / "data/loot/tilting_fields_rare_loot.json"
CAVE_LOOT = ROOT / "data/loot/tilting_fields_cave_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
TF, TOWN = "The Tilting Fields", "Bracewell"
SEED, SLIP, PIT = "The Seedvault", "Slip Hollow", "The Anchor Pit"
ZONE_LEVELS = {TF: [24, 29], TOWN: [25, 25], SEED: [24, 25], SLIP: [26, 26], PIT: [28, 29]}

#: name -> (template, lo, hi, rare/boss multiplier or None, meant art, stand-in, kit shape, school, [ability names])
ROSTER = {
    # ---- the Gatefield (24-25): the flower farm's pests
    "Bulb-Robbing Hare":       ("beast_fast", 24, 25, None, "tf_bulb_hare", "sk_sky_hare", "beast", "physical",
                                ["Nibble the Bulbs", "Bolt for the Rows", "Nipped"]),
    "Gatefield Kestrel":       ("beast_fast", 24, 25, None, "tf_kestrel", "cw_sunwing_falcon", "beast", "physical",
                                ["Hovering Strike", "Stoop", "Raked"]),
    "Bolted Scarecrow":        ("elemental_bruiser", 24, 25, None, "tf_bolted_scarecrow", "scarecrow_golem",
                                "bruiser", "arcane", ["Straw-Stuffed Fist", "Crow Call", "Startled"]),
    "Tulip Wasp":              ("beast_fast", 24, 25, None, "tf_tulip_wasp", "cs_honeywing_wasp", "beast", "nature",
                                ["Petal Sting", "Swarm the Rows", "Swollen"]),
    # ---- the Long Furrows (24-25): the grain belt's vermin, the fair's stock, the first Gnawers
    "Furrow Boar":             ("beast_large", 24, 25, None, "tf_furrow_boar", "cs_goldcrest_boar", "bruiser",
                                "physical", ["Rooting Tusk", "Trample the Rows", "Gored"]),
    "Grain Weevil":            ("beast_large", 24, 25, None, "tf_grain_weevil", "sk_thistle_beetle", "beast",
                                "nature", ["Bore the Ear", "Burrow in the Sheaf", "Itching"]),
    "Fairground Goat":         ("beast_large", 24, 25, None, "tf_fair_goat", "sk_sky_goat", "bruiser", "physical",
                                ["Headbutt", "Out of the Pen", "Butted"]),
    "Furrow Gnawer":           ("beast_fast", 24, 25, None, "cs_gnawer_scout", "cs_gnawer_scout", "beast",
                                "physical", ["Crystal-Grinding Teeth", "Up Through the Soil", "Chewed"]),
    # ---- the Leaning Acre (25-26): the orchard on its slope, the burrowers in the tear
    "Orchard Mantis":          ("beast_fast", 25, 26, None, "tf_orchard_mantis", "cs_amber_mantis", "beast",
                                "physical", ["Scything Arm", "Still as a Branch", "Lacerated"]),
    "Pearbore Beetle":         ("beast_large", 25, 26, None, "tf_pearbore_beetle", "cs_heartwood_beetle", "bruiser",
                                "nature", ["Boring Mandibles", "Shell Up", "Bored"]),
    "Slipped Root":            ("elemental_bruiser", 25, 26, None, "tf_slipped_root", "cs_root_crawler", "bruiser",
                                "nature", ["Grasping Root", "Tear Free", "Snared"]),
    "Acre Burrower":           ("beast_large", 25, 26, None, "cs_gnawer_burrower", "cs_gnawer_burrower", "bruiser",
                                "physical", ["Shovel-Head", "Undermine", "Buried"]),
    # ---- the Millwater Isles (26-27): the crown's survey, and the mill's own spirits
    "Crown Survey Construct":  ("elemental_bruiser", 26, 27, None, "cs_measuring_construct", "cs_measuring_construct",
                                "warrior", "arcane", ["Measuring Rod", "Take the Reading", "Marked Out"]),
    "Ascendancy Survey-Engineer": ("humanoid_caster", 26, 27, None, "tf_survey_engineer", "ae_engineer", "caster",
                                   "arcane", ["Plumb-Line Bolt", "Chain of Measure", "Measured"]),
    "Sluice Construct":        ("elemental_bruiser", 26, 27, None, "cs_sluice_construct", "cs_sluice_construct",
                                "bruiser", "frost", ["Sluice-Gate Arm", "Open the Race", "Soaked"]),
    "Millrace Wisp":           ("elemental_caster", 26, 27, None, "tf_millrace_wisp", "cs_water_wisp", "caster",
                                "frost", ["Millrace Spray", "Turn the Wheel", "Chilled"]),
    "Lavender Drone":          ("beast_fast", 26, 27, None, "tf_lavender_drone", "wasp", "beast", "nature",
                                ["Lavender Sting", "Hive Alarm", "Drowsy"]),
    # ---- the Sinking Pasture (27-28): the flock left behind, and the cold coming up from below
    "Cloudwool Ram":           ("beast_large", 27, 28, None, "tf_cloudwool_ram", "sk_cloud_sheep", "bruiser",
                                "physical", ["Woolly Charge", "Stamp", "Bowled Over"]),
    "Rime-Matted Ram":         ("beast_large", 27, 28, None, "tf_rime_ram", "ram", "bruiser", "frost",
                                ["Frozen Horns", "Shake off the Rime", "Frostbitten"]),
    "Rime Wisp":               ("elemental_caster", 27, 28, None, "ps_mere_wisp", "ps_mere_wisp", "caster", "frost",
                                ["Cloud-Cold", "Creeping Frost", "Numbed"]),
    "Slide Gnawer":            ("beast_fast", 27, 28, None, "cs_gnawer_climber", "cs_gnawer_climber", "beast",
                                "physical", ["Hooked Legs", "Climb the Slide", "Dragged"]),
    # ---- the Anchor Yards (28-29): the salvage crews, their cutters, the dust bowl's weather
    "Yard Sapper":             ("humanoid_warrior", 28, 29, None, "tf_yard_sapper", "ae_engineer", "warrior",
                                "physical", ["Sapper's Mattock", "Undercut", "Cut Down"]),
    "Anchor Cutter":           ("humanoid_caster", 28, 29, None, "tf_anchor_cutter", "kh_siege_engineer", "caster",
                                "fire", ["Cutting Torch", "Score the Crystal", "Scored"]),
    "Sawblade Cutter":         ("elemental_bruiser", 28, 29, None, "cs_sawblade_construct", "cs_sawblade_construct",
                                "bruiser", "physical", ["Spinning Blade", "Bite Deep", "Sawn"]),
    "Yard Dust Devil":         ("elemental_caster", 28, 29, None, "sc_heap_dust_devil", "sc_heap_dust_devil",
                                "caster", "nature", ["Scouring Grit", "Whirl", "Blinded by Dust"]),
    "Yard Vulture":            ("beast_fast", 28, 29, None, "vulture_2", "vulture_2", "beast", "physical",
                                ["Hooked Beak", "Circle the Pit", "Torn"]),
    # ---- the rares
    "Old Bulbnose":            ("beast_fast", 25, 25, 1.8, "tf_rare_bulbnose", "sk_sky_hare", "rare", "physical",
                                ["Bulb-Stuffed Cheeks", "Through the Hedge", "Tripped", "Forty Years of Tulips"]),
    "Champion Hogsworth":      ("beast_large", 25, 25, 1.8, "tf_rare_hogsworth", "boar_3", "rare", "physical",
                                ["Prize-Winning Bulk", "Blue-Ribbon Charge", "Flattened", "Best in Show"]),
    "The Orchard Mother":      ("beast_fast", 26, 26, 1.8, "tf_rare_orchard_mother", "cs_amber_mantis", "rare",
                                "nature", ["Amber Scythes", "Windfall", "Pinned to the Bark", "The Last Harvest"]),
    "Chief Surveyor Ilvo Hask": ("humanoid_caster", 27, 27, 1.8, "tf_rare_hask", "ae_officer", "rare", "arcane",
                                 ["Survey Bolt", "Mark for Clearance", "Condemned", "By Order of the Crown"]),
    "The Rimefleece":          ("beast_large", 28, 28, 1.8, "tf_rare_rimefleece", "ram", "rare", "frost",
                                ["Ice-Locked Horns", "Avalanche of Wool", "Frozen Fast", "Leader of the Lost Flock"]),
    "The Whirling Tithe":      ("elemental_caster", 29, 29, 1.8, "tf_rare_whirling_tithe", "sc_heap_dust_devil",
                                "rare", "nature", ["Tithe of Grit", "Strip the Topsoil", "Scoured", "What the Wind Took"]),
}
RARES = {n for n, r in ROSTER.items() if r[3]}

#: the caves: trash rolls from each cave's own table; the bosses are pinned by tools/handbuilt_caelora_tilting_fields_caves
SEED_ROSTER = {
    "Seedgrub":                ("beast_large", 24, 25, None, "tf_seedgrub", "cs_blight_grub", "beast", "nature",
                                ["Gorge on Seed", "Curl Up", "Slimed"]),
    "Sprouted Seedling":       ("elemental_bruiser", 24, 25, None, "tf_sprouted_seedling", "cs_root_spawn", "bruiser",
                                "nature", ["Pale Tendril", "Root Down", "Tangled"]),
    "Seedvault Borer":         ("beast_fast", 24, 25, None, "cs_gnawer_root_borer", "cs_gnawer_root_borer", "beast",
                                "physical", ["Through the Drawers", "Gnaw", "Chewed"]),
    "Cold-Store Wisp":         ("elemental_caster", 24, 25, None, "tf_cold_store_wisp", "cs_downward_wisp", "caster",
                                "frost", ["Cold-Store Breath", "Keep It Fresh", "Chilled"]),
    "The Pale Shoot":          ("elemental_bruiser", 25, 25, 2.3, "tf_boss_pale_shoot", "cs_root_strangler", "boss",
                                "nature", ["Grown in the Dark", "Seed Burst", "Rooted", "A Thousand Years of Seed"]),
}
SLIP_ROSTER = {
    "Tearline Gnawer":          ("beast_fast", 26, 26, None, "cs_gnawer_drone", "cs_gnawer_drone", "beast", "physical",
                                ["Crystal-Grinding Teeth", "Down the Crack", "Chewed"]),
    "Seam Bat":                ("beast_fast", 26, 26, None, "cs_shardlight_bat", "cs_shardlight_bat", "beast",
                                "arcane", ["Crystal Shriek", "Flit", "Dazed"]),
    "Upturned Root":           ("elemental_bruiser", 26, 26, None, "tf_upturned_root", "cs_root_crawler", "bruiser",
                                "nature", ["Hanging Root", "Drop from the Ceiling", "Snared"]),
    "Post Sapper":             ("humanoid_warrior", 26, 26, None, "tf_yard_sapper", "ae_engineer", "warrior",
                                "physical", ["Sapper's Mattock", "Clean Cut", "Cut Down"]),
    "Sapper-Sergeant Rook Hallam": ("humanoid_warrior", 26, 26, 2.3, "tf_boss_rook_hallam", "kh_siege_engineer",
                                    "boss", "physical", ["Sergeant's Pick", "Bring the Roof Down", "Buried",
                                                         "Orders Are Orders"]),
}
PIT_ROSTER = {
    "Pit Sapper":              ("humanoid_warrior", 28, 29, None, "tf_yard_sapper", "ae_engineer", "warrior",
                                "physical", ["Sapper's Mattock", "Undercut", "Cut Down"]),
    "Pit Cutter Construct":    ("elemental_bruiser", 28, 29, None, "cs_sawblade_construct", "cs_sawblade_construct",
                                "bruiser", "physical", ["Spinning Blade", "Bite the Root", "Sawn"]),
    "Pit Gravity Binder":      ("humanoid_caster", 28, 29, None, "ae_gravity_binder", "ae_gravity_binder", "caster",
                                "arcane", ["Weight of the Root", "Gravity Well", "Leaden"]),
    "Pit Legionary":           ("humanoid_warrior", 28, 29, None, "ae_legionary", "ae_legionary", "warrior",
                                "physical", ["Sunburst Blade", "Shield Line", "Drilled Stance"]),
    "Master Sapper Venna Crale": ("humanoid_caster", 29, 29, 2.5, "tf_boss_venna_crale", "ab_drillmaster", "boss",
                                  "fire", ["Anchor-Saw", "Cut the Root", "Held in the Pull", "Sink It"]),
}
CAVE_ROSTERS = {SEED: SEED_ROSTER, SLIP: SLIP_ROSTER, PIT: PIT_ROSTER}
CAVE_BOSSES = {cave: {n for n, r in roster.items() if r[3]} for cave, roster in CAVE_ROSTERS.items()}
ALL = {**ROSTER, **SEED_ROSTER, **SLIP_ROSTER, **PIT_ROSTER}


def sprite(name):
    meant, standin = ALL[name][4], ALL[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


RULES_START = "    # THE TILTING FIELDS (generated by tools/build_tilting_fields_content.py; do not edit by hand)\n"
RULES_END = "    # END THE TILTING FIELDS\n"


def write_sprite_rules():
    import re
    from tools import build_crownlands_content as CLC
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower()).replace(chr(34), chr(92) + "x22")}$", "{sprite(n)}"),\n' for n in ALL) + RULES_END
    if RULES_START in s:
        a = s.index(RULES_START)
        b = s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        anchor = CLC.RULES_START
        assert anchor in s
        s = s.replace(anchor, block + anchor, 1)
    path.write_text(s, encoding="utf-8")


def kit(name):
    """The Canopy's kit shapes, read from this roster; the three cave bosses get their own last turns."""
    saved = GCC.ALL
    GCC.ALL = ALL
    try:
        k = GCC.kit(name)
    finally:
        GCC.ALL = saved
    b = GCC.B(ALL[name][2])
    if name == "The Pale Shoot":
        # it roots you where you stand, feeds on the spilled seed, and at the end bursts every pod in the room
        k.append(stun_hit("Rooted", int(b * 0.5), cooldown=7, school="nature"))
        k.append(heal("Drink the Seed", int(b * 0.7), cooldown=8, school="nature"))
        k.append(dict(dmg("A Thousand Years of Seed", int(b * 1.5), cooldown=99, school="nature", is_aoe=True),
                      hp_below=0.25))
    if name == "Sapper-Sergeant Rook Hallam":
        # he buries you under the rock he's cut, and when he's losing he brings down the post's whole ceiling
        k.append(stun_hit("Buried", int(b * 0.5), cooldown=7, school="physical"))
        k.append(dict(dmg("Bring the Roof Down", int(b * 1.5), cooldown=99, school="physical", is_aoe=True),
                      hp_below=0.25))
    if name == "Master Sapper Venna Crale":
        # she holds you in the anchor's pull, draws on the cut crystal to mend, and at the end cuts the root clean
        # through, sooner than leave it to Bracewell
        k.append(stun_hit("Held in the Pull", int(b * 0.5), cooldown=7, school="arcane"))
        k.append(heal("Drink the Root", int(b * 0.8), cooldown=7, school="arcane"))
        k.append(dict(dmg("Sink It", int(b * 1.6), cooldown=99, school="fire", is_aoe=True), hp_below=0.25))
    return k


TABLES = {
    TF: {
        "open_zone": {"Bulb-Robbing Hare": 3, "Gatefield Kestrel": 2, "Furrow Boar": 2},
        "subzones": {
            "The Gatefield": {"Bulb-Robbing Hare": 5, "Gatefield Kestrel": 4, "Bolted Scarecrow": 3,
                              "Tulip Wasp": 4, "Old Bulbnose": 0},
            "Bracewell Isle": {},
            "The Long Furrows": {"Furrow Boar": 5, "Grain Weevil": 4, "Fairground Goat": 3, "Furrow Gnawer": 3,
                                 "Champion Hogsworth": 0},
            "The Leaning Acre": {"Orchard Mantis": 4, "Pearbore Beetle": 4, "Slipped Root": 3, "Acre Burrower": 3,
                                 "The Orchard Mother": 0},
            "The Millwater Isles": {"Crown Survey Construct": 4, "Ascendancy Survey-Engineer": 3,
                                    "Sluice Construct": 3, "Millrace Wisp": 3, "Lavender Drone": 4,
                                    "Chief Surveyor Ilvo Hask": 0},
            "The Sinking Pasture": {"Cloudwool Ram": 5, "Rime-Matted Ram": 4, "Rime Wisp": 3, "Slide Gnawer": 4,
                                    "The Rimefleece": 0},
            "The Anchor Yards": {"Yard Sapper": 5, "Anchor Cutter": 3, "Sawblade Cutter": 3, "Yard Dust Devil": 3,
                                 "Yard Vulture": 3, "The Whirling Tithe": 0},
        },
    },
}

#: rare or boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Old Bulbnose": [
        ("Bulbnose's Lucky Foot", "trinket", "of the Monkey", None, "agi_physical"),
        ("Tulip-Grower's Gloves", "hands", "of the Physician", ("a", "leather"), "spi_healer"),
        ("Gatefield Toll Cord", "waist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Hare-Quick Boots", "feet", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "Champion Hogsworth": [
        ("Hogsworth's Blue Ribbon", "neck", "of the Bear", None, "str_physical"),
        ("Prize-Pen Breastplate", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Fairground Cudgel", "main_hand", "of the Tiger", ("w", "mace_1h"), "agi_physical"),
        ("Fair Judge's Circlet", "head", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "The Orchard Mother": [
        ("Amber-Wing Mantle", "shoulder", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Pear-Picker's Hook", "main_hand", "of the Monkey", ("w", "dagger"), "agi_physical"),
        ("Orchard Mother's Shell", "off_hand", "of the Bear", ("w", "shield"), "str_physical"),
        ("Windfall Robe", "chest", "of the Physician", ("a", "cloth"), "spi_healer")],
    "Chief Surveyor Ilvo Hask": [
        ("Surveyor's Plumb Staff", "two_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Chainmeasure Bracers", "wrist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Crown Survey Seal", "ring", "of the Physician", None, "spi_healer"),
        ("Hask's Measuring Gauntlets", "hands", "of the Bear", ("a", "plate"), "str_physical")],
    "The Rimefleece": [
        ("Rimefleece Cloak", "back", "of the Bear", None, "str_physical"),
        ("Frostbitten Shepherd's Crook", "two_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Ram-Horn Helm", "head", "of the Tiger", ("a", "mail"), "agi_physical"),
        ("Woolwrapped Leggings", "legs", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "The Whirling Tithe": [
        ("Dustbowl Wraps", "hands", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Tithe-Wind Pendant", "neck", "of the Wolf", None, "agi_int_hybrid"),
        ("Scoured Plate Greaves", "legs", "of the Champion", ("a", "plate"), "str_physical"),
        ("Whirlwind Shortbow", "ranged", "of the Monkey", ("w", "bow"), "agi_physical")],
}
CAVE_POOLS = {
    "The Pale Shoot": [
        ("Seedvault Keeper's Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Sprouting Girdle", "waist", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Cold-Store Gauntlets", "hands", "of the Bear", ("a", "mail"), "str_physical"),
        ("Thousand-Year Seed", "trinket", "of the Physician", None, "spi_healer")],
    "Sapper-Sergeant Rook Hallam": [
        ("Sapper-Sergeant's Pick", "two_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Hallam's Tool Belt", "waist", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Crack-Walker Boots", "feet", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Cut-Crystal Signet", "ring", "of the Sorcerer", None, "int_caster")],
    "Master Sapper Venna Crale": [
        ("Crale's Anchor-Saw", "two_hand", "of the Champion", ("w", "sword_2h"), "str_physical"),
        ("Master Sapper's Hauberk", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Crale's Sealed Orders", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Root-Crystal Pendant", "neck", "of the Physician", None, "spi_healer")],
}

#: gathering at 24-29: iron, silver and gold, a little coal; liferoot, kingsblood, goldthorn and a little khadgar's
#: whisker; ironbark and goldenleaf off the orchards
NODES = {
    "tilting_fields": {"slots": 20, "active_percent": 0.5, "table": {
        "herb_liferoot": 3, "herb_kingsblood": 2, "herb_goldthorn": 2, "herb_khadgar": 1,
        "ore_iron": 3, "ore_silver": 1, "ore_gold": 1, "ore_coal": 1,
        "wood_ironbark_stump": 2, "wood_goldenleaf_tree": 2}},
}
FISH_LEVELS = {"tilting_fields": (24, 29)}


def check(loot):
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from collections import Counter
    bad = []
    from tools import handbuilt_caelora_tilting_fields as N
    declared = {s[0] for s in N.SUBZONES}
    if set(TABLES[TF]["subzones"]) != declared:
        bad.append(f"{TF}: subzones disagree with the map: {sorted(set(TABLES[TF]['subzones']) ^ declared)}")
    named = set()
    for t in TABLES.values():
        named |= set(t["open_zone"])
        for s in t["subzones"].values():
            named |= set(s or {})
    if named != set(ROSTER) or set(POOLS) != RARES:
        bad.append(f"tables, roster and pools differ: {sorted(named ^ set(ROSTER))} {sorted(set(POOLS) ^ RARES)}")
    from tools import handbuilt_caelora_tilting_fields_caves as CC
    for cave, build, mapped in ((SEED, CC.build_seedvault_full, CC.SEED_BOSSES),
                                (SLIP, CC.build_slip_full, CC.SLIP_BOSSES),
                                (PIT, CC.build_pit_full, CC.PIT_BOSSES)):
        build()
        if set(mapped) != CAVE_BOSSES[cave]:
            bad.append(f"{cave}'s boss differs: map {sorted(mapped)}, roster {sorted(CAVE_BOSSES[cave])}")
    if set(CAVE_POOLS) != set().union(*CAVE_BOSSES.values()):
        bad.append("boss pools and bosses differ")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name in ALL:
        lo, hi = ALL[name][1:3]
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        prev = existing.get(name)
        if prev and list(prev.get("level_range") or [])[:2] != [lo, hi]:
            bad.append(f"{name} is already a different creature in creatures.json")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    import creature_sprites as CS
    for name in ALL:
        if CS.sprite_for(name, ALL[name][0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, ALL[name][0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    rare_loot, rows = build_loot(POOLS, ROSTER, 3, "tfi_")
    seed_loot, srow = build_loot({"The Pale Shoot": CAVE_POOLS["The Pale Shoot"]}, SEED_ROSTER, 2, "tfb_")
    slip_loot, lrow = build_loot({"Sapper-Sergeant Rook Hallam": CAVE_POOLS["Sapper-Sergeant Rook Hallam"]},
                                 SLIP_ROSTER, 2, "tfb_")
    pit_loot, prow = build_loot({"Master Sapper Venna Crale": CAVE_POOLS["Master Sapper Venna Crale"]},
                                PIT_ROSTER, 3, "tfb_")
    cave_loot = {**seed_loot, **slip_loot, **pit_loot}
    bad = check({**rare_loot, **cave_loot}) + loot_audit(rows + srow + lrow + prow)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ALL)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ALL.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ALL}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for zone, table in TABLES.items():
        entry = enc["zones"].setdefault(zone, {})
        entry["name"] = zone
        entry["open_zone"] = {"name": zone, "creatures": dict(table["open_zone"])}
        entry["subzones"] = {s: dict({"name": s, "creatures": dict(c)}, **({"safe": True} if not c else {}))
                             for s, c in table["subzones"].items()}
        entry.setdefault("caves", {}).update(
            {cave: {"name": cave, "creatures": {n: (0 if r[3] else 4) for n, r in roster.items()}}
             for cave, roster in CAVE_ROSTERS.items()})
    GCC._write(ENCOUNTERS, enc, raw)

    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    GCC._write(LEVELS, lv, raw)

    np_path = ROOT / "data/gathering/node_pools.json"
    nd = json.loads(np_path.read_text(encoding="utf-8"))
    nodes = json.loads(json.dumps(NODES))
    for k, (lo, hi) in FISH_LEVELS.items():
        nodes[k]["fishing"] = fishing(lo, hi)
    nd["zones"].update(nodes)
    np_path.write_text(json.dumps(nd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for path, loot, note in (
            (RARE_LOOT, rare_loot, "The Tilting Fields' open-world rares (24-29). ONE item per kill from the rare's "
                                   "four; item_level = the rare's level + 3."),
            (CAVE_LOOT, cave_loot, "Boss loot for the Tilting Fields' caves: the Pale Shoot (the Seedvault, 25, item "
                                   "level + 2), Sapper-Sergeant Rook Hallam (Slip Hollow, 26, + 2) and Master Sapper "
                                   "Venna Crale (the Anchor Pit, 29, + 3). ONE item per kill from the boss's four.")):
        out = {"_notes": note + " Hand-authored in tools/build_tilting_fields_content.py."}
        out.update(loot)
        path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    # onto the game's one curve (the push's own check holds every item to it)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} open-world creatures ({len(RARES)} rares), {len(SEED_ROSTER)} in the Seedvault, "
          f"{len(SLIP_ROSTER)} in Slip Hollow, {len(PIT_ROSTER)} in the Anchor Pit; "
          f"{len(rows) + len(srow) + len(lrow) + len(prow)} items; gathering, fishing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
