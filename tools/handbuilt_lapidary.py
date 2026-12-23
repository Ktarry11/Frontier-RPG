"""
Hand-built THE LAPIDARY, levels 13-16: Caelora's dungeon for the 12-17 gap, under the South Shardcut (project doc
claude/caelora_24_48_brief.md, "Dungeons on the full 1-60 path"). One map, five bosses.

Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks", and on the old ones: "Dungeons are
'themes' which feels like every boss is the same. If the theme is disease, every boss drops a disease." So the theme is
the place and the story, and every boss here asks for something different (combat/encounters/lapidary.py).

Nine hundred years ago the Aetherians faceted the great anchor-stones here, in cutting halls under the gorge, and sealed
them when the seam moved on. The Splitstone crews blasted their way in from the South Shardcut's north wall to strip the
old cut stone, and the blasting has woken the works.

A RING round a sealed hall: the Breach Camp at the foot, then a loop you can walk either way (the Cutting Floor, the
Wash Pits in the middle, the Singing Gallery across the top), and off the gallery's far end the Grand Lens Hall, an
octagon cut like the stone it was built to shape.
    The Blast Hole ........ the south-west: the crews' way in, raw rubble and spoil
    The Breach Camp ....... the crews' camp in the first hall, tarps and powder
        1 Shotfirer Ness Callow       who blasted the way in, and hasn't put the fuses down since
    The Cutting Floor ..... the south: the long floor where the anchors were cut, the saws still standing
        2 The Old Faceter             a cutting engine nine hundred years old, and still running
    The Wash Pits ......... the middle: where the cutting water and the grit ran off
        3 The Slurry                  grit and cutting-water that got up and walked
    The Singing Gallery ... the north: the long gallery where the stones were tuned by ear
        4 Glass-Singer Ilsa Moor      the crews' finder, who hears the seam and has started to answer it
    The Grand Lens Hall ... the east: the octagon under the great lens
        5 Crew-Boss Maud Varrow       who runs the Splitstone crews, and means to carry the last uncut anchor-stone out
  heroic only (Kyle, 17 Dec 2026: "an extra boss or two in Dungeons"):
        The Lens-Warden               in the passage to the lens hall: it kept the halls shut for nine hundred years
        Tunnel-Mother Krick           in the Wash Pits' upper pool, where a Gnawer has chewed up from below
    then the fast exit, one way, out of the hall's east door and back up into the gorge

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: the halls are the shapes of the stones that were cut in them. There's a pear, a
baguette and an emerald cut, with the facets lit in the floor, and the last one's a brilliant.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (12,111) <-> the South Shardcut, the blast hole in the gorge's north wall
  FAST_EXIT (149,56) -> the South Shardcut, past Maud Varrow
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "The Lapidary"
BAKED = "assets/tiles/sky/baked_lapidary"
REGION = "The South Shardcut"
DOOR = (12, 111)
FAST_EXIT = (149, 56)
SLUG = {NAME: "lapidary"}
DESC = {NAME: "The Aetherians' cutting halls under the gorge, sealed for nine hundred years. Every hall was built in the shape of a cut stone, with its "
              "facets drawn in light across the floor. The Splitstone crews have blasted their way in to strip them."}
EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.38},
               light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.3},
               particles={"sprites": ["p_shard_crystal", "p_dust_puff"], "count": 4, "size": 0.32, "fall": 2, "wind": 1, "sway": 5, "spin": 10})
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


_CUT = [("cs_cut_crystal_lantern", 5), ("cs_crystal_burst", 4), ("kh_quarry_blocks", 4), ("cs_cut_block_stack", 4)]
_CREW = [("cs_tarp_crates", 4), ("cs_cutters_rack", 5), ("cs_crystal_haul_cart", 4), ("gob_explosive_barrels", 4)]
#: the facets of each cut, as lines between points
_FACETS = [(48, 72, 58, 80), (106, 72, 96, 80), (48, 98, 58, 90), (106, 98, 96, 90), (58, 80, 96, 80), (58, 90, 96, 90), (58, 80, 58, 90), (96, 80, 96, 90),
           (16, 6, 26, 12), (16, 27, 26, 21), (104, 6, 94, 12), (104, 27, 94, 21), (26, 12, 94, 12), (26, 21, 94, 21), (26, 12, 26, 21), (94, 12, 94, 21),
           (74, 33, 74, 60), (55, 53, 74, 42), (93, 53, 74, 42), (63, 62, 74, 50), (85, 62, 74, 50)]
_BRILLIANT = [(128 + 17 * math.cos(math.radians(a)), 57 + 27 * math.sin(math.radians(a))) for a in range(22, 382, 45)]
PLANS = {
    NAME: dict(
        seed=1131, size=(150, 112), door=DOOR, start=(12, 106), more_doors=[FAST_EXIT],
        rooms={"The Blast Hole": room(lobes((14, 99, 12, 9), (24, 93, 9, 7)), "rubble", edge=[("ae_rubble", 5), ("cs_spoil_pile", 4)]), "The Breach Camp": room(poly((6, 60), (36, 58), (42, 64), (40, 86), (30, 91), (10, 89), (4, 78)), "rubble", edge=_CREW),
               "The Cutting Floor": room(poly((54, 70), (100, 70), (110, 78), (110, 93), (100, 101), (54, 101), (44, 93), (44, 78)), "stone", edge=[]), "The Wash Pits": room(poly((74, 30), (82, 38), (92, 48), (96, 57), (90, 64), (74, 67), (58, 64), (52, 57), (56, 48), (66, 38)), "wet", edge=[]),
               "The Singing Gallery": room(rect(12, 4, 108, 29, 4), "stone", edge=[]), "The Grand Lens Hall": room(poly((120, 26), (136, 26), (148, 42), (148, 72), (136, 88), (120, 88), (108, 72), (108, 42)), "stone", edge=[]),
               **{f"_f{i}": room(_line(*f, 1.6), "facet", **_quiet) for i, f in enumerate(_FACETS)}, **{f"_b{i}": room(_line(*_BRILLIANT[i], *_BRILLIANT[(i + 3) % 8], 1.6), "facet", **_quiet) for i in range(8)}, **{f"_r{i}": room(_line(*_BRILLIANT[i], *_BRILLIANT[(i + 1) % 8], 1.6), "facet", **_quiet) for i in range(8)},
               "_p1": room(lobes((62, 56, 6, 5)), "water", **_quiet), "_p2": room(lobes((86, 56, 6, 5)), "water", **_quiet), "_p3": room(lobes((74, 45, 4, 5)), "water", **_quiet),
               "_c1": room(rect(3, 40, 12, 48, 2), "stone", **_quiet), "_c2": room(rect(114, 98, 124, 106, 2), "stone", **_quiet), "_c3": room(rect(137, 6, 147, 15, 2), "stone", **_quiet)},
        links=[([(24, 94), (24, 84)], 10, "rubble"), ([(38, 80), (50, 84)], 10, "rubble"), ([(22, 62), (22, 26)], 9, "stone"), ([(74, 74), (74, 62)], 11, "stone"), ([(74, 36), (74, 24)], 9, "stone"), ([(104, 16), (128, 16), (128, 32)], 11, "stone"), ([(144, 56), (149, 56)], 7, "stone"), ([(7, 44), (22, 44)], 5, "stone"), ([(106, 96), (118, 102)], 5, "stone"), ([(130, 12), (142, 11)], 5, "stone")],
        solid_floors=("water",), glows=[("facet", (190, 140, 255), 1.8, .28), ("water", (90, 210, 230), 2.4, .30)],
        floors={"rubble": (CG + "amethyst_gravel", .72), "stone": (CG + "violet_flagstones", .74), "wet": (CG + "pool_stone", .74), "facet": (CG + "amethyst_veins", 1.35), "water": (CG + "cyan_pool", .80)}, walls={"wall": (CG + "wall_amethyst", .56)}, cfg=dict(ao=0.38, lip_col=(0.74, 0.64, 0.86), deep_dark=0.42, foam_col=(190, 240, 245)),
        bosses=[(24, 72, "Shotfirer Ness Callow"), (98, 85, "The Old Faceter"), (74, 55, "The Slurry"), (60, 16, "Glass-Singer Ilsa Moor"), (128, 60, "Crew-Boss Maud Varrow")], final="Crew-Boss Maud Varrow", heroic_bosses=[(128, 34, "The Lens-Warden"), (74, 38, "Tunnel-Mother Krick")], chests=[(7, 43), (119, 102), (142, 10)],
        dressing=[("cs_bandit_tarp_tent", 12, 66, 6, "core"), ("cs_bandit_tarp_tent", 34, 64, 6, "core"), ("vot_fire_pit", 16, 80, 4, "core"), ("gob_dynamite_crate", 36, 78, 4, "core"), ("cs_crystal_saw_frame", 64, 77, 7, "core"), ("cs_crystal_saw_rig", 80, 77, 7, "core"), ("ab_crystal_lathe", 64, 97, 5, "core"), ("cs_crystal_winch", 84, 97, 5, "core"), ("cs_cut_block_stack", 50, 86, 5, "core"), ("cs_sluice_gate", 64, 65, 5, "core"), ("cs_valve_wheel", 85, 65, 4, "core"),
                  *_rows("ud_crystal_float", 5, (36, 52, 68, 84), (10,)), *_rows("cs_cut_crystal_lantern", 5, (30, 90), (26,)), ("ae_lens_bench", 44, 26, 5, "core"), ("ae_lens_bench", 76, 26, 5, "core"), ("cs_broken_lens", 128, 46, 11, "core"), ("cs_magister_lens_statue", 114, 44, 8, "core"), ("cs_magister_lens_statue", 142, 44, 8, "core"), ("cs_magister_lens_statue", 114, 76, 8, "core"), ("cs_magister_lens_statue", 142, 76, 8, "core"), ("ae_crystal_crates", 128, 82, 4, "core")]),
}
PACKS = {
    NAME: [
            (13, [(15, 96, "Splitstone Breacher"), (18, 94, "Splitstone Watchman"), (22, 96, "Splitstone Breacher"), (17, 99, "Splitstone Blaster")]),
            (13, [(10, 75, "Splitstone Breacher"), (14, 71, "Splitstone Blaster"), (8, 71, "Splitstone Watchman"), (16, 78, "Splitstone Breacher")]),
            (14, [(34, 69, "Splitstone Breacher"), (36, 70, "Splitstone Blaster"), (33, 74, "Splitstone Watchman"), (36, 73, "Splitstone Breacher"), (31, 75, "Splitstone Blaster")]),
            (14, [(22, 49, "Splitstone Watchman"), (22, 44, "Splitstone Breacher"), (22, 36, "Splitstone Blaster"), (22, 31, "Splitstone Breacher")]),
            (14, [(51, 81, "Facet Sentinel"), (55, 85, "Polishing Drone"), (51, 88, "Polishing Drone"), (58, 81, "Lapidary Shardling")]),
            (14, [(75, 85, "Facet Sentinel"), (77, 86, "Polishing Drone"), (79, 84, "Lapidary Shardling"), (73, 87, "Lapidary Shardling"), (76, 88, "Polishing Drone")]),
            (15, [(93, 90, "Facet Sentinel"), (95, 95, "Facet Sentinel"), (91, 97, "Polishing Drone"), (97, 86, "Polishing Drone")]),
            (15, [(59, 59, "Silt Crawler"), (60, 62, "Silt Crawler"), (58, 61, "Lapidary Shardling"), (63, 58, "Silt Crawler")]),
            (15, [(87, 57, "Silt Crawler"), (89, 61, "Silt Crawler"), (91, 59, "Lapidary Shardling"), (87, 62, "Lapidary Shardling"), (86, 60, "Silt Crawler")]),
            (15, [(31, 16, "Splitstone Breacher"), (34, 20, "Splitstone Watchman"), (38, 15, "Splitstone Blaster"), (33, 13, "Lapidary Shardling")]),
            (15, [(77, 16, "Facet Sentinel"), (79, 17, "Lapidary Shardling"), (81, 15, "Lapidary Shardling"), (83, 16, "Polishing Drone")]),
            (16, [(97, 13, "Splitstone Breacher"), (98, 19, "Splitstone Blaster"), (100, 11, "Splitstone Watchman"), (95, 20, "Splitstone Breacher"), (100, 17, "Splitstone Blaster")]),
            (16, [(113, 16, "Splitstone Breacher"), (116, 14, "Splitstone Blaster"), (120, 17, "Splitstone Watchman"), (115, 17, "Splitstone Breacher")]),
            (16, [(125, 72, "Facet Sentinel"), (127, 74, "Lapidary Shardling"), (131, 73, "Lapidary Shardling"), (129, 76, "Facet Sentinel")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED, desc=DESC[_n], effects=EFFECTS, packs=PACKS[_n])
KIT = CaveKit("lapidary", PLANS)
SKIPPED = KIT.E.SKIPPED
SPEC = PLANS[NAME]
BOSSES = {}


def build(name=NAME):
    zone, b = KIT.build(name)
    BOSSES.clear()
    BOSSES.update({n: (x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def generate(name=NAME):
    return KIT.generate(name)


def trash():
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in SPEC["packs"]]


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
