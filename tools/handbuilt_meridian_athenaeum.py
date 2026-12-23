"""
Hand-built THE MERIDIAN ATHENAEUM, levels 18-23: the Lenswold's dungeon, the sealed academy at the top of the slope,
its door behind the Warden Line (docs/lenswold_brief.md). Two layers, two maps, one dungeon.

Kyle, 28 Nov 2026: "This place can have a lvl 18-23 sprawling dungeon. Maybe 9 bosses, so large", "Two layers for it.
5 and 4", and on shapes, "some is fine bro, just not all or nothing...variety". So each room is the shape of what it
was: a stepped lecture theatre, a round observatory dome, a long pillared library, a works hall with bays, a square
court; and below, a grid of sealed labs, a natural breach the Gnawers came in by, one long instrument hall, and an
eight-sided vault.

THE ACADEMY (170x140), 18-21: the upper layer, the part that started working again on its own. In at the bottom from
the Athenaeum's door; the halls loop, so a party can take the bosses in more than one order; down by the stair behind
the Dean's Court.
        1 The Proctor              the exam construct, still invigilating: silences, locks the doors
        2 Astronomer Venn's Echo   the observatory's last astronomer, reading a sky that's fallen
        3 The Keeper of the Index  a golem of catalogue cards: calls the books off the shelves
        4 The Masterwork           the artificers' last great construct, never switched off
        5 Dean Aurelian Vey        the dean who ordered the doors shut, and stayed behind them

THE SEALED WING (160x130), 21-23: the lower layer, the part its scholars sealed off first.
        6 The Founding Specimen    the first thing the specimen labs ever kept, in the sealed labs' grid
        7 The Breach-Queen         where the Gnawers broke in from below, in the natural breach
        8 The Downward Lens        the great instrument the Athenaeum built to look down, in the long hall
        9 Archmagister Solenne     the founder, who sealed the Athenaeum with herself inside to hold what it found
    then the fast exit, one way, out to the Athenaeum's door

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: upstairs the observatory's floor is the night sky. Downstairs
they turned the biggest lens in the world the other way up and set it in the floor, and it's still looking down.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (85,139) <-> the Lenswold (100,200)
  STAIR_DOWN (85,2) on the Academy <-> STAIR_UP (20,2) on the Sealed Wing
  FAST_EXIT (158,111) on the Sealed Wing -> the Lenswold, past Archmagister Solenne
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Meridian Athenaeum"
ACADEMY, SEALED = NAME, "The Meridian Athenaeum: The Sealed Wing"
FLOORS = (ACADEMY, SEALED)
REGION = "The Lenswold"
SLUG = {ACADEMY: "athenaeum_academy", SEALED: "athenaeum_sealed_wing"}
BAKED = {ACADEMY: "assets/tiles/caelora/baked_athenaeum_academy", SEALED: "assets/tiles/caelora/baked_athenaeum_sealed_wing"}
DESC = {
    ACADEMY: "The Meridian Athenaeum, shut four hundred years and working again on its own: lecture theatre, "
             "observatory, library and works, still keeping their hours.",
    SEALED: "The wing the Athenaeum's scholars sealed off first: the labs, the breach where something came up "
                "from below, the instrument they built to look down, and the founder's vault.",
}
DOOR = (85, 139)
STAIR_DOWN = (85, 2)
STAIR_UP = (20, 2)
FAST_EXIT = (158, 111)
EFFECTS = {ACADEMY: dict(shade={"layer": "shade_cave_vignette", "strength": 0.35},
                         light={"layer": "light_crystal_cave", "strength": 0.28, "breathe": 0.25},
                         particles={"sprites": ["p_mote_arcane"], "count": 6, "size": 0.4, "fall": -4, "wind": 0,
                                    "sway": 8, "spin": 0}),
           SEALED: dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                        light={"layer": "light_crystal_cave", "strength": 0.24, "breathe": 0.35},
                        particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": 6, "wind": 0,
                                   "sway": 4, "spin": 0})}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


_HALL = [("ae_planter", 4), ("ae_bench", 4), ("cs_scholar_statue", 6), ("ae_lamp_post", 5)]
#: the Great Library's stacks: aisles between the shelves, (x0, y0, x1, y1)
_AISLES = [(10, 24, 84, 33), (10, 41, 84, 48), (10, 57, 84, 66), (10, 24, 19, 66), (32, 24, 40, 66), (54, 24, 62, 66), (76, 24, 84, 66)]
PLANS = {
    ACADEMY: dict(
        seed=1118, size=(170, 140), door=DOOR, start=(85, 134), more_doors=[STAIR_DOWN],
        rooms={"The Entrance Hall": room(poly((64, 112), (74, 106), (96, 106), (106, 112), (108, 128), (98, 136), (72, 136), (62, 128)), "marble", edge=[]), "The Lecture Theatre": room(poly((4, 80), (62, 80), (60, 94), (50, 108), (38, 116), (28, 116), (16, 108), (6, 94)), "wood", edge=[]),
               "The Observatory Dome": room(lobes((136, 94, 28, 22)), "sky", edge=[]), "The Great Library": room(rect(10, 41, 84, 48, 0), "library", "shelf", edge=[]), **{f"_a{i}": room(rect(*r, 0), "library", "shelf", **_quiet) for i, r in enumerate(_AISLES)},
               "The Artifice Works": room(rect(98, 22, 158, 60, 5), "bronze", edge=[("ab_workbench", 5), ("ab_limb_rack", 4), ("ae_gauge_panel", 5), ("ab_plate_shelves", 5)]), "The Dean's Court": room(poly((62, 4), (108, 4), (112, 9), (108, 19), (62, 19), (58, 9)), "marble", edge=[]), "The Reading Room": room(poly((86, 66), (106, 66), (112, 72), (112, 86), (106, 92), (86, 92), (80, 86), (80, 72)), "wood", "shelf", edge=[]),
               "_c1": room(rect(4, 122, 14, 131, 2), "wood", **_quiet), "_c2": room(rect(154, 124, 164, 132, 2), "marble", **_quiet), "_c3": room(rect(134, 6, 146, 14, 2), "bronze", **_quiet)},
        links=[([(68, 116), (48, 104)], 9, "marble"), ([(102, 116), (118, 104)], 9, "marble"), ([(36, 84), (36, 62)], 8, "wood"), ([(134, 76), (130, 56)], 9, "bronze"), ([(80, 44), (102, 44)], 8, "marble"), ([(94, 108), (94, 88)], 7, "marble"), ([(98, 70), (106, 56)], 7, "bronze"), ([(74, 28), (74, 16)], 8, "marble"), ([(110, 26), (102, 16)], 8, "marble"), ([(85, 6), (85, 2)], 7, "marble"), ([(22, 108), (10, 124)], 5, "wood"), ([(148, 108), (158, 126)], 5, "marble"), ([(138, 26), (139, 12)], 5, "bronze")],
        glows=[("sky", (110, 150, 255), 1.8, .16)],
        floors={"marble": (CG + "silver_marble", .82), "wood": (CG + "library_wood", .98), "sky": (SK + "ae_night_floor", 1.35), "library": (CG + "library_wood", .72), "bronze": (SK + "ae_bronze_floor", .78)}, walls={"wall": (CG + "wall_college", .66), "shelf": (CG + "wall_bookshelves", .74)}, cfg=dict(ao=0.36, lip_col=(0.82, 0.78, 0.66), deep_dark=0.44),
        bosses=[(33, 90, "The Proctor"), (136, 98, "Astronomer Venn's Echo"), (47, 45, "The Keeper of the Index"), (130, 42, "The Masterwork"), (85, 12, "Dean Aurelian Vey")], final="Dean Aurelian Vey", chests=[(9, 126), (159, 128), (140, 10)],
        dressing=[*_rows("ae_winged_column", 8, (70, 100), (114, 126)), ("ae_magister_statue", 85, 112, 9, "core"), ("ab_lectern", 33, 84, 5, "core"), ("cs_chalkboard", 22, 84, 5, "core"), ("cs_chalkboard", 44, 84, 5, "core"), *_ring("ae_bench", 4, 33, 82, 20, 16, (40, 65, 115, 140)), *_ring("ae_bench", 4, 33, 82, 24, 24, (30, 55, 125, 150)),
                  ("ae_great_telescope", 136, 80, 10, "core"), *_ring("cs_orrery", 5, 136, 94, 20, 14, (0, 180)), *_ring("ae_star_globe", 5, 136, 94, 21, 16, (45, 135, 225, 315)), ("cs_floating_books", 36, 53, 3, False), ("cs_floating_books", 58, 37, 3, False), ("cs_glowing_book", 14, 45, 4, "core"), ("ab_lectern", 80, 53, 4, "core"), ("cs_scroll_crate", 15, 62, 4, "core"), ("ae_star_globe", 58, 61, 4, "core"),
                  ("ab_conveyor", 116, 36, 5, "core"), ("ab_conveyor", 116, 50, 5, "core"), *_rows("ab_assembly_cradle", 6, (126, 136, 146), (30, 53)), ("ab_crystal_lathe", 106, 30, 5, "core"), ("ab_broken_construct", 150, 42, 5, "core"), *_rows("cs_scholar_statue", 7, (68, 102), (8,)), ("ae_golden_throne", 85, 7, 5, "core"), ("ae_light_fountain", 96, 78, 6, "core"), ("sm_interrogation_chair", 87, 82, 4, "core"), ("sm_interrogation_chair", 106, 80, 4, "core"), ("cs_scholar_desk", 87, 72, 4, "core"), ("cs_scholar_desk", 106, 72, 4, "core")]),
    SEALED: dict(
        seed=1121, size=(160, 130), door=STAIR_UP, start=(20, 7), more_doors=[FAST_EXIT],
        rooms={"The Quarantine Stair": room(rect(5, 4, 37, 26, 4), "flags", edge=[("dw_sample_crate", 4), ("cs_scroll_crate", 4), ("dw_vial_rack", 4)]), "The Sealed Laboratories": room(rect(46, 18, 98, 25, 0), "lab", edge=[]), **{f"_l{i}": room(rect(*r, 0), "lab", **_quiet) for i, r in enumerate([(46, 4, 98, 11), (46, 32, 98, 40), (46, 4, 53, 40), (62, 4, 69, 40), (76, 4, 83, 40), (91, 4, 98, 40)])},
               "The Gnawer Breach": room(lobes((128, 34, 23, 16), (142, 52, 14, 12), (116, 52, 13, 10)), "chewed", edge=[("cs_gnawer_burrow", 5), ("cs_mite_eggs", 4), ("cs_gnawed_root", 5), ("cs_gnawed_crystal_boulder", 5)]), "The Instrument of the Deep": room(rect(24, 60, 134, 88, 6), "observ", edge=[]), "The Founders' Vault": room(poly((44, 96), (130, 96), (142, 104), (142, 118), (130, 126), (44, 126), (32, 118), (32, 104)), "vault", edge=[]), "_lens": room(poly((56, 68), (106, 68), (114, 74), (106, 81), (56, 81), (48, 74)), "deep", **_quiet),
               "_c1": room(rect(8, 36, 20, 46, 2), "flags", **_quiet), "_c2": room(rect(142, 78, 154, 88, 2), "observ", **_quiet), "_c3": room(rect(8, 104, 20, 114, 2), "vault", **_quiet)},
        links=[([(34, 14), (50, 14)], 8, "flags"), ([(95, 22), (112, 32)], 8, "chewed"), ([(65, 38), (65, 64)], 8, "lab"), ([(136, 58), (124, 68)], 9, "chewed"), ([(80, 84), (80, 100)], 11, "observ"), ([(138, 111), (158, 111)], 7, "vault"), ([(14, 24), (14, 38)], 5, "flags"), ([(130, 78), (144, 82)], 5, "observ"), ([(36, 110), (16, 110)], 5, "vault")],
        solid_floors=("deep",), glows=[("deep", (80, 120, 255), 5.0, .34), ("chewed", (120, 160, 230), 1.4, .08)],
        floors={"flags": (CG + "cellar_flags", .80), "lab": (CG + "lab_tile", .78), "chewed": (CG + "chewed_crystal", .80), "observ": (CG + "blue_slate", .92), "deep": (SK + "ae_gravity_well", 1.2), "vault": (CG + "vault_floor", .88)}, walls={"wall": (CG + "wall_vault", .60)}, cfg=dict(ao=0.42, lip_col=(0.74, 0.72, 0.66), deep_dark=0.40, foam_col=(170, 200, 255)),
        bosses=[(80, 22, "The Founding Specimen"), (140, 50, "The Breach-Queen"), (80, 86, "The Downward Lens"), (122, 111, "Archmagister Solenne")], final="Archmagister Solenne", chests=[(13, 42), (149, 83), (13, 109)],
        dressing=[("cs_vault_door_white", 26, 9, 6, "core"), *[("cs_specimen_case", x, y, 5, "wall") for x in (57, 72, 87) for y in (14, 28)], ("ab_quench_tank", 94, 7, 4, "core"), ("cs_lab_bench", 49, 37, 4, "core"), ("cs_lab_bench", 94, 37, 4, "core"),
                  ("ae_great_telescope", 81, 64, 9, "core"), *_ring("ae_lens_bench", 5, 81, 74, 44, 9, (0, 180)), *_ring("cs_star_ring", 6, 81, 74, 42, 11, (30, 150, 210, 330)), ("cs_broken_lens", 128, 82, 6, "core"), *_rows("ae_guard_statue", 8, (52, 68, 96, 112), (102, 121)), ("cs_magister_lens_statue", 122, 101, 9, "core"), ("cs_vault_door_white", 38, 105, 6, "core"), *_ring("ae_candelabra", 4, 122, 112, 12, 8, (35, 145)), ("dw_bone_nest", 142, 58, 6, "core")],
        bits=[]),
}
PACKS = {
    ACADEMY: [
            (18, [(75, 124, "Athenaeum Doorwarden"), (79, 122, "Lecture Hall Phantom"), (74, 120, "Lecture Hall Phantom")]),
            (18, [(95, 124, "Athenaeum Doorwarden"), (91, 121, "Lecture Hall Phantom"), (96, 121, "Lecture Hall Phantom")]),
            (18, [(20, 95, "Lecture Hall Phantom"), (22, 100, "Lecture Hall Phantom"), (18, 99, "Athenaeum Doorwarden")]),
            (19, [(46, 95, "Lecture Hall Phantom"), (48, 100, "Waking Page Golem"), (44, 99, "Lecture Hall Phantom")]),
            (19, [(124, 86, "Fallen Starlight"), (126, 90, "Fallen Starlight"), (122, 82, "Athenaeum Doorwarden")]),
            (19, [(148, 89, "Fallen Starlight"), (150, 82, "Spark-Arm Prototype"), (146, 93, "Fallen Starlight")]),
            (19, [(94, 85, "Loose Bookswarm"), (99, 86, "Loose Bookswarm"), (95, 81, "Athenaeum Ink Thrall")]),
            (20, [(16, 37, "Waking Page Golem"), (18, 43, "Loose Bookswarm"), (14, 34, "Athenaeum Ink Thrall")]),
            (20, [(58, 51, "Waking Page Golem"), (60, 57, "Athenaeum Ink Thrall"), (56, 48, "Loose Bookswarm")]),
            (20, [(47, 62, "Loose Bookswarm"), (51, 64, "Loose Bookswarm"), (46, 60, "Athenaeum Ink Thrall")]),
            (20, [(107, 43, "Artifice Apprentice"), (112, 39, "Spark-Arm Prototype"), (105, 38, "Artifice Apprentice")]),
            (20, [(141, 40, "Artifice Apprentice"), (145, 36, "Spark-Arm Prototype"), (140, 44, "Artifice Apprentice")]),
            (21, [(124, 48, "Spark-Arm Prototype"), (132, 48, "Artifice Apprentice"), (128, 48, "Artifice Apprentice")]),
            (21, [(69, 15, "Fellow's Revenant"), (73, 16, "Fellow's Revenant"), (68, 11, "Athenaeum Doorwarden")]),
            (21, [(102, 15, "Fellow's Revenant"), (98, 16, "Athenaeum Ink Thrall"), (103, 11, "Athenaeum Doorwarden")]),
    ],
    SEALED: [
            (21, [(22, 18, "Sealed Specimen"), (30, 20, "Lab Homunculus"), (26, 16, "Lab Homunculus")]),
            (21, [(50, 22, "Sealed Specimen"), (52, 20, "Lab Homunculus"), (48, 24, "Lab Homunculus")]),
            (21, [(63, 13, "Sealed Specimen"), (68, 13, "Lab Homunculus"), (67, 16, "Sealed Specimen")]),
            (22, [(79, 36, "Sealed Specimen"), (83, 36, "Founder's Warden"), (78, 36, "Lab Homunculus")]),
            (22, [(71, 8, "Founder's Warden"), (74, 8, "Sealed Specimen"), (77, 8, "Lab Homunculus")]),
            (22, [(117, 27, "Breach Gnawer"), (121, 31, "Breach Gnawer"), (116, 32, "Breach Spitter")]),
            (22, [(133, 25, "Breach Gnawer"), (137, 29, "Breach Spitter"), (132, 30, "Breach Gnawer")]),
            (22, [(118, 54, "Breach Spitter"), (114, 52, "Breach Gnawer"), (116, 56, "Breach Gnawer")]),
            (22, [(34, 74, "Deep-Lens Shard"), (38, 70, "Deep-Lens Shard"), (36, 78, "Founder's Warden")]),
            (22, [(60, 64, "Sealed Fellow"), (64, 60, "Deep-Lens Shard"), (62, 68, "Sealed Fellow")]),
            (23, [(102, 85, "Deep-Lens Shard"), (106, 81, "Sealed Fellow"), (104, 89, "Founder's Warden")]),
            (23, [(125, 72, "Breach Gnawer"), (126, 76, "Deep-Lens Shard"), (121, 68, "Breach Spitter")]),
            (23, [(49, 109, "Founder's Warden"), (53, 113, "Sealed Fellow"), (48, 114, "Founder's Warden")]),
            (23, [(80, 108, "Sealed Fellow"), (84, 111, "Founder's Warden"), (76, 111, "Sealed Fellow")]),
            (23, [(100, 113, "Founder's Warden"), (104, 110, "Sealed Fellow"), (96, 110, "Sealed Fellow")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], desc=DESC[_n], effects=EFFECTS[_n], packs=PACKS[_n])
KIT = CaveKit("meridian_athenaeum", PLANS)
SKIPPED = KIT.E.SKIPPED
FLOOR = PLANS
BOSSES = KIT.BOSSES

def build_floor(name):
    zone, b = KIT.build(name)
    return zone, b


def build_all():
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def generate_floor(name):
    return KIT.generate(name)


def _trash(name):
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


def trash_names():
    return {m for f in FLOORS for p in _trash(f) for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
