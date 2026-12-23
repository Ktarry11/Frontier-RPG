"""
Hand-built THE EXCLUSION ZONE, levels 57-60: the dungeon under the wheel in Deadwind East, the last T0 token dungeon
(docs/deadwind_brief.md, docs/deadwind_quest_plan.md). Three floors, three maps, one dungeon.

Kyle, 17-18 Nov 2026: "ONLY pripyat as the entrance to the fallout zone dungeon (We need one more dungeon with our last
T0 token - this is it)"; on the 18th he named it the Exclusion Zone, and then: "make the exclusion zone multiple layers
and kind of nuclear reactor mixed with the wheel...make the wheel massive and iconic!"

It's the rupture itself. The tear keeps a copy of everything that dies near it, and it has been reading the people
who came through it too. Under the wheel it grew a copy of the wheel. Under that, it grew the thing the transplants
carry in their heads whenever they look at the wheel: the building behind it, the reactor. Nothing from Earth is down
here, only the shapes, and the deeper you go the better the copy gets.

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: the wheel, whole, lying in black water with a quarter of it broken off; three
volunteers' packs set down in a row at the edge of the Bubbler Pools, and nobody come back for them; and the Foot, which is a foot, toes and all.

THE WHEEL'S SHADOW (200x200), 57-59: the wheel, laid flat underground.
    You climb down into the bottom of the rim and walk it the long way round, three quarters of the circle. Each
    chamber hangs off the rim where a car would hang, and the small alcoves between them are cars too. The last
    quarter has fallen in. From the east chamber the one open spoke runs in to the hub, and the hub is the axle: a
    shaft straight down, ringed with the seep, a stair cut into its island.
        the Crater Floor    the rim's bottom, Deadwind rock: Gristlemaw, a heap of the pass's ogres moving as one
        the Brood           the west chamber, flesh and silk: Broodmother Vexis
        the Stacks          the north chamber, black-glass shelving, every moment the tear kept filed on it:
                            Archivist Nine, Karazhan's librarian at nine ages at once
        the Hanging Cars    the east chamber: the wheel's cars hang from the roof as cages, and the volunteers who
                            went down before the camp knew better made their last camp under them
        the Open Spoke      in from the east chamber to the axle; the other three spokes end against stopped time
        the Axle            the hub: the shaft down, and the stair

THE REACTOR HALL (180x160), 58-60: the building behind the wheel, copied from memory and copied wrong way up.
    The shaft comes down at the north end. The core is a sealed block in the middle, and the only way into it is
    the long way round: west down the turbine hall, east across the flooded basement, north up the roof gallery,
    and in through the breach.
        the Axle's Foot     where the shaft comes down
        the Turbine Hall    a long hall down the west side, its turbines standing in a row like dead engines
        the Bubbler Pools   the flooded basement along the south side, two pools of the seep, and the Glow-Eater,
                            which eats it
        the Ninety Seconds  the east gallery, the reactor's roof copied inside out, graphite where it fell and
                            every blast and scream stopped where it was: the Stopped Man
        the Lid             the core, through the breach. The great round lid stands on its edge, the way it
                            landed, and the stair goes down beside it

THE FOOT (150x150), 59-60: where it all ran down to.
        the Sandfall        the bottom of the shaft, heaped with everything ever dropped down it
        the Steam Corridor  the long way down, three sides round the basement, the melt running beside you in
                            channels toward the middle
        the Elephant's Foot the basement: a lake of the melt, four channels pouring in, and the Wound's Heart on the
                            island in the middle. The fast exit is a ledge on the far side, over a second bridge.

THE NAMES ARE THE LIQUIDATORS'. The Forsaken call the place the Wound and its rooms by what's in them; the transplants
named the rooms after home, the way their parents' generation talked about Reactor Four:
  * the Bubbler Pools: under the reactor were the bubbler pools, and in May 1986 three men waded into the flooded
    basement in the dark to open the valves that drained them, so the core couldn't melt into the water and blow the
    rest of it apart. Halyna's father knew one of them.
  * the Ninety Seconds: the soldiers who cleared the graphite off the reactor roof by hand were given ninety seconds
    each, because that was all the dose a body could take. The liquidators work the gallery the same way, in timed
    shifts, and the Stopped Man is the one who stayed too long.
  * the Lid: the reactor's upper shield, a disc of steel and concrete heavier than a ship, was thrown up by the
    explosion and came down on its edge across the open core.
  * the Sandfall: helicopters dropped thousands of tonnes of sand, clay, lead and boron into the open reactor.
  * the Steam Corridor and the Elephant's Foot: the melted fuel, concrete and sand ran down through the steam
    corridors into the basement and set there, so hot that a few minutes beside it was enough. Kenji gave the
    Wound's Heart the name the first time he saw it.
Nothing from Earth is down here: the names are only words, the way people carry home with them.

The way out is the way you came in, or the fast exit past the Wound's Heart (Kyle, 16 Nov: "make a fast exit from the
dungeon to outside in the open world. prevents people from running back").

Trash comes in packs of four or five (world/dungeon_packs). The creatures, kits and loot are tools/build_deadwind_content.py.

HARD CONTRACTS (world/portal_manager.py)
  (100, 196) on the Wheel's Shadow <-> Deadwind East's wheel (152, 93)
  STAIR_DOWN[SHADOW] (100, 100) <-> STAIR_UP[HALL] (90, 4)
  STAIR_DOWN[HALL] (92, 72) <-> STAIR_UP[FOOT] (75, 2)
  FAST_EXIT (36, 84) on the Foot -> Deadwind East (152, 93), one way
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Exclusion Zone"
SHADOW, HALL, FOOT = NAME, f"{NAME}: The Reactor Hall", f"{NAME}: The Foot"
FLOORS = (SHADOW, HALL, FOOT)
TITLE = {SHADOW: "The Wheel's Shadow", HALL: "The Reactor Hall", FOOT: "The Foot"}
LEVELS = {SHADOW: (57, 59), HALL: (58, 60), FOOT: (59, 60)}
BAKED = {SHADOW: "assets/tiles/fallout_zone/baked_exclusion_zone",
         HALL: "assets/tiles/fallout_zone/baked_reactor_hall",
         FOOT: "assets/tiles/fallout_zone/baked_the_foot"}
REGION = "Deadwind East"

PORTAL = (100, 196)
STAIR_DOWN = {SHADOW: (100, 100), HALL: (92, 72)}
STAIR_UP = {HALL: (90, 4), FOOT: (75, 2)}
FAST_EXIT = (36, 84)
C = (100, 100)
RIM_R = 72


DESCRIPTION = {
    SHADOW: "Under the wheel. The tear kept a copy of everything that died near it, the wheel too, and the cavern has "
            "grown in its shape: a rim, spokes, and a shaft going down at the hub.",
    HALL: "Under the wheel's shadow, the tear has grown the building the transplants see whenever they look at the "
          "wheel. It remembers it wrong way up, and the core is sealed in the middle.",
    FOOT: "The bottom of everything. The melt ran down here through the steam corridors and set in the basement, and "
          "the wound's heart sits on it.",
}



def _rim_point(deg, r=RIM_R):
    """A point on the rim: 90 degrees is the bottom (screen y grows down), 180 the west, 270 the north, 360 the east."""
    a = math.radians(deg)
    return (C[0] + r * math.cos(a), C[1] + r * math.sin(a))


def _ip(p):
    return (int(round(p[0])), int(round(p[1])))


def _band(a0, a1, r0=66, r1=78, dx=0, dy=0):
    ds = list(range(a0, a1 + 1, 6))
    return poly(*[(x + dx, y + dy) for x, y in [_ip(_rim_point(d, r1)) for d in ds] + [_ip(_rim_point(d, r0)) for d in reversed(ds)]])


#: the small cars between the chambers, hung off the outside of the rim
CARS = {d: _ip(_rim_point(d, 86)) for d in (135, 225, 315)}
FZ, IR = "fallout_zone/fz_", "sky/ground/ab_iron_plates"
_quiet = dict(edge=[], bits=[])
_turbines = [t for y in (30, 54, 78, 102, 126) for t in (("di_steam_pipes", 26, y, 12, "core"), ("gob_boiler_tank", 35, y + 1, 9, "core"))]

PLANS = {
    SHADOW: dict(
        seed=601, slug="exclusion_zone", size=(200, 200), door=PORTAL, start=(100, 191), more_doors=[STAIR_DOWN[SHADOW]],
        rooms={"_under_dark": room(lobes((100, 100, 84, 84)), "dark", **_quiet), "_under_f1": room(_band(6, 24, dx=5, dy=4), "wreck", **_quiet), "_under_f2": room(_band(32, 50, dx=3, dy=8), "wreck", **_quiet), "_under_f3": room(_band(58, 70, dx=-4, dy=5), "wreck", **_quiet),
               "_under_s1": room(poly((72, 97), (88, 96), (86, 103), (74, 104)), "wreck", **_quiet), "_under_s2": room(poly((97, 72), (104, 74), (103, 86), (96, 84)), "wreck", **_quiet), "_under_s3": room(poly((96, 118), (103, 117), (104, 130), (97, 128)), "wreck", **_quiet),
               "The Crater Floor": room(lobes((100, 176, 27, 14), (80, 181, 12, 9), (120, 180, 12, 9), (100, 189, 9, 7)), "crater", edge=[("fz_collapsed_support", 5), ("fz_carcass_heap", 4), ("fz_barricade", 4), ("di_rubble", 3)]),
               "_rim": room(_band(90, 360), "iron", **_quiet), "The Brood": room(lobes((27, 100, 18, 23), (14, 84, 9, 8), (14, 117, 9, 8)), "flesh", "flesh_w", edge=[("fz_flesh_sac", 4), ("fz_open_pod", 4), ("fz_flesh_pillar", 6), ("fz_eye_cluster", 3)]),
               "The Stacks": room(rect(64, 8, 136, 44, 4), "flags", "glass_w", edge=[("fz_rune_stone", 4), ("fz_glass_shard", 5)]), "The Hanging Cars": room(rect(158, 74, 194, 126, 3), "rust", "grate_w", edge=[("fz_hanging_cage", 6), ("fz_barricade", 4), ("gob_scrap_heap", 4)]),
               "The Axle": room(lobes((100, 100, 19, 17)), "veins", edge=[]), "_seep": room(lobes((100, 100, 12, 10)), "ooze", **_quiet), "_isle": room(lobes((100, 100, 6, 5)), "veins", **_quiet), "_over": room(rect(103, 97, 121, 103), "iron", **_quiet), "_birth": room(lobes((17, 100, 5, 8)), "ooze", **_quiet),
               **{f"_car{d}": room(lobes((*p, 8, 7)), "rust", "grate_w", **_quiet) for d, p in CARS.items()}},
        links=[([(116, 100), (164, 100)], 9, "iron"), ([(30, 100), (70, 100)], 7, "iron"), ([(100, 36), (100, 70)], 7, "iron"), ([(100, 170), (100, 132)], 7, "iron"), ([(100, 192), (100, 196)], 7, "crater")] + [([_ip(_rim_point(d)), p], 7, "iron") for d, p in CARS.items()],
        areas={"The Open Spoke": (117, 95, 157, 105)},
        solid_floors=("dark", "wreck", "ooze"), glows=[("ooze", (150, 200, 40), 3.0, .50), ("veins", (140, 200, 60), 1.6, .12), ("flags", (130, 80, 210), 1.8, .10)],
        floors={"dark": (FZ + "black_water", .95), "wreck": (FZ + "corroded", .46), "iron": (IR, 1.5), "crater": (FZ + "rubble", .92), "flesh": (FZ + "flesh", .78), "flags": (FZ + "tower_flags", 1.0), "rust": (FZ + "corroded", .86), "veins": (FZ + "glow_veins", .74), "ooze": (FZ + "toxic_shallow", .78)},
        walls={"wall": (FZ + "rock_wall", .60), "flesh_w": (FZ + "flesh_wall", .70), "glass_w": (FZ + "glass_wall", .80), "grate_w": (FZ + "iron_grate", .80)}, cfg=dict(ao=0.42, lip_col=(0.80, 0.95, 0.45), deep_dark=0.42, foam_col=(200, 230, 120)),
        bosses=[(100, 170, "Gristlemaw"), (27, 108, "Broodmother Vexis"), (100, 18, "Archivist Nine")], final="Archivist Nine", chests=[(121, 183), (13, 118), *CARS.values(), (188, 121)],
        dressing=[*[(("fz_glass_shard" if (x + y) % 3 else "ab_plate_shelves"), x, y, 6, "core") for x in (72, 80, 88, 112, 120, 128) for y in (18, 26)], ("fz_air_tear", 100, 14, 6, False), *[("fz_hanging_cage", x, y, 7, "core") for x in (166, 186) for y in (86, 116)], *[("fz_hanging_cage", x, y - 2, 6, "core") for x, y in CARS.values()],
                  ("fz_dead_kit", 173, 95, 3, False), ("fz_dead_kit", 179, 105, 3, False), ("dw_lean_to", 176, 92, 5, "core"), ("dw_burn_bin", 176, 101, 3, "core"), ("fz_stopped_blast", 70, 101, 5, False), ("fz_stopped_blast", 100, 71, 5, False), ("fz_stopped_blast", 100, 133, 5, False), ("fz_dead_kit", 62, 100, 3, False), ("fz_dead_kit", 100, 64, 3, False),
                  ("fz_bone_altar", 100, 162, 4, "core"), ("fz_ooze_fall", 91, 92, 6, "core"), ("fz_ooze_fall", 109, 92, 6, "core"), ("fz_down_stair", 100, 101, 4, False), ("ff_dead_engine", 100, 87, 9, "core"), ("fz_rib_arch", 40, 84, 6, "core"), ("fz_heart_mass", 24, 84, 5, "core"),
                  *[("fz_hanging_cage", *_ip(_rim_point(d, 90)), 7, "wall") for d in (22, 45, 66)], *[(n, *_ip(_rim_point(d, r)), h, "core") for n, d, r, h in (("fz_barricade", 112, 68, 4), ("fz_fume_vent", 150, 76, 3), ("gob_scrap_heap", 164, 68, 4), ("fz_collapsed_support", 208, 76, 5), ("fz_fume_vent", 238, 68, 3), ("fz_glass_shard", 296, 76, 5), ("fz_barricade", 334, 68, 4), ("gob_scrap_heap", 346, 76, 4))]],
        bits=[("den_rock_rubble", 1), ("pl_skull_pile", 1)],
        packs=[
            (57, [(88, 176, "Exclusion Ogre"), (92, 178, "Exclusion Ogre"), (90, 172, "Bursting Walker")]),
            (57, [(112, 176, "Heaped Abomination"), (116, 172, "Exclusion Ogre")]),
            (57, [(100, 182, "Bursting Walker"), (104, 180, "Exclusion Ogre")]),
            (57, [(100, 146, "Heaped Abomination"), (100, 150, "Exclusion Ogre")]),
            (57, [(62, 165, "Heaped Abomination"), (60, 164, "Bursting Walker")]),
            (58, [(36, 137, "Exclusion Ogre"), (35, 135, "Heaped Abomination")]),
            (58, [(36, 118, "Brood Seepwidow"), (40, 112, "Brood Hatchling Swarm"), (34, 114, "Brood Seepwidow")]),
            (58, [(36, 86, "Brood Seepwidow"), (40, 90, "Brood Burrower"), (32, 84, "Brood Hatchling Swarm")]),
            (58, [(18, 116, "Brood Hatchling Swarm"), (20, 112, "Brood Seepwidow")]),
            (58, [(60, 100, "Brood Burrower"), (56, 100, "Brood Seepwidow")]),
            (58, [(37, 71, "Brood Burrower"), (38, 68, "Brood Seepwidow")]),
            (58, [(64, 37, "Hollow Guardian"), (66, 36, "Brood Burrower")]),
            (59, [(78, 30, "Archive Wraith"), (82, 32, "Swarming Pages"), (76, 34, "Hollow Guardian")]),
            (59, [(122, 30, "Archive Anomaly"), (118, 32, "Swarming Pages"), (124, 34, "Archive Wraith")]),
            (59, [(100, 30, "Hollow Guardian"), (96, 26, "Archive Wraith"), (104, 26, "Archive Anomaly")]),
            (59, [(100, 60, "Swarming Pages"), (100, 56, "Archive Wraith")]),
            (59, [(134, 40, "Archive Wraith"), (136, 42, "Archive Anomaly")]),
            (59, [(161, 65, "Hollow Guardian"), (162, 67, "Swarming Pages")]),
            (59, [(166, 92, "Brood Hatchling Swarm"), (170, 88, "Brood Seepwidow"), (164, 96, "Archive Anomaly")]),
            (59, [(180, 110, "Hollow Guardian"), (176, 114, "Brood Hatchling Swarm"), (184, 108, "Archive Wraith")]),
            (59, [(174, 100, "Archive Anomaly"), (170, 104, "Swarming Pages")]),
            (59, [(140, 100, "Hollow Guardian"), (136, 100, "Archive Wraith")]),
            (59, [(124, 100, "Archive Anomaly"), (120, 100, "Hollow Guardian")]),
        ]),
    HALL: dict(
        seed=602, slug="reactor_hall", size=(180, 160), door=STAIR_UP[HALL], start=(90, 9), more_doors=[STAIR_DOWN[HALL]],
        rooms={"The Axle's Foot": room(rect(72, 3, 108, 22, 2), "veins", edge=[("fz_collapsed_support", 5), ("fz_slag_cluster", 4)]), "The Turbine Hall": room(rect(8, 12, 52, 150, 3), "iron", "grate_w", edge=[("uc_pipe_cluster", 5), ("fz_collapsed_support", 5), ("gob_oil_drums", 3), ("gob_pipe_tangle", 5)]),
               "The Bubbler Pools": room(rect(58, 114, 126, 154, 4), "seep", "seep_w", edge=[("uc_pipe_cluster", 5), ("fz_slag_cluster", 4)]), "_p1": room(rect(64, 122, 82, 147, 4), "ooze", **_quiet), "_p2": room(rect(102, 122, 120, 147, 4), "ooze", **_quiet),
               "The Ninety Seconds": room(rect(132, 14, 174, 154, 3), "roof", "stopped_w", edge=[("fz_glass_shard", 5), ("fz_collapsed_support", 5), ("di_rubble", 3)]), "_core": room(poly((74, 44), (110, 44), (126, 58), (126, 82), (110, 96), (74, 96), (58, 82), (58, 58)), "roof", **_quiet), "_melt": room(lobes((92, 70, 28, 22)), "ooze", **_quiet),
               "The Lid": room(lobes((92, 70, 19, 14)), "crystal", "glass_w", edge=[]), "_plank": room(rect(88, 42, 96, 60), "iron", **_quiet), "_c1": room(rect(140, 148, 164, 158, 1), "roof", "stopped_w", **_quiet)},
        links=[([(76, 12), (56, 12), (44, 20)], 8, "iron"), ([(48, 134), (62, 134)], 9, "iron"), ([(122, 134), (138, 134)], 9, "seep"), ([(138, 30), (92, 30), (92, 46)], 7, "roof")],
        solid_floors=("ooze",), glows=[("ooze", (150, 210, 40), 3.4, .55), ("roof", (130, 160, 220), 1.6, .07), ("crystal", (160, 220, 70), 2.0, .20)],
        floors={"veins": (FZ + "glow_veins", .72), "iron": (IR, 1.3), "seep": (FZ + "seep_rock", .84), "ooze": (FZ + "toxic_deep", .82), "roof": (FZ + "scorched_rock", 1.05), "crystal": (FZ + "crystal_floor", .78)},
        walls={"wall": (FZ + "rock_wall", .62), "grate_w": (FZ + "iron_grate", .82), "seep_w": (FZ + "seep_wall", .72), "stopped_w": (FZ + "stopped_wall", .70), "glass_w": (FZ + "glass_wall", .74)}, cfg=dict(ao=0.42, lip_col=(0.80, 0.95, 0.45), deep_dark=0.42, foam_col=(190, 225, 110)),
        bosses=[(92, 134, "The Glow-Eater"), (152, 30, "The Stopped Man")], final="The Stopped Man", chests=[(13, 145), (121, 151), (170, 19), (152, 154)],
        dressing=_turbines + [("ff_dead_engine", 92, 65, 14, "core"), ("fz_down_stair", 92, 73, 4, False), ("fz_crystal_pillar", 78, 64, 6, "core"), ("fz_crystal_pillar", 106, 64, 6, "core"), ("fz_slag_cluster", 80, 78, 4, "core"), ("fz_slag_cluster", 105, 78, 4, "core"), *[("fz_dead_kit", x, 120, 3, "core") for x in (88, 92, 96)],
                              ("uc_plague_vat", 60, 122, 5, "core"), ("fz_ooze_fall", 73, 120, 6, "core"), ("fz_ooze_fall", 111, 120, 6, "core"), *[("fz_stopped_blast", x, y, h, False) for x, y, h in ((152, 128, 7), (146, 98, 6), (160, 74, 7), (148, 50, 6), (164, 112, 5), (142, 72, 5))], *[("fz_dead_kit", x, y, 3, False) for x, y in ((158, 116), (142, 60), (147, 140), (164, 36))],
                              *[("fz_glass_shard", x, y, h, "core") for x, y, h in ((156, 88, 7), (144, 114, 5), (164, 58, 6), (150, 64, 4), (166, 130, 5))], ("dw_stopped_avalanche", 164, 96, 8, "core"), ("dw_stopped_rockslide", 142, 84, 6, "core"), ("fz_fume_vent", 20, 42, 3, "core"), ("fz_fume_vent", 42, 90, 3, "core"), ("dw_scrub_station", 100, 12, 4, "core")],
        bits=[("den_rock_rubble", 1)],
        packs=[
            (59, [(84, 12, "Bubbler Slagcrawler"), (96, 12, "Aged Volunteer"), (90, 16, "Bubbler Wyrm")]),
            (59, [(18, 24, "Aged Volunteer"), (16, 30, "Bubbler Slagcrawler"), (20, 34, "Aged Volunteer")]),
            (59, [(42, 52, "Moment Without End"), (44, 58, "Aged Volunteer"), (40, 62, "Bubbler Slagcrawler")]),
            (59, [(18, 80, "Bubbler Wyrm"), (16, 86, "Bubbler Slagcrawler"), (20, 90, "Aged Volunteer")]),
            (59, [(42, 104, "Aged Volunteer"), (44, 110, "Moment Without End"), (40, 114, "Bubbler Wyrm")]),
            (59, [(30, 142, "Bubbler Slagcrawler"), (24, 140, "Aged Volunteer"), (36, 140, "Bubbler Wyrm")]),
            (59, [(64, 120, "Bubbler Ooze"), (60, 126, "Bubbler Wyrm"), (62, 148, "Bubbler Ooze")]),
            (59, [(91, 122, "Bubbler Ooze"), (86, 126, "Bubbler Slagcrawler"), (96, 126, "Bubbler Ooze")]),
            (59, [(118, 120, "Bubbler Wyrm"), (122, 126, "Bubbler Ooze"), (120, 148, "Bubbler Slagcrawler")]),
            (60, [(150, 134, "Stopped Volunteer"), (146, 130, "Moment Without End"), (154, 130, "Aged Volunteer")]),
            (60, [(140, 108, "Stopped Volunteer"), (144, 104, "Stopped Volunteer"), (160, 110, "Moment Without End")]),
            (60, [(152, 84, "Moment Without End"), (148, 80, "Aged Volunteer"), (156, 80, "Stopped Volunteer")]),
            (60, [(160, 56, "Stopped Volunteer"), (156, 52, "Moment Without End"), (164, 52, "Aged Volunteer")]),
            (60, [(112, 28, "Stopped Volunteer"), (116, 28, "Moment Without End")]),
            (60, [(82, 74, "Moment Without End"), (102, 74, "Stopped Volunteer"), (92, 80, "Aged Volunteer")]),
        ]),
    FOOT: dict(
        seed=603, slug="the_foot", size=(150, 150), door=STAIR_UP[FOOT], start=(75, 7), more_doors=[FAST_EXIT],
        rooms={"_under_melt": room(poly((26, 36), (122, 36), (130, 46), (130, 118), (122, 128), (28, 128), (18, 118), (18, 46)), "melt", **_quiet), "The Sandfall": room(rect(48, 2, 102, 26, 3), "ash", edge=[("fz_slag_cluster", 4), ("fz_collapsed_support", 5), ("di_rubble", 3), ("dw_supply_stack", 4)]), "_sc0": room(rect(6, 26, 64, 39), "rust", **_quiet),
               "_sc1": room(rect(6, 26, 21, 142), "rust", **_quiet), "_sc2": room(rect(6, 126, 144, 143), "rust", **_quiet), "_sc3": room(rect(127, 46, 144, 143), "rust", **_quiet), "_land": room(rect(112, 76, 130, 92, 2), "rust", **_quiet), "_ledge": room(rect(30, 76, 43, 92, 2), "rust", **_quiet),
               "The Elephant's Foot": room(lobes((75, 80, 17, 13), (76, 86, 15, 9)), "tissue", edge=[]), **{f"_toe{i}": room(lobes((x, y, 3, 5)), "tissue", **_quiet) for i, (x, y) in enumerate(((59, 92), (66, 97), (75, 99), (84, 97), (91, 92)))}},
        links=[([(116, 84), (84, 84)], 7, "iron"), ([(66, 84), (38, 84)], 7, "iron")], areas={"The Steam Corridor": (6, 28, 144, 143)},
        solid_floors=("melt",), glows=[("melt", (180, 210, 50), 3.2, .30), ("tissue", (200, 60, 45), 2.4, .34)],
        floors={"melt": (FZ + "toxic_deep", .60), "ash": (FZ + "deep_ash", 1.0), "rust": (FZ + "corroded", .84), "iron": (IR, 1.4), "tissue": (FZ + "wound_tissue", .86)}, walls={"wall": (FZ + "sunk_wall", .66)}, cfg=dict(ao=0.40, lip_col=(0.95, 0.95, 0.40), deep_dark=0.38, foam_col=(230, 230, 110)),
        bosses=[(75, 86, "The Wound's Heart")], final="The Wound's Heart", chests=[(97, 7), (11, 138), (139, 138)],
        dressing=[("fz_heart_mass", 75, 78, 9, "core"), ("fz_wound_pit", 65, 80, 4, "core"), ("fz_eye_cluster", 86, 81, 4, "core"), ("fz_flesh_pillar", 63, 87, 5, "core"), ("fz_flesh_pillar", 89, 87, 5, "core"), ("fz_ooze_fall", 60, 23, 6, "core"), ("fz_ooze_fall", 90, 23, 6, "core"),
                  *[("uc_pipe_cluster", x, y, 6, "core") for x, y in ((9, 48), (9, 76), (9, 104), (141, 62), (141, 90), (141, 118), (34, 141), (62, 141), (90, 141), (116, 141))], *[("fz_fume_vent", x, y, 4, "core") for x, y in ((18, 62), (18, 92), (48, 129), (102, 129), (130, 104), (130, 58))], *[("fz_dead_kit", x, y, 3, False) for x, y in ((32, 32), (14, 118), (110, 135), (136, 80), (116, 80))],
                  ("dw_stretchers", 50, 32, 3, "core"), ("fz_barricade", 122, 78, 4, "core"), ("fz_stopped_blast", 135, 52, 6, False), ("fz_collapsed_support", 24, 137, 5, "core"), ("fz_collapsed_support", 130, 137, 5, "core"), *[("fz_slag_cluster", x, y, 5, "wall") for x, y in ((40, 56), (104, 52), (52, 112), (108, 112), (32, 108), (76, 48))], ("fz_rune_stone", 38, 79, 4, "core")],
        bits=[("den_rock_rubble", 1)],
        packs=[
            (59, [(62, 14, "Aged Volunteer"), (68, 10, "Bubbler Slagcrawler"), (84, 16, "Aged Volunteer")]),
            (59, [(40, 33, "Bubbler Slagcrawler"), (36, 30, "Moment Without End"), (44, 36, "Aged Volunteer")]),
            (59, [(14, 54, "Stopped Volunteer"), (12, 50, "Aged Volunteer"), (16, 58, "Bubbler Slagcrawler")]),
            (60, [(14, 90, "Moment Without End"), (12, 86, "Stopped Volunteer"), (16, 94, "Aged Volunteer")]),
            (60, [(40, 134, "Bubbler Slagcrawler"), (44, 136, "Moment Without End"), (36, 132, "Stopped Volunteer")]),
            (60, [(100, 134, "Aged Volunteer"), (104, 136, "Bubbler Slagcrawler"), (96, 132, "Moment Without End")]),
            (60, [(134, 112, "Stopped Volunteer"), (132, 116, "Moment Without End"), (136, 108, "Aged Volunteer")]),
            (60, [(134, 70, "Bubbler Slagcrawler"), (132, 66, "Stopped Volunteer"), (136, 74, "Moment Without End")]),
            (60, [(104, 80, "Moment Without End"), (104, 88, "Stopped Volunteer")]),
        ]),
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, baked=BAKED[_n], desc=DESCRIPTION[_n])
KIT = CaveKit("exclusion_zone", PLANS)
BOSSES = KIT.BOSSES
FLOOR = PLANS
#: every boss, in the order the T0 token rotation reads them (tools/build_deadwind_content.tokens)
BOSS_LIST = [(x, y, n) for f in FLOORS for (x, y, n) in FLOOR[f]["bosses"]]
_ORDER = ["Gristlemaw", "Broodmother Vexis", "The Glow-Eater", "Archivist Nine", "The Stopped Man", "The Wound's Heart"]
BOSS_LIST.sort(key=lambda b: _ORDER.index(b[2]))
FLOOR_OF = {n: f for f in FLOORS for (_x, _y, n) in FLOOR[f]["bosses"]}


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)


def _trash(name=None):
    """The packs as (x, y, creature, level). With no floor named, every floor's."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for f in ([name] if name else FLOORS) for lvl, spots in PLANS[f]["packs"]]


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
