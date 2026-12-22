#!/usr/bin/env python3
"""Un'Goro's two dungeons and three caves: creatures, kits, encounter tables, zone levels, boss loot and the Atlas lore.
Idempotent.

    PYTHONPATH=. python3 tools/build_ungoro_deeps_content.py [--dry]

docs/ungoro_brief.md. The maps are tools/handbuilt_ungoro_deeps.py and the fights combat/encounters/ungoro_deeps.py. The
Hall of Sorting has seven bosses and one more on heroic, the Plume's Throat six and one more, and each cave two. Bosses
at x2.5, a dungeon's last at x2.8, a cave's at x2.5 too. LOOT: one item a kill from the boss's four at its level + 3, no
stat line more than twice in a dungeon. The caves' bosses use the same pools of four.

After this: tools/build_atlas_abilities.py, tools/build_collection.py --write.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_dire_maul_content as DMC  # noqa: E402  (the kit helpers and the loot shorthands)
from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools import handbuilt_ungoro_deeps as UD  # noqa: E402
from tools.build_plaguelands_dungeons_content import heal  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg, dot, debuff, buff)
from tools.build_tempest_openworld import enrage, stun  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402

LOOT = ROOT / "data/loot/ungoro_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
HA, TH, SE, HO, PI = UD.HALL, UD.THROAT, UD.SEEP, UD.HOLLOW, UD.PIPES
ALL = UD.FLOORS
FINALS = {f: UD.PLAN[f]["final"] for f in ALL}
HEROIC_ONLY = ("The First Entry", "The Last Eruption")
C, W, B, BF, BL = "humanoid_caster", "humanoid_warrior", "elemental_bruiser", "beast_fast", "beast_large"
EC = "elemental_caster"

#: name -> (template, lo, hi, boss multiplier or None, sprite, kit shape, school, [ability names], where it lives)
TRASH = {
    "Hall Drone": (EC, 53, 55, None, "ug_sorting_drone", "caster", "arcane", ["Sorting Beam", "Clear the Aisle", "Marked Unknown"], (HA,)),
    "Stone Assessor": (B, 53, 55, None, "titan_stone_keeper", "bruiser", "arcane", ["Tablet Slam", "Order in the Hall", "Assessed"], (HA,)),
    "Held Stalker": (BF, 53, 55, None, "ug_lampless_stalker", "beast", "physical", ["Blind Bite", "Leap at the Sound", "Ragged Wound"], (HA,)),
    "Held Sailback": (BL, 53, 55, None, "ug_diemetradon", "bruiser", "fire", ["Snap", "Sail Flare", "Sunblind"], (HA,)),
    "Cast-Off Chimaera": (BL, 53, 55, None, "fe_chimaera", "beast", "nature", ["Three Bites", "Wing and Horn", "Mixed Venom"], (HA,)),
    "Breach Warrior": (BL, 54, 55, None, "fe_silithid_warrior", "bruiser", "physical", ["Scythe Claw", "Hold the Breach", "Hooked Armour"], (HA,)),
    "Breach Swarmer": (BF, 54, 55, None, "fe_silithid_swarmer", "beast", "nature", ["Dive Sting", "Darting Cut", "Hive Venom"], (HA,)),
    "Throat Cinder": (EC, 52, 55, None, "elemental_fire_1", "caster", "fire", ["Cinder Bolt", "Sparks Off the Wall", "Smouldering"], (TH,)),
    "Throat Slagguard": (B, 52, 55, None, "elemental_fire_2", "bruiser", "fire", ["Molten Swing", "Slag Burst", "Half Set"], (TH,)),
    "Vent Fledgling": (BF, 52, 53, None, "ug_quetzalcoatlus", "beast", "physical", ["Fledgling's Beak", "Clumsy Dive", "Stabbed"], (TH,)),
    "Kiln-Plated Beast": (BL, 53, 54, None, "ug_ankylosaurus", "bruiser", "fire", ["Tail Club", "Ember-Throwing Swing", "Singed Shin"], (TH,)),
    "Burning Tar Crawler": (B, 53, 54, None, "ug_tar_lurker", "bruiser", "fire", ["Lit Hand", "Spitting Tar", "Coated and Lit"], (TH,)),
    "Deep-Dug Worker": (BF, 53, 54, None, "silithid_worker_2", "beast", "nature", ["Mandibles", "Digging Rush", "Acid Dribble"], (TH,)),
    "Deep-Dug Stinger": (BF, 53, 54, None, "wasp", "beast", "nature", ["Sting", "Darting Sting", "Swelling Venom"], (TH,)),
    "Seep Lurker": (B, 49, 50, None, "ug_tar_lurker", "bruiser", "nature", ["Grasping Tar", "Bubbling Heave", "Stuck Boots"], (SE,)),
    "Seep Crawler": (B, 49, 50, None, "ug_tar_beast", "bruiser", "nature", ["Tar Fist", "Splattering Slam", "Coated in Tar"], (SE,)),
    "Tar-Web Spinner": (BF, 49, 50, None, "spider_3", "beast", "nature", ["Fang", "Sticky Pounce", "Spinner's Venom"], (SE,)),
    "Steam Wisp": (EC, 51, 52, None, "elemental_water", "caster", "frost", ["Scalding Jet", "Boiling Burst", "Blistered"], (HO,)),
    "Scald-Shell Crab": (BL, 51, 52, None, "crab_giant_2", "bruiser", "physical", ["Pincer", "Shell Slam", "Pinned"], (HO,)),
    "Hollow Stalker": (BF, 51, 52, None, "ug_lampless_stalker", "beast", "physical", ["Blind Bite", "Out of the Fog", "Ragged Wound"], (HO,)),
    "Glass Crawler": (B, 53, 54, None, "crystal_shardling_1", "bruiser", "arcane", ["Glass Ram", "Ringing Shards", "Glittering Cut"], (PI,)),
    "Pipe Stinger": (BF, 53, 54, None, "cs_honeywing_wasp", "beast", "nature", ["Sting", "Down the Pipe", "Swelling Venom"], (PI,)),
    "Pipe Sailback": (BL, 53, 54, None, "ug_diemetradon", "bruiser", "fire", ["Snap", "Sail Flare", "Sunblind"], (PI,)),
}
ADDS = {
    "The Other Weight": (B, 55, 55, None, "uf_seal_warden", "bruiser", "physical", ["Counterweight", "Swing of the Beam", "Off Balance"], (HA,)),
}
BOSSES_ROSTER = {
    "The Intake Warden": (B, 54, 54, 2.5, "uf_rune_sentry", "boss", "arcane", ["Intake Fist"], (HA,)),
    "Curator Threnn": (C, 54, 54, 2.5, "ug_boss_threnn", "boss", "arcane", ["Lens Ray"], (HA,)),
    "The Discard": (BL, 54, 54, 2.5, "ug_boss_discard", "boss", "nature", ["Whichever Head"], (HA,)),
    "Specimen Forty-One": (BL, 55, 55, 2.5, "fe_chimaera_matriarch", "boss", "physical", ["Caged Bite"], (HA,)),
    "Vanguard Ix'zara": (BL, 55, 55, 2.5, "fe_silithid_ravager", "boss", "nature", ["Vanguard's Scythe"], (HA,)),
    "The Twin Weights": (B, 55, 55, 2.5, "uf_seal_warden", "boss", "physical", ["First Weight"], (HA,)),
    "The Arbiter of Kinds": (B, 55, 55, 2.8, "ug_boss_arbiter", "boss", "arcane", ["Arbiter's Hand"], (HA,)),
    "The First Entry": (B, 55, 55, 2.5, "ae_construct_titan", "boss", "arcane", ["Unfinished Fist"], (HA,)),
    "Cindershriek": (BF, 53, 53, 2.5, "ug_quetzalcoatlus", "boss", "physical", ["Vent-Black Beak"], (TH,)),
    "Blazerunner": (B, 53, 53, 2.5, "elemental_fire_4", "boss", "fire", ["Running Fire"], (TH,)),
    "Magmaplate": (BL, 54, 54, 2.5, "uf_slag_crawler", "boss", "fire", ["Molten Claw"], (TH,)),
    "Smotherpitch": (B, 54, 54, 2.5, "ug_tar_beast", "boss", "nature", ["Burning Pitch"], (TH,)),
    "Hivebreaker Kryzz": (BL, 54, 54, 2.5, "ug_boss_hivebreaker", "boss", "nature", ["Red-Hot Scythe"], (TH,)),
    "The Plume": (B, 55, 55, 2.8, "ug_boss_plume", "boss", "fire", ["White-Hot Hand"], (TH,)),
    "The Last Eruption": (B, 55, 55, 2.5, "golem_stone_3", "boss", "fire", ["Cold Slab"], (TH,)),
    "Old Stickfast": (B, 50, 50, 2.5, "ug_tar_beast", "boss", "nature", ["Black Fist"], (SE,)),
    "The Swallowed": (B, 50, 50, 2.5, "ug_tar_lurker", "boss", "nature", ["Reaching Arm"], (SE,)),
    "Grandmother Simmer": (BL, 52, 52, 2.5, "ug_mossback", "boss", "physical", ["Slow Bite"], (HO,)),
    "Whitescald": (BF, 52, 52, 2.5, "ug_lampless_stalker", "boss", "physical", ["White Claw"], (HO,)),
    "The Glasswing Matron": (BF, 54, 54, 2.5, "tf_tulip_wasp", "boss", "nature", ["Matron's Sting"], (PI,)),
    "Kilnback": (BL, 54, 54, 2.5, "ug_diemetradon", "boss", "fire", ["Hot Jaws"], (PI,)),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def lives_in(name):
    return ROSTER[name][8]


def sprite(name):
    return ROSTER[name][4]


def boss_kit(name):
    """Each boss's own kit. The script's mechanics come on top; no kit name repeats a mechanic's."""
    lvl = ROSTER[name][2]
    b = GCC.B(lvl)
    basic, s = ROSTER[name][7][0], ROSTER[name][6]

    def hit(n, x, cd, sc=None, aoe=False):
        kw = {"school": sc} if sc else {}
        return dmg(n, int(b * x), cooldown=cd, is_aoe=True, **kw) if aoe else dmg(n, int(b * x), cooldown=cd, **kw)

    def bleed(n, sc=None, kind="bleed"):
        return dot(n, int(b * .3), 4, 3, dispel_type=kind, **({"school": sc} if sc else {}))

    def last_stand(n, x, sc=None):
        return dict(hit(n, x, 99, sc, True), hp_below=0.25)

    def call(ability, creature, casts=4):
        return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                    summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": 1,
                            "level_offset": -1, "max_alive": 2, "max_casts": casts})

    K = {
        "The Intake Warden": [hit("Rubber Stamp", 1.5, 4), hit("Next, Please", .6, 5, "arcane", True),
                              buff("Behind the Counter", 7, 2, {"armor": 22 * lvl})],
        "Curator Threnn": [hit("Pin Through the Wing", 1.5, 4), debuff("Wrong Label", 6, 2, {"intellect": -2 * lvl}, school="arcane"),
                           heal("Consult the Notes", int(b * 1.1), cooldown=8, school="arcane"),
                           hit("Shattered Shelf", .6, 5, "arcane", True)],
        "The Discard": [hit("Somebody's Horns", 1.6, 4), bleed("Somebody's Claws"), hit("Every Mouth at Once", .6, 5, "nature", True),
                        enrage("Thrown Away", int(b * .25))],
        "Specimen Forty-One": [hit("Lion's Share", 1.6, 4), hit("Wide Wings", .6, 5, None, True), bleed("Glass in the Paw"),
                               enrage("The Door's Open", int(b * .25))],
        "Vanguard Ix'zara": [hit("First Through the Wall", 1.6, 4), bleed("Barbed Hook", "nature", "poison"),
                             call("Call Up the Swarm", "Breach Swarmer", 2), enrage("Hold the Tunnel", int(b * .25))],
        "The Twin Weights": [hit("Even Hand", 1.5, 4), stun("Weighed Down", int(b * .6), cooldown=6),
                             buff("Counterpoised", 7, 2, {"armor": 22 * lvl})],
        "The Arbiter of Kinds": [hit("Scales of Stone", 1.6, 4), hit("Reading of the List", .65, 5, "arcane", True),
                                 stun("Be Silent", int(b * .6), cooldown=6), last_stand("Empty the Hall", 1.5, "arcane")],
        "The First Entry": [hit("Wrong Number of Fingers", 1.5, 4), hit("Loose Gears", .6, 5, None, True),
                            debuff("Seen Too Early", 6, 2, {"haste": -15}, school="arcane")],
        "Cindershriek": [hit("Spear Beak", 1.6, 4), hit("Wingbeat of Ash", .6, 5, "fire", True), call("Out of the Nest", "Vent Fledgling"),
                         bleed("Stabbed Through")],
        "Blazerunner": [hit("Past You Already", 1.5, 4, "fire"), hit("Wake of Sparks", .6, 5, "fire", True),
                        buff("Never Stands Still", 7, 2, {"dodge": 12})],
        "Magmaplate": [hit("Plate-Edge Charge", 1.6, 4), hit("Shaken Embers", .6, 5, "fire", True),
                       debuff("Scorched Buckles", 6, 2, {"attack_power": -2 * lvl}, school="fire")],
        "Smotherpitch": [hit("Armful of Pitch", 1.5, 4, "fire"), bleed("Hot Drips", "fire", "magic"), hit("Spatter", .6, 5, "nature", True)],
        "Hivebreaker Kryzz": [hit("Split the Rock", 1.6, 4), hit("Lava in the Joints", .6, 5, "fire", True),
                              stun("Pinned to the Floor", int(b * .6), cooldown=6), enrage("Dug Too Deep", int(b * .25))],
        "The Plume": [hit("Fistful of Mountain", 1.6, 4, "fire"), hit("Falling Rock", .65, 5, None, True),
                      debuff("Too Hot to Hold", 6, 2, {"attack_power": -2 * lvl}, school="fire"),
                      last_stand("Everything Underneath", 1.5, "fire")],
        "The Last Eruption": [hit("Basalt Knuckles", 1.6, 4), hit("Cracks in the Chimney", .6, 5, "fire", True),
                              enrage("Awake Again", int(b * .25))],
        "Old Stickfast": [hit("Bone Out of the Tar", 1.5, 4), debuff("Gummed Up", 6, 2, {"haste": -15}, school="nature")],
        "The Swallowed": [hit("Pull of the Pool", 1.5, 4, "nature"), hit("Black Rain", .6, 5, "nature", True)],
        "Grandmother Simmer": [hit("A Very Old Bite", 1.6, 4), heal("Another Hundred Years", int(b * 1.1), cooldown=8, school="nature")],
        "Whitescald": [hit("Heard You Breathing", 1.6, 4), bleed("Long White Scratch"), call("Pack in the Fog", "Hollow Stalker", 3)],
        "The Glasswing Matron": [hit("Twice Stung", 1.6, 4, "nature"), buff("Lost in the Shine", 7, 2, {"dodge": 12})],
        "Kilnback": [hit("Shoulder of Embers", 1.6, 4), hit("Sunburst", .6, 5, "fire", True), enrage("Hot Blood", int(b * .25))],
    }[name]
    first = dmg(basic, int(b * 1.2)) if s == "physical" else dmg(basic, int(b * 1.2), school=s)
    return [first] + K


def kit(name):
    if ROSTER[name][3]:
        return boss_kit(name)
    saved = GCC.ALL
    GCC.ALL = {n: (r[0], r[1], r[2], r[3], r[4], r[4], r[5], r[6], r[7]) for n, r in ROSTER.items()}
    try:
        return GCC.kit(name)
    finally:
        GCC.ALL = saved


S, A, I, H, SI, AI = DMC.S, DMC.A, DMC.I, DMC.H, DMC.SI, DMC.AI
a, w = DMC.a, DMC.w
#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "The Intake Warden": [
        ("Intake Warden's Stamp", "main_hand", "of the Squire", w("mace_1h"), S), ("Queue-Worn Boots", "feet", "of the Falcon", a("leather"), A),
        ("Admission Token", "neck", "of the Hourglass", None, I), ("Grey Counter Vestments", "chest", "of the Prophet", a("cloth"), H)],
    "Curator Threnn": [
        ("Threnn's Labelling Wand", "ranged", "of the Archmage", w("wand"), I), ("Curator's Padded Gloves", "hands", "of the Physician", a("cloth"), H),
        ("Pinboard Bulwark", "off_hand", "of the Stalwart", w("shield"), S), ("Belt of Corked Vials", "waist", "of the Nightstalker", a("leather"), A)],
    "The Discard": [
        ("Somebody's Antlers", "head", "of the Hunt", a("mail"), AI), ("Patchwork Hide Robe", "chest", "of the Grave", a("cloth"), I),
        ("Heap-Pulled Greatbone", "two_hand", "of the Breaker", w("mace_2h"), S), ("Ring of Mismatched Teeth", "ring", "of the Viper", None, A)],
    "Specimen Forty-One": [
        ("Lock of the Forty-First Cell", "trinket", "of the Defender", None, S), ("Unworn Wing-Leather Vest", "chest", "of the Tempest", a("leather"), A),
        ("Cage-Bar Staff", "two_hand", "of the Grove", w("staff"), H), ("Shed Quill Mantle", "shoulder", "of the Stormcaller", a("mail"), I)],
    "Vanguard Ix'zara": [
        ("Ix'zara's Forelimb", "main_hand", "of the Quickblade", w("sword_1h"), A), ("Breachplate Legguards", "legs", "of the Juggernaut", a("plate"), S),
        ("Breach-Amber Signet", "ring", "of the Lifebloom", None, H), ("Tunnel-Dark Cowl", "head", "of the Void", a("cloth"), I)],
    "The Twin Weights": [
        ("The Lighter Weight", "off_hand", "of the Moon", w("tome"), I), ("The Heavier Weight", "main_hand", "of the Vanquisher", w("mace_1h"), S),
        ("Beam-Walker's Slippers", "feet", "of the Restorer", a("cloth"), H), ("Counterbalance Girdle", "waist", "of the Marksman", a("mail"), A)],
    "The Arbiter of Kinds": [
        ("Scale-Pan of the Arbiter", "trinket", "of the Oracle", None, H), ("Struck-Out Name", "back", "of the Maelstrom", None, I),
        ("Arbiter's Stone Pauldrons", "shoulder", "of the Crusade", a("plate"), SI), ("Kind-Splitter", "two_hand", "of the Berserker", w("axe_2h"), S)],
    "The First Entry": [
        ("First Page of the List", "off_hand", "of the Spring Tide", w("tome"), H), ("Rough-Draft Gauntlets", "hands", "of the Reaver", a("plate"), S),
        ("Rough-Cut Cuirass", "chest", "of the Longbow", a("mail"), A), ("Prototype Lens", "neck", "of the Necromancer", None, I)],
    "Cindershriek": [
        ("Cindershriek's Beak", "two_hand", "of the Beastmaster", w("polearm"), A), ("Vent-Nest Wraps", "wrist", "of the Phoenix", a("cloth"), H),
        ("Ash-Down Cloak", "back", "of the Quickblade", None, A), ("Soot-Black Greaves", "feet", "of the Champion", a("plate"), S)],
    "Blazerunner": [
        ("Blazerunner's Heel", "trinket", "of the Skirmisher", None, A), ("Scorched Track Leggings", "legs", "of the Pyre", a("cloth"), I),
        ("Lap-Marker Totem", "ranged", "of the Tidecaller", w("totem"), I), ("Fire-Run Pauldrons", "shoulder", "of the Warlord", a("plate"), S)],
    "Magmaplate": [
        ("Plate Off the Beast", "off_hand", "of the Bulwark", w("shield"), S), ("Slag-Studded Jerkin", "chest", "of the Bandit", a("leather"), A),
        ("Warm Stone Pendant", "neck", "of the Hierophant", None, H), ("Molten-Edged Cleaver", "main_hand", "of the Gladiator", w("axe_1h"), S)],
    "Smotherpitch": [
        ("Pitch-Sealed Hood", "head", "of the Witchfire", a("cloth"), I), ("Smotherpitch's Sticky Grips", "hands", "of the Assassin", a("leather"), A),
        ("Seep Censer", "off_hand", "of the Restorer", w("tome"), H), ("Lampblack Band", "ring", "of the Tempest", None, AI)],
    "Hivebreaker Kryzz": [
        ("Kryzz's Red-Hot Scythe", "two_hand", "of the Executioner", w("axe_2h"), S), ("Cooling Chitin Helm", "head", "of the Sharpshooter", a("mail"), A),
        ("Hive-Wax Cord", "waist", "of the Swift Hand", a("cloth"), H), ("Idol of the Broken Wall", "ranged", "of the Hunt", w("idol"), AI)],
    "The Plume": [
        ("Ember of the Open Roof", "trinket", "of the Invoker", None, I), ("Mountainfall Hammer", "main_hand", "of the Prophet", w("mace_1h"), H),
        ("Magma-Set Breastplate", "chest", "of the Soldier", a("plate"), S), ("Crater-Rim Leggings", "legs", "of the Falcon", a("mail"), AI)],
    "The Last Eruption": [
        ("Cold Chimney Fist", "main_hand", "of Rending", w("fist_weapon"), A), ("Basalt Column Staff", "two_hand", "of the Undertow", w("staff"), I),
        ("Older-Than-Iron Girdle", "waist", "of the Ramparts", a("plate"), S), ("Quiet Ash Shroud", "back", "of the Oracle", None, H)],
    "Old Stickfast": [
        ("Tar-Stiff Hauberk", "chest", "of the Marksman", a("mail"), A), ("Stickfast's Thighbone", "main_hand", "of the Berserker", w("mace_1h"), S),
        ("Seep-Slick Mantle", "shoulder", "of the Grave", a("cloth"), I), ("Drip-Worn Ring", "ring", "of the Grove", None, H)],
    "The Swallowed": [
        ("Swallowed Hunter's Rifle", "ranged", "of the Longbow", w("gun"), A), ("Swallowed Knight's Vambraces", "wrist", "of the Squire", a("plate"), S),
        ("Swallowed Scholar's Notes", "off_hand", "of the Mind's Eye", w("tome"), I), ("Swallowed Pilgrim's Sandals", "feet", "of the Physician", a("cloth"), H)],
    "Grandmother Simmer": [
        ("Simmer-Shell Shield", "off_hand", "of the Bulwark", w("shield"), S), ("Mushroom-Cap Cowl", "head", "of the Lifebloom", a("leather"), H),
        ("Bathwater Pearl", "neck", "of the Torrent", None, I), ("Mossback Hide Belt", "waist", "of the Bandit", a("leather"), A)],
    "Whitescald": [
        ("Whitescald's Feeler", "main_hand", "of the Duelist", w("dagger"), A), ("Fogbound Robe", "chest", "of the Hourglass", a("cloth"), I),
        ("Steam-Bleached Gauntlets", "hands", "of the Templar", a("plate"), SI), ("Blind Hunter's Leggings", "legs", "of the Prophet", a("mail"), H)],
    "The Glasswing Matron": [
        ("Matron's Stinger", "main_hand", "of the Viper", w("dagger"), A), ("Glasswing Cape", "back", "of the Moon", None, I),
        ("Singing Glass Pendant", "neck", "of the Physician", None, H), ("Tube-Runner's Breeches", "legs", "of the Falcon", a("leather"), AI)],
    "Kilnback": [
        ("Kilnback Sail Bow", "ranged", "of the Sharpshooter", w("bow"), A), ("Sail-Spine Greatsword", "two_hand", "of the Gladiator", w("sword_2h"), S),
        ("Sunning-Rock Wristguards", "wrist", "of the Champion", a("plate"), S), ("Hot-Blooded Mitts", "hands", "of the Phoenix", a("cloth"), H)],
}

LORE_TEXT = {
    HA: "The Titans built the crater to raise living things in, and this is where they decided which ones to keep. Nobody's "
        "run the hall for longer than there've been people to run it. It switched itself back on when a piece of another "
        "world landed on its roof, and it's been trying to work out where to file everything ever since.",
    TH: "Fire Plume Ridge has smoked for as long as anyone's been able to see it. There's a ring of ledges inside, round a "
        "lake of fire, and something in the lake that breathes. The hive dug into the back of it by accident and hasn't "
        "had the sense to leave.",
    SE: "All the tar in the Lakkari pits comes from somewhere, and it's here. The walls sweat it. Some of what's in this "
        "tunnel was an animal once, and some of it only remembers being one.",
    HO: "It's the warmest place in the crater and the quietest. The scientists wanted to put a bath house in the front of "
        "it, and then they heard something moving about in the steam, and it had already heard them.",
    PI: "The volcano pushed fire through these tunnels long ago and left them lined with black glass. The wind makes them "
        "sing. The wasps like it, and so does the thing that suns itself in the lowest one.",
    "The Intake Warden": "Everything that comes into the hall has to stop here and be counted. The Warden's asked the same "
                         "three questions for longer than there've been answers. It isn't angry with you. It would just "
                         "like you to hold still.",
    "Curator Threnn": "Threnn keeps the ones the Titans decided to keep, in jars, with labels. He's very careful and he's "
                      "never been wrong, because there's nobody left to check. He doesn't have a jar your size, and he's "
                      "started looking for one.",
    "The Discard": "Whatever the Titans didn't want went down the west shaft, and they never asked what happened to it "
                   "after that. It didn't die. It got cold and it got close together, and now it's one thing with a lot of "
                   "opinions.",
    "Specimen Forty-One": "There are forty empty cells on the Locked Row, and then there's this one. Somebody carved a "
                          "warning over the door in very large letters. It's never been outside, and it's been listening "
                          "to the hive dig for a month.",
    "Vanguard Ix'zara": "The silithids came up through the floor of the east pan and the hall let them. The Vanguard was "
                        "first through the hole. The drones step round her as if she's always been on the list.",
    "The Twin Weights": "Two wardens stand on the beam, one at each end of everything the hall has ever decided. They've "
                        "never disagreed. If one of them falls before the other, the whole hall leans, and so does the one "
                        "that's left.",
    "The Arbiter of Kinds": "The Arbiter decides what belongs. It's decided about every fern and fly in the crater, and it's "
                            "looked at the people from Earth and the people from Azeroth and hasn't found the line it "
                            "expected between them. It's thought about it for a long time. It would rather remove the "
                            "question.",
    "The First Entry": "Before the hall sorted anything, somebody had to test it. On a heroic run the door at the end of the "
                       "beam is open, and the first thing the Titans ever put on the scales is still in there. The list "
                       "says it was a mistake, and it's read the list.",
    "Cindershriek": "She came through with the piece of Montana, and she needed somewhere warm for her eggs. She's as tall as "
                    "a giraffe and she can fold herself through a gap you'd have to duck under. She's got four chicks, and "
                    "she doesn't think much of visitors.",
    "Blazerunner": "Blazerunner has been running round the inside of this mountain since before the dwarves named it. He "
                   "leaves a trail and he's fast enough to catch the end of it. People used to come here just to see him "
                   "go past.",
    "Magmaplate": "It sleeps in the lava and the lava's got into its armour. The plates never quite set. It isn't bad "
                  "tempered, but it itches all the time, and you're the right height to scratch on.",
    "Smotherpitch": "A pool of tar rolled down a crack from the Lakkari pits and caught fire on the way. It's been burning "
                    "ever since and it doesn't seem to mind. It hugs, and it doesn't know when to stop.",
    "Hivebreaker Kryzz": "The hive sent its best digger to find a way under the crater, and it went a little too deep. The "
                         "fire got in at the joints and never cooled. It can't go home like this, so it keeps digging.",
    "The Plume": "This is what's been breathing. The Plume sits at the bottom of the mountain with its hands round the roof, "
                 "and it's wanted out for as long as there's been an out. It gets a little further up every time somebody "
                 "wakes it.",
    "The Last Eruption": "The chimney at the back has been cold for so long that there are stalagmites in it. On a heroic run "
                         "somebody's stood up in there. The crater's walls were already old when this went off last, and "
                         "it hasn't finished.",
    "Old Stickfast": "It walked into the tar as something else. Nobody can tell what, because it picks up new bones wherever "
                     "it finds them and it isn't fussy about where they go.",
    "The Swallowed": "Forty years of hunters, pack mules and lost boots have gone into the black pool, and every so often it "
                     "holds one of them up to have a look. The arm isn't an arm. It's just what it's found works best.",
    "Grandmother Simmer": "The Marshals reckon she's nine hundred years old, and she's spent most of it in the same bath. She "
                          "doesn't like cold water, loud voices or being moved.",
    "Whitescald": "It's never seen the sun and it's got no eyes to see it with. It hunts by sound in the thickest of the "
                  "steam, and you'll notice that all the dripping's stopped just before you notice anything else.",
    "The Glasswing Matron": "Every wasp in the pipes is hers. She keeps her young somewhere warm until they're ready to come "
                            "out, and she isn't particular about whether the somewhere is still walking around.",
    "Kilnback": "A sailback lies in the sun to get its blood moving. This one found a lava tube instead, and it's been too "
                  "warm for about eleven years. It hasn't slept, and it isn't going to let you either.",
}

RULES_START = "    # UN'GORO'S DUNGEONS (generated by tools/build_ungoro_deeps_content.py; do not edit by hand)\n"
RULES_END = "    # END UN'GORO'S DUNGEONS\n"


def write_sprite_rules():
    import re
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        i, j = s.index(RULES_START), s.index(RULES_END) + len(RULES_END)
        s = s[:i] + block + s[j:]
    else:
        s = s.replace("_RULES = [\n", "_RULES = [\n" + block, 1)
    path.write_text(s, encoding="utf-8")


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    UD.build_all()
    if UD.SKIPPED:
        bad.append(f"props with no floor: {UD.SKIPPED}")
    if set(UD.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the maps differ from the roster: {sorted(set(UD.BOSSES) ^ set(BOSSES))}")
    for n, (f, _x, _y) in UD.BOSSES.items():
        if f not in lives_in(n):
            bad.append(f"{n} stands in {f} but is rostered to {lives_in(n)}")
    if {n for f in ALL for (_x, _y, n) in UD.PLAN[f]["heroic_bosses"]} != set(HEROIC_ONLY):
        bad.append("the maps' heroic-only bosses aren't HEROIC_ONLY")
    if UD.trash_names() ^ set(TRASH):
        bad.append(f"trash on the maps and the roster differ: {sorted(UD.trash_names() ^ set(TRASH))}")
    for f in ALL:
        for p in UD.trash(f):
            if not (4 if f in UD.DUNGEONS else 3) <= len(p) <= 5:
                bad.append(f"a pack of {len(p)} in {f}")
            for (_x, _y, c, lvl) in p:
                if f not in lives_in(c) or not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                    bad.append(f"{c} at {lvl} in {f} is outside its roster line")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    for n in BOSSES:
        mech = {m.name for m in getattr(SCRIPTED.get(n), "MECHS", []) if m.kind not in ("fixate", "adds")}
        clash = mech & {x["name"] for x in boss_kit(n)}
        if clash:
            bad.append(f"{n}'s kit shares a name with its mechanics, which silences them: {sorted(clash)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    from entities.monster import Monster
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and (prior.get("ability_kit"), prior.get("template")) != (kit_slug(name), r[0]) or \
                prior and abs(prior["level_range"][1] - r[2]) > 2:      # the kit id alone let a namesake through once
            bad.append(f"{name} already exists elsewhere; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        try:
            Monster(name, r[0], r[2])
        except Exception as e:                       # noqa: BLE001
            bad.append(f"{name} doesn't spawn: {type(e).__name__}: {e}"[:200])
    names = [i["name"] for v in loot.values() for i in v]
    bad += [f"duplicate item name: {n}" for n, c in Counter(names).items() if c > 1]
    import glob
    import re
    others = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if not p.endswith("ungoro_boss_loot.json"):
            others.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8", errors="ignore")))
    clash = sorted(set(names) & others)
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    for f in ALL:
        lines = Counter(tuple(sorted({**(i.get("primary_stats") or {}), **(i.get("secondary_stats") or {})}))
                        for b, items in loot.items() if f in lives_in(b) for i in items if i.get("weapon_type") != "shield")
        over = [k for k, c in lines.items() if c > 2]
        if over:
            bad.append(f"{f}: a stat line on more than two pieces: {over}")
    from tools.build_tempest_quests import voice_problems
    for k, t in LORE_TEXT.items():
        bad += [f"lore {k}: {p}" for p in voice_problems(t)]
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    loot, rows = build_loot(POOLS, ROSTER, 3, "ugd_")
    bad = check(loot) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        if name in HEROIC_ONLY:
            e["heroic_only"] = True
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for f in ALL:
        parent = UD.REGION[f]
        caves = enc["zones"].setdefault(parent, {"name": parent}).setdefault("caves", {})
        packs = sorted({m for p in UD.trash(f) for (_x, _y, m, _l) in p})
        order = [n for (_x, _y, n) in UD.PLAN[f]["bosses"] + UD.PLAN[f]["heroic_bosses"]] + \
            [n for n in ADDS if f in lives_in(n)]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in packs}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update({f: list(v) for f, v in UD.LEVELS.items()})
    GCC._write(LEVELS, lv, raw)
    from tools.atlas_lore import write_lore
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for Un'Goro's two dungeons and three caves (49-55). ONE item per kill from the boss's four; "
                      "item_level = boss level + 3. Hand-authored in tools/build_ungoro_deeps_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    for t in ("whole_number_gear.py", "curve_pass.py"):
        subprocess.run([sys.executable, str(ROOT / "tools" / t)], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
