"""
Hand-built AMBERMILL TOWER: the Dalaran waygate-tower above Ambermill, where what's left of the Kirin Tor and the Forsaken's mages are still
fighting over the library and the lab. Magister Hawren 22, Apothecary Helbrim 23 and Archmage Atiesh 23. Its trash is random.

THE STACKED OCTAGONS, as it's always been: a tower climbed a floor at a time, each one a hall of its own, with a stair from one corner of it to the
far corner of the next. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: the line. Every floor's split down the middle, violet tiles and tidy books on one side and rot on the other.

HARD CONTRACTS (world/portal_manager.py)
  portal (75,128) <-> Silverpine South (138,90). A cave's way out adds three to where you land.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Ambermill Tower"
REGION = "Silverpine South"
BAKED = "assets/tiles/ambermill_tower/baked"
PORTAL = (75, 128)
SLUG = {NAME: "ambermill_tower"}
DESC = {NAME: "A Dalaran waygate-tower with a library, a laboratory and an observatory one on top of another. The Kirin Tor have the left half of every "
              "floor and the Forsaken have the right, and there's a line down the middle that nobody's cleaned up."}
EFFECTS = {}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


def _line(x0, y0, x1, y1, w=2.0):
    """A straight line on the floor, from one point to another."""
    far = math.hypot(x1 - x0, y1 - y0)
    dx, dy = (y1 - y0) / far * w / 2, -(x1 - x0) / far * w / 2
    return poly((x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy))


KS = "durotar_caves/materials/"
_OCT = lambda x0, y0, x1, y1, c: poly((x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c))
_FLOORS = {"The Reading Hall": (40, 94, 110, 122), "The Archivist's Gallery": (8, 58, 72, 88), "The Alchemy Lab": (62, 32, 124, 58), "The Observatory": (30, 3, 112, 28)}
_HALF = lambda x0, y0, x1, y1, c: poly(((x0 + x1) / 2 + 3, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), ((x0 + x1) / 2 - 3, y1), ((x0 + x1) / 2 + 2, (y0 + y1) / 2 + 4), ((x0 + x1) / 2 - 2, (y0 + y1) / 2 - 4))
PLANS = {
    NAME: dict(
        seed=1221, size=(150, 140), start=(75, 123),
        rooms={"The Waygate Vestibule": room(rect(62, 124, 88, 136, 2), "tile", edge=[]), **{n: room(_OCT(*r, 7), "tile", edge=[]) for n, r in _FLOORS.items()}, **{f"_rot{i}": room(_HALF(*r, 7), "rot", **_quiet) for i, r in enumerate(_FLOORS.values())}, "The Map Room": room(rect(12, 102, 30, 116, 2), "wood", **_quiet), "The Scriptorium": room(rect(120, 102, 138, 116, 2), "rot", **_quiet), "The Reagent Store": room(rect(132, 36, 146, 52, 2), "rot", **_quiet), "The Orrery": room(lobes((130, 14, 13, 10)), "star", **_quiet), "_c1": room(rect(4, 34, 15, 43, 2), "wood", **_quiet)},
        links=[([(75, 128), (75, 112)], 11, "tile"), ([(44, 108), (24, 109)], 7, "tile"), ([(106, 108), (128, 109)], 7, "rot"), ([(48, 98), (40, 82)], 10, "tile"), ([(64, 66), (74, 52)], 10, "rot"), ([(118, 44), (138, 44)], 7, "rot"), ([(80, 36), (62, 22)], 10, "tile"), ([(106, 14), (124, 14)], 8, "star"), ([(14, 62), (10, 40)], 6, "tile")],
        glows=[("star", (130, 150, 255), 2.2, .24), ("rot", (150, 210, 90), 1.4, .06)],
        floors={"tile": (KS + "scholo_flag_dgsl", 1.02), "rot": ("plaguelands/ground/pl_blight_mud", 1.35), "wood": (KS + "mh_library_dgsl", .90), "star": (SK + "ae_night_floor", 1.2)}, walls={"wall": (CG + "wall_study_blue", .56)}, cfg=dict(ao=0.38, lip_col=(0.66, 0.62, 0.76), deep_dark=0.42),
        bosses=[(40, 72, "Magister Hawren"), (96, 44, "Apothecary Helbrim"), (71, 13, "Archmage Atiesh")], final="Archmage Atiesh",
        dressing=[("ps_crystal_wardstone", 67, 128, 6, "core"), ("ps_crystal_wardstone", 84, 128, 6, "core"), *_rows("sm_bookshelf", 6, (50, 58, 66), (97,)), *_rows("uc_plague_vat", 5, (90, 102), (99,)), *_rows("scholo_desk", 4, (54, 64), (110, 117)), ("uc_alchemy_table", 98, 112, 4, "core"), ("uc_bone_heap", 90, 118, 4, "core"), *_rows("cs_floating_books", 3, (22, 34), (66, 80), False), *_rows("sm_bookshelf", 6, (18, 26, 34), (61,)), ("ud_cocooned_shape", 62, 72, 4, "core"), ("uc_jar_shelf", 58, 62, 4, "core"), ("uc_crate_stack", 60, 83, 4, "core"), ("ab_lectern", 28, 72, 4, "core"),
                  *_rows("cs_lab_bench", 4, (72, 84), (38,)), ("dw_containment_spire", 74, 50, 7, "core"), ("uc_copper_still", 104, 37, 5, "core"), ("uc_plague_vat", 114, 38, 6, "core"), ("uc_operating_table", 108, 52, 4, "core"), ("scholo_specimen_jars", 118, 50, 5, "core"), ("ae_great_telescope", 50, 10, 7, "core"), ("cs_orrery", 130, 12, 8, "core"), ("ae_star_globe", 44, 21, 4, "core"), ("dw_candle_shrine", 92, 10, 5, "core"), ("uc_skull_pillar", 98, 22, 6, "core"), ("dw_ooze_cauldron", 86, 22, 4, "core"), ("bs_chart_table", 20, 107, 5, "core"), ("uc_lectern", 130, 107, 4, "core"), ("uc_crate_stack", 140, 42, 4, "core"),
                  # what they've piled up along the line
                  ("sm_pew", 75, 98, 3, "core"), ("vot_crate_stack", 77, 116, 3, "core"), ("sm_pew", 40, 63, 3, "core"), ("vot_crate_stack", 42, 83, 3, "core"), ("sm_pew", 93, 36, 3, "core"), ("vot_crate_stack", 95, 54, 3, "core")],
        bits=[("bones_3", 1)]),
}

CHESTS = [(9, 38), (126, 6), (140, 18), (133, 39), (15, 103), (123, 103)]
PACKS = []        # its trash is random, from its table
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=False,
                   door=PORTAL, size=(150, 140))
KIT = CaveKit("ambermill_tower", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_ambermill_tower():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_ambermill_tower()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(getattr(z, "trash_spawns", None) or []), "| skipped", [k[1:] for k in SKIPPED])
