"""
Hand-built Gallery Zero (180x246), the Underdark raid under Kael's Bastion (claude/raid_tier1_design.md).

The Crimson Codex dug under their own town for three years looking for where the Underdark came from. Dig Site Zero
went deeper than any of the others, and one shift it broke through the floor into a room somebody had built. The crew
didn't come back up. The Codex sealed the shaft with a ward they call the Breach Seal and wrote the place off.

REBUILT 23 Dec 2026 (Kyle: "We can rework these raids and raid zones properly", and before it "All raids should always be
built with EXCELLENT care....They shouldn't look identical to Dungeons"), on the kit the rebuilt dungeons use.

THE LOCK. The dig broke in through the top of it, and nobody who's been down has seen the whole of it from above: the halls
are the inside of one enormous lock. The Mosaic Hall, the Lattice Gallery and the Keeper's Antechamber are its ward, bent
round in a ring. The Mirror Hall is the round of the keyhole and the Long Stair is the slot of it, widening as it goes
down, and it comes out at the Inner Door.

What you'd tell a friend: the whole of the last shift is stood on the Long Stair in a line, grown into the crystal, and
every one of them's facing the door. They were queueing to go in. And the door's stood by itself in the middle of the floor:
you can walk all the way round it, and there's nothing behind it.

  THE DIG        ragged, timbered and lit with the Codex's own lamps: the Shaft Foot, the Lower Workings west of it, the
                 dead straight Survey Cut east of it, and the Cave-In below, where Overseer Sannoreth is
  THE BREACH     a square hole somebody cut, with the Doorwatch Colossus still stood in it
  THE HALLS      the ring, both ways round, with a back door off each arm into the Mirror Hall. The Counterpart is on its
                 island. The two arms run on past their doors to a room each
  THE THRESHOLD  the Long Stair, the Kept Rooms off both sides of it, and the Hinge at the Inner Door

Trash is authored pack by pack and isn't padded: the raid's packs are its set pieces.

HARD CONTRACTS (world/portal_manager.py)
  the Shaft Foot's stair (90, 0) <-> Kael's Bastion, the dig scaffold in Gallery One (82, 69); arrive (90, 6)
  the fast way out past the Hinge (136, 222) -> Kael's Bastion
THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Gallery Zero"
FLOORS = (NAME,)
REGION = "The Crystalline Underdark"           # its parent, as the Hollow Geode and the Deep Bloom have
BAKED = "assets/tiles/underdark/baked_gallery_zero"
STAIR_UP, START, FAST_EXIT = (90, 0), (90, 6), (136, 222)
GZ, UD = "gallery_zero/ground/gz_", "underdark/materials/ud_"

#: the lock: its middle, and the ring's inner and outer edge
CX, CY, R0, R1 = 90, 138, 51, 65


def at(deg, r):
    """A spot on the ring: degrees clockwise from the top."""
    a = math.radians(deg)
    return int(round(CX + r * math.sin(a))), int(round(CY - r * math.cos(a)))


def arc(d0, d1, r0=R0, r1=R1, step=6):
    ds = [d0 + (d1 - d0) * i / max(1, round(abs(d1 - d0) / step)) for i in range(max(1, round(abs(d1 - d0) / step)) + 1)]
    return poly(*[at(d, r1) for d in ds], *[at(d, r0) for d in reversed(ds)])


def box(d0, d1, r0=R0, r1=R1):
    pts = [at(d0 + (d1 - d0) * i / 12, r) for i in range(13) for r in (r0, r1)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


#: the last shift, in their queue down the west side of the Long Stair, and the ones who'd got as far as the door
_QUEUE = [("gz_crystal_crewman", x, y, 5, "core") for x, y in ((80, 168), (79, 174), (78, 180), (77, 186), (76, 192), (75, 198),
                                                                (76, 205))]
_PILLARS = [("gz_mosaic_pillar_broken" if d in (-22, 38) else "gz_mosaic_pillar", *at(d, r), 5, "core")
            for d in (-52, -37, -22, 22, 38, 52) for r in (R0 + 3, R1 - 2)]
_LATTICE = [("gz_lattice_obelisk", *at(d, r), 5, "core") for d in (-70, -82, -100, -112) for r in (R0 + 3, R1 - 3)]
_KEEPERS = [("gz_guardian_statue", *at(d, R1 - 2), 6, "core") for d in (70, 82, 100, 112)] + \
           [("gz_bronze_brazier", *at(d, R0 + 3), 4, "core") for d in (70, 82, 100, 112)]
_RING = [("gz_mirror_monolith", int(CX + 26 * math.sin(math.radians(d))), int(116 - 22 * math.cos(math.radians(d))), 5, "core")
         for d in (35, 62, 118, 142, 218, 242, 298, 325)]

PLAN = dict(
    region=REGION, slug="gallery_zero", baked=BAKED, seed=671, size=(180, 246), door=STAIR_UP, start=START,
    more_doors=[FAST_EXIT],
    desc="Dig Site Zero, under Kael's Bastion: the Codex's last dig, and the ancient halls it broke into. Every step down "
         "is older than the one before it.",
    rooms={
        # ---------------------------------------------------------------- the Dig
        "The Shaft Foot": room(lobes((90, 14, 21, 11)), "boards", "wall_dig", []),
        "The Lower Workings": room(lobes((46, 14, 13, 9), (20, 24, 13, 10), (40, 42, 14, 10), (17, 56, 12, 9)), "mud", "wall_dig", []),
        "The Survey Cut": room(rect(120, 22, 174, 33), "boards", "wall_dig", []),
        "_bays": room(rect(126, 10, 136, 21), "gravel", "wall_dig", []),
        "_bays2": room(rect(156, 10, 166, 21), "gravel", "wall_dig", []),
        "_bays3": room(rect(141, 34, 151, 45), "gravel", "wall_dig", []),
        "The Cave-In": room(lobes((90, 45, 25, 12), (70, 50, 13, 9), (112, 41, 13, 8)), "crystal", "wall_vein", []),
        "_slump": room(lobes((84, 50, 9, 5), (71, 47, 8, 6), (109, 39, 9, 5)), "mud", "wall_vein", []),
        "_bared": room(lobes((98, 42, 9, 4), (66, 53, 7, 3), (112, 45, 6, 3)), "gravel", "wall_vein", []),
        # ---------------------------------------------------------------- the Breach
        "The Breach": room(rect(76, 61, 104, 76), "cut", "wall_cut", []),
        # ---------------------------------------------------------------- the Halls: the lock's ward
        "The Mosaic Hall": room(arc(-62, 62), "mosaic", "wall_cut", []),
        "_worn": room(lobes((*at(-46, 58), 9, 5), (*at(-14, 58), 8, 5), (*at(27, 59), 10, 5), (*at(56, 58), 6, 6)), "worn", "wall_cut", []),
        "_dust": room(lobes((*at(-44, 60), 4, 3), (*at(29, 60), 5, 3)), "dust", "wall_cut", []),
        "The Lattice Gallery": room(arc(-116, -62), "lattice", "wall_latt", []),
        "The Keeper's Antechamber": room(arc(62, 116), "bronze", "wall_cut", []),
        "_west_end": room(lobes((*at(-121, 61), 11, 10)), "lattice", "wall_latt", []),
        "_east_end": room(lobes((*at(121, 61), 11, 10)), "bronze", "wall_cut", []),
        # the round of the keyhole, the water in it and the island in the water
        "_under_mirror": room(lobes((CX, 116, 31, 26)), "mirror", "wall_latt", []),
        "_under_water": room(lobes((CX, 116, 20, 16)), "water", "wall_latt", []),
        "_isle": room(lobes((CX, 116, 11, 9)), "mirror", "wall_latt", []),
        # ---------------------------------------------------------------- the Threshold: the slot of it
        "The Long Stair": room(poly((80, 138), (101, 138), (112, 208), (69, 208)), "seam", "wall_seam", []),
        "The Kept Rooms": room(rect(56, 164, 68, 176), "kept", "wall_seam", []),
        "_kept2": room(rect(54, 184, 67, 196), "kept", "wall_seam", []),
        "_kept3": room(rect(112, 164, 124, 176), "kept", "wall_seam", []),
        "_kept4": room(rect(113, 184, 126, 196), "kept", "wall_seam", []),
        "The Inner Door": room(lobes((90, 223, 41, 21)), "seam", "wall_seam", []),
        "_sill": room(lobes((90, 227, 25, 13)), "glyph", "wall_seam", []),
    },
    links=[([(74, 14), (56, 14)], 8, "mud"), ([(38, 17), (26, 22)], 8, "mud"), ([(24, 30), (36, 38)], 8, "mud"),
           ([(32, 46), (22, 54)], 8, "mud"), ([(52, 44), (68, 48)], 9, "mud"),
           ([(106, 16), (122, 26)], 9, "boards"), ([(164, 32), (164, 46), (120, 44)], 8, "gravel"),
           ([(90, 24), (90, 36)], 9, "boards"),
           ([(90, 54), (88, 58), (92, 62), (90, 66)], 9, "breach"),
           ([(90, 74), (90, 82)], 13, "cut"),
           ([(90, 86), (90, 94)], 11, "mosaic"),
           ([(90, 92), (90, 140)], 7, "gold"),
           ([at(-90, 53), (60, 124)], 8, "mirror"), ([at(90, 53), (120, 124)], 8, "mirror"),
           ([(62, 171), (82, 171)], 7, "kept"), ([(60, 191), (80, 191)], 7, "kept"),
           ([(98, 171), (118, 171)], 7, "kept"), ([(100, 191), (120, 191)], 7, "kept"),
           ([(90, 200), (90, 216)], 24, "seam"), ([(122, 222), FAST_EXIT], 6, "seam")],
    floors={"boards": (GZ + "dig_boards", .80), "mud": (GZ + "dig_mud", .92), "gravel": (GZ + "dig_gravel", .84),
            "crystal": (GZ + "crystal_rubble", .84), "breach": (GZ + "breach_edge", .88), "cut": (GZ + "cut_stone", .95),
            "mosaic": (GZ + "mosaic", 1.0), "worn": (GZ + "mosaic_worn", 1.0), "dust": (GZ + "dust_stone", .9), "gold": (GZ + "mosaic_gold", 1.0), "lattice": (GZ + "lattice_floor", .92),
            "bronze": (GZ + "bronze_inlay", 1.05), "mirror": (GZ + "mirror_stone", 1.1), "water": (GZ + "black_water", 1.0),
            "seam": (GZ + "seam_stone", .92), "kept": (GZ + "kept_floor", .95), "glyph": (GZ + "threshold_glyph", 1.1)},
    walls={"wall": (GZ + "dig_rock", .62), "wall_dig": (GZ + "shored_rock", .62), "wall_vein": (GZ + "crystal_vein_rock", .62),
           "wall_cut": (GZ + "cut_wall", .72), "wall_latt": (GZ + "lattice_wall", .70), "wall_seam": (GZ + "seam_wall", .72)},
    solid_floors=("water",), solid_pools=True, pools=[(90, 12, 6, 4, 0)],
    water=(GZ + "breach_edge", .5, GZ + "black_water", .5),
    glows=[("water", (150, 90, 255), 3.0, .40)],
    bosses=[(90, 46, "Overseer Sannoreth"), (90, 116, "The Counterpart"), (90, 233, "The Hinge")], final="The Hinge",
    chests=[(14, 58), at(-124, 62), at(124, 62), (56, 194)],
    areas={"The Mosaic Hall": box(-62, 62), "The Mirror Hall": (59, 90, 121, 142), "The Kept Rooms": (54, 164, 126, 196)},
    packs=[
        # the Dig
        (60, [(46, 13, "Hollowed Digger"), (43, 16, "Hollowed Digger"), (49, 16, "Survey-Golem")]),
        (60, [(19, 24, "Shaft Crawler"), (16, 27, "Shaft Crawler"), (22, 28, "Shaft Crawler")]),
        (60, [(40, 42, "Foreman Remnant"), (36, 45, "Hollowed Digger"), (44, 45, "Hollowed Digger")]),
        (60, [(140, 27, "Survey-Golem"), (144, 29, "Hollowed Digger"), (136, 29, "Hollowed Digger")]),
        (60, [(164, 36, "Shaft Crawler"), (161, 38, "Shaft Crawler"), (165, 41, "Survey-Golem")]),
        # the Breach: the Colossus alone
        (60, [(90, 70, "Doorwatch Colossus")]),
        # the Halls
        (60, [(*at(-30, 58), "Mosaic Sentinel"), (*at(-34, 60), "Mosaic Sentinel"), (*at(-32, 55), "Glass Flutter")]),
        (60, [(*at(30, 58), "Mosaic Sentinel"), (*at(34, 60), "Mosaic Sentinel")]),
        (60, [(*at(-78, 58), "Lattice Warden"), (*at(-74, 60), "Echo Shard"), (*at(-74, 55), "Echo Shard")]),
        (60, [(*at(-108, 58), "Lattice Warden"), (*at(-104, 60), "Echo Shard"), (*at(-104, 55), "Glass Flutter")]),
        (60, [(*at(100, 58), "Antechamber Keeper"), (*at(96, 60), "Glass Flutter"), (*at(96, 55), "Glass Flutter"),
              (*at(104, 60), "Echo Shard")]),
        # the Threshold
        (60, [(90, 158, "Breach Hound"), (95, 159, "Breach Hound"), (87, 161, "Door-Kept"), (93, 162, "Door-Kept")]),
        (60, [(118, 172, "Unfinished Thing"), (114, 173, "Door-Kept"), (120, 174, "Breach Hound")]),
        (60, [(93, 194, "Unfinished Thing"), (90, 197, "Door-Kept"), (96, 197, "Door-Kept")]),
    ],
    edge=[], bits=[],
    dressing=_QUEUE + _PILLARS + _LATTICE + _KEEPERS + _RING + [
        # the Shaft Foot: the headframe over the hole, and everything they'd need for one more shift
        ("gz_shaft_winch", 101, 13, 7, "core"), ("gz_dig_lamp", 78, 9, 5, "core"), ("gz_dig_lamp", 104, 20, 5, "core"),
        ("gz_buckets_rope", 78, 20, 4, "core"), ("gz_tool_rack", 96, 22, 4, "core"), ("ud_dig_scaffold", 80, 24, 6, "core"),
        # the Lower Workings: they followed the seam and it kept going down
        ("gz_pit_props", 40, 9, 4, "core"), ("gz_dig_lamp", 53, 19, 5, "core"), ("gz_ore_cart", 40, 20, 4, "core"),
        ("gz_dig_lamp", 11, 22, 5, "core"), ("gz_cave_in_rubble", 27, 17, 4, "core"), ("gz_ore_cart", 14, 31, 4, "core"),
        ("gz_pit_props", 47, 36, 4, "core"), ("gz_dig_lamp", 33, 38, 5, "core"), ("gz_tool_rack", 48, 49, 4, "core"),
        ("gz_dig_lamp", 24, 60, 5, "core"), ("gz_pit_props", 9, 53, 4, "core"), ("gz_buckets_rope", 21, 51, 4, "core"),
        # the Survey Cut: a tripod in every bay, the same distance apart to the inch
        ("ud_survey_tripod", 131, 15, 5, "core"), ("ud_survey_tripod", 161, 15, 5, "core"), ("ud_survey_tripod", 146, 42, 5, "core"),
        ("ud_specimen_rack", 128, 20, 4, "core"), ("ud_specimen_rack", 158, 20, 4, "core"),
        *[("gz_dig_lamp", x, 26, 5, "core") for x in (124, 139, 154, 169)],
        # the Cave-In: what came down on them
        ("gz_cave_in_rubble", 70, 42, 5, "core"), ("gz_cave_in_rubble", 112, 48, 5, "core"), ("gz_pit_props", 78, 38, 4, "core"),
        ("ud_crystal_violet", 104, 36, 4, "core"), ("ud_crystal_violet", 63, 53, 4, "core"), ("gz_dig_lamp", 118, 37, 5, "core"),
        ("ud_crystal_violet", 104, 54, 4, "core"), ("gz_ore_cart", 77, 56, 4, "core"),
        # the Breach: the first stone anyone built
        ("gz_guardian_statue", 79, 67, 6, "core"), ("gz_guardian_statue", 101, 67, 6, "core"), ("gz_fallen_lintel", 81, 74, 3, "core"),
        ("gz_broken_floor", 99, 74, 4, "core"),
        # the Mosaic Hall
        ("gz_bronze_brazier", 82, 84, 5, "core"), ("gz_bronze_brazier", 98, 84, 5, "core"),
        ("gz_mosaic_fragment", *at(-45, R0 + 4), 5, "core"), ("gz_mosaic_fragment", *at(45, R0 + 4), 5, "core"),
        ("gz_bronze_urn", *at(-58, R1 - 3), 4, "core"), ("gz_bronze_urn", *at(58, R1 - 3), 4, "core"),
        # the two ends of the ring
        ("ud_lattice_growth", *at(-128, 63), 5, "core"), ("gz_floor_seam", *at(-119, 60), 4, False),
        ("gz_offering_basin", *at(90, 60), 5, "core"), ("gz_bronze_urn", *at(128, 64), 4, "core"), ("gz_bronze_urn", *at(116, 53), 4, "core"),
        # the Long Stair, and the Kept Rooms with whoever was here before the crew
        ("gz_bronze_brazier", 101, 150, 5, "core"), ("gz_bronze_brazier", 80, 150, 5, "core"), ("gz_bronze_brazier", 108, 204, 5, "core"),
        ("gz_floor_seam", 92, 180, 5, False), ("gz_floor_seam", 96, 240, 5, False),
        *[("gz_kept_slab", x, y, 5, "core") for x, y in ((58, 168), (62, 168), (66, 168), (57, 188), (61, 188), (114, 168), (118, 168), (122, 168),
                                                        (115, 188), (119, 188), (123, 188))],
        # the Inner Door, shut, stood by itself in the middle of the floor: you can walk all the way round it
        ("gz_inner_door", 90, 225, 17, "core"), ("gz_hinge_pin", 77, 225, 9, "core"), ("gz_hinge_pin", 103, 225, 9, "core"),
        ("gz_bronze_brazier", 70, 236, 6, "core"), ("gz_bronze_brazier", 110, 236, 6, "core"),
        ("gz_kept_slab", 64, 214, 5, "core"), ("gz_kept_slab", 116, 214, 5, "core"),
    ])

KIT = CaveKit("gallery_zero", {NAME: PLAN})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = [spots for _lvl, spots in PLAN["packs"]]
build, generate = KIT.build, KIT.generate


def build_floor(name=NAME):
    return KIT.build(name)


def generate_floor(name=NAME):
    return KIT.generate(name)
