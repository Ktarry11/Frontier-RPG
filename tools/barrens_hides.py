"""
The Barrens' three hides (23 Dec 2026): what the land looks like from above, put on by the bakers.

    Central   a leopard. Gold grass with bare round patches in it, big and small, thick in some places and none at all in others, each with
              a broken dark ring of longer grass. Nothing'll grow in one. The tauren say something's lying down under the whole country with
              its back up, and it isn't dead. The orcs say termites.
    Northern  a tiger. Bush and bare ground, in long dark bands that wander across the whole country side by side and never touch. There
              isn't enough rain for all of it, so it's taken turns.
    Southern  a giraffe. The mud dried in plates, big as a barn floor and brown as a boot, with pale dust in the cracks between them, and
              the Rift goes through the middle like a scar in it.

It's only paint: you walk over all of it, so the zones' own modules don't know about it and the game never works it out. (It couldn't go in
them anyway: tools/ashenvale_engine.py is built on Central Barrens, and the shapes are built on that.)
"""
import numpy as np

from tools.zone_shapes import R, PAD, Shape, Shapes, kit_zone


def _roads(S, M):
    return S.many([S.stroke(r[0], (r[1] if isinstance(r[1], (int, float)) else 3.0) + 2.4) for r in M.ROADS.values()])


def _patch(S, M, *ells):
    """Where the hide shows: a couple of big ragged pieces, about a third of the country, and it's ordinary grass everywhere else (Kyle, 23 Dec
    2026: a pattern mustn't be most of the map, and think how it is to run along one that keeps repeating)."""
    return S.many([S.ell(x * M.W, y * M.H, rx * M.W, ry * M.H, rot, 7.0, seed=5 + i) for i, (x, y, rx, ry, rot) in enumerate(ells)])


def central(M):
    S = Shapes(M.W, M.H, 112)
    here = _patch(S, M, (0.33, 0.66, 0.25, 0.15, 18), (0.66, 0.27, 0.13, 0.15, 0))
    thick = S.noise(6)                                       # where the coat's thick and where it's plain
    rnd, spots, rings, taken = np.random.default_rng(112), [], [], []
    for i, (x, y) in enumerate(S.scatter(4, 4, M.W - 4, M.H - 4, 8.4, seed=2, jitter=0.34)):
        k = float(thick[min(S.h - 1, max(0, int((y + PAD) * R))), min(S.w - 1, max(0, int((x + PAD) * R)))])
        deep = float(here(np.array([x]), np.array([y]))[0])
        if k < -0.35 or rnd.random() > 0.25 + deep / 12:         # fewer and fewer of them towards the edge of it
            continue
        r = rnd.uniform(1.3, 2.3) + max(0.0, k) * 1.5
        near = [rr + 1.6 - np.hypot(x - xx, y - yy) + r + 1.6 for xx, yy, rr in taken[-120:]]
        if near and max(near) > 0:
            r -= max(near)
        if r < 0.9:
            continue
        taken.append((x, y, r))
        turn, squash = rnd.uniform(0, 180), rnd.uniform(0.68, 0.95)
        spots.append(S.ell(x, y, r, r * squash, turn, 0.6, seed=3 + i % 9))
        at = rnd.uniform(0, 360)                             # the ring round it's broken: two or three dark bars and gaps to walk in by
        n = 2 if r < 1.8 else 3
        for j in range(n):
            t = np.radians(np.linspace(at + j * 360 / n, at + j * 360 / n + 360 / n * rnd.uniform(0.55, 0.8), 6))
            c, q = np.cos(np.radians(turn)), np.sin(np.radians(turn))
            u, v = (r + 0.9) * np.cos(t), (r * squash + 0.9) * np.sin(t)
            rings.append(S.stroke([(x + uu * c - vv * q, y + uu * q + vv * c) for uu, vv in zip(u, v)], 1.5, 0.3, seed=2 + (i + j) % 7))
    spots, rings = S.many(spots) - _roads(S, M), S.many(rings) - _roads(S, M)
    kit_zone(vars(M), sunk=[(spots, 0.4)],
             ground=[("spot", ("feralas/ground/fe_gnoll_dirt.png", 1.10, 0.74, (1.04, 0.98, 0.84)), spots, 1.9, 0.9),
                     ("ruff", ("azshara/ground/az_grass_trod.png", 0.46, 0.9, (1.0, 1.0, 0.68)), rings, 2.6, 0.5)])

def northern(M):
    S = Shapes(M.W, M.H, 113)
    yy, xx = np.mgrid[0:S.h, 0:S.w].astype(np.float32)
    gx, gy = xx / R - PAD, yy / R - PAD
    t = gy * 0.93 + gx * 0.30 + 13.0 * np.sin(gx / 43.0 + 0.6) + 6.0 * np.sin(gx / 17.0 + gy / 61.0) + 5.0 * S.noise(3)
    here = _patch(S, M, (0.34, 0.60, 0.26, 0.19, -12), (0.76, 0.24, 0.14, 0.12, 10))
    fade = np.clip(1 - np.asarray(here(gx, gy)) / 14.0, 0, 3)      # the bands thin out to nothing at the edge of it
    wave = np.sin(t * 2 * np.pi / 15.5) + 0.42 * S.noise(4)
    stripes, bare = Shape(S, wave > 0.36 + fade) - _roads(S, M), Shape(S, wave < -0.30 - fade) - _roads(S, M)
    kit_zone(vars(M), sunk=[(stripes, -0.5)],
             ground=[("bare", ("feralas/ground/fe_gnoll_dirt.png", 1.08, 0.78), bare, 1.4, 1.4),
                     ("stripe", ("azshara/ground/az_grass_trod.png", 0.50, 0.95, (0.92, 1.04, 0.66)), stripes, 2.2, 0.8)])


def southern(M):
    S = Shapes(M.W, M.H, 114)
    ids, edge = S.cells(S.scatter(-4, -4, M.W + 4, M.H + 4, 13.5, seed=2, jitter=0.30))
    edge = edge + 0.7 * S.noise(5)
    yy, xx = np.mgrid[0:S.h, 0:S.w].astype(np.float32)
    here = np.asarray(_patch(S, M, (0.50, 0.49, 0.44, 0.13, 0), (0.20, 0.72, 0.13, 0.13, 0))(xx / R - PAD, yy / R - PAD))
    fade = np.clip(1 - here / 12.0, 0, 3)                          # further from the Rift the plates are small, then loose, then grass
    plates, seams = Shape(S, edge > 1.15 + 3.4 * fade) - _roads(S, M), Shape(S, (edge < 0.95) & (here > 5)) - _roads(S, M)
    pale = plates & Shape(S, ids % 5 == 2)
    kit_zone(vars(M), sunk=[(plates, -0.8)],
             ground=[("plate", ("mulgore/ground/mu_camp_earth.png", 0.92, 0.72, (1.10, 0.95, 0.80)), plates, 1.7, 0.5),
                     ("paleplate", ("mulgore/ground/mu_camp_earth.png", 1.18, 0.66, (1.10, 0.97, 0.82)), pale, 2.0, 0.5),
                     ("seam", ("feralas/ground/fe_beach_sand.png", 1.04, 0.62), seams, 2.6, 0.4)])
