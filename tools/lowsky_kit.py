"""What the two maps under the Low Sky share (docs/low_sky_brief.md, 24 Dec 2026): black rock, black water and pale moss. Old art, all of it."""
import random

from tools import caverns_kit as K

DW, CS, FT, FE, PL, MG, CL = "deadwind/ground/", "caelora/ground/", "frontier_town/ground/", "feralas/ground/", "plaguelands/ground/", "moonglade/ground/", "cold_lands/ground/"
REGION = "Under the Badlands - The Low Sky"
PLANKS = (MG + "mg_boardwalk.png", 0.8, 0.55, (0.86, 0.96, 1.1))
SETTS = (DW + "dw_broken_cobble.png", 1.3, 0.55, (0.94, 1.0, 1.1))


def dark(**over):
    s = dict(forest_floor=(DW + "dw_cave_floor.png", 1.18, 0.75, (0.92, 1.0, 1.12)), forest_grass=(CS + "cs_glow_moss.png", 0.52, 0.55, (0.86, 1.0, 1.08)), fern_floor=(PL + "pl_grey_moss.png", 0.8, 0.7, (0.84, 1.0, 1.1)),
             root_earth=(DW + "dw_scree.png", 0.95, 0.7, (0.9, 1.0, 1.12)), needle_mulch=(DW + "dw_scree.png", 0.8, 0.7, (0.9, 1.0, 1.12)), bluebell=(CS + "cs_glow_moss.png", 0.7, 0.7, (0.9, 1.0, 1.1)),
             road_centre=(DW + "dw_gorge_floor.png", 1.3, 0.6, (0.98, 1.0, 1.06)), road_edge=(DW + "dw_scree.png", 1.0, 0.6, (0.94, 1.0, 1.1)),
             lake_shallow=(DW + "dw_stopped_water.png", 0.44, 0.5, (0.7, 0.92, 1.2)), lake_deep=(DW + "dw_black_pond.png", 0.42, 0.4, (0.6, 0.8, 1.2)), stream_bed=DW + "dw_stopped_water.png",
             beach=(DW + "dw_scree.png", 1.2, 0.6, (0.92, 1.0, 1.12)), wet_sand=(DW + "dw_scree.png", 0.66, 0.6, (0.84, 0.98, 1.16)), rocky_ground=(DW + "dw_scree.png", 1.0, 0.5, (0.92, 1.0, 1.1)),
             cliff_a=(DW + "dw_cave_wall.png", 0.9, 0.6, (0.9, 1.0, 1.14)), cliff_b=(DW + "dw_cave_wall.png", 0.78, 0.6, (0.9, 1.0, 1.14)), satyr_earth=(DW + "dw_gorge_floor.png", 0.9, 0.7, (0.94, 1.0, 1.1)))
    s.update(over)
    return K.sheet(**s)


def stars(isles, lines, n, seed, w, h, keep=3.4, off=2.6):
    """[(x, y)] for n small lights lying on the water, and never two on top of each other: it's the sky, and the lake's giving it back."""
    rng, out, tries = random.Random(seed), [], 0

    def dry(x, y):
        if any(((x - a) / (rx + off)) ** 2 + ((y - b) / (ry + off)) ** 2 < 1 for a, b, rx, ry in isles):
            return True
        for (ax, ay), (bx, by) in lines:
            k = max(0.0, min(1.0, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / max(1e-6, (bx - ax) ** 2 + (by - ay) ** 2)))
            if (x - ax - k * (bx - ax)) ** 2 + (y - ay - k * (by - ay)) ** 2 < (3.0 + off) ** 2:
                return True
        return False
    while len(out) < n and tries < n * 80:
        tries += 1
        x, y = round(rng.uniform(3, w - 3), 1), round(rng.uniform(3, h - 3), 1)
        if all((x - a) ** 2 + (y - b) ** 2 > keep ** 2 for a, b in out) and not dry(x, y):
            out.append((x, y))
    return out


_T = lambda n, h: (K.where(n) + n + ".png", h)      # noqa: E731
TREES = {"big": [_T("cs_glow_moss_curtain", 5), _T("wt_glow_tree", 8)], "mid": [_T("cs_lantern_fungus", 4), _T("mg_glow_mushroom_ring", 3)], "small": [_T("mg_glow_mushroom_ring", 2), _T("cs_glow_mushrooms", 2)], "woods": [_T("wt_glow_tree", 7), _T("ash_glow_mushroom_ring", 4)]}
CLUTTER = [(0.012, 20, "mg_glow_mushroom_ring", 2, K.where("mg_glow_mushroom_ring")), (0.008, 26, "cs_glow_mushrooms", 3, K.where("cs_glow_mushrooms"))]
