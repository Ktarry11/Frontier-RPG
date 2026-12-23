"""
Durotar keeps the count (23 Dec 2026), put on by tools/bake_durotar_terrain.py.

The morning after the Integration somebody at Orgrimmar's gate took a plough and cut a line in the clay, as long as a wagon, and said that
was one. They've cut another every day since. Four and one across, four and one across, down the side of the highway and out over the flats,
bigger than they need to be because the zeppelins wanted to be able to read it. The first ones are still there by the gate, the wagons
have worn out everything in between, and the fresh ones have got as far as the sea. Newcomers are shown the one
they came in on. Nobody's agreed what happens when they run out of Durotar.

It's only paint: you walk over it, so the zone's own module doesn't know about it.
"""
import math

import numpy as np

from tools.zone_shapes import Shapes, kit_zone


def tally(M):
    S = Shapes(M.W, M.H, 125)
    base, cuts, n = M.fields, [], 0
    y = 34.0
    while y < M.H - 14:
        x = 8.0 + 3.0 * math.sin(y * 0.7)
        while x < M.W - 12:
            gx, gy = np.meshgrid(np.linspace(x - 0.6, x + 7.6, 6), np.linspace(y, y + 6.4, 5))
            f = base(gx, gy)
            fresh = y > M.H * 0.70 or (y < 60 and x > M.W * 0.45)       # the oldest by the gate and the newest by the sea
            if fresh and f["cliff"].max() < -0.1 and f["shallow"].max() < -0.6 and M.road_dist(gx, gy).max() < 0.1:
                w = lambda k: 0.35 * math.sin(x * 1.7 + y * 2.3 + k * 2.1)                     # noqa: E731  (nobody's got a steady hand with a plough)
                for k in range(4):
                    cuts.append(S.stroke([(x + k * 2.15 + w(k), y + w(k + 5)), (x + k * 2.15 + w(k + 1), y + 6.4 + w(k + 7))], [0.95, 0.55], 0.18, smooth=False, seed=n % 7 + 1))
                cuts.append(S.stroke([(x - 1.0, y + 5.0 + w(2)), (x + 7.8, y + 1.4 + w(3))], [0.95, 0.55], 0.18, smooth=False, seed=n % 7 + 2))
                n += 1
                x += 10.8
            else:
                x += 1.2
        y += 8.8
    cuts = S.many(cuts)
    kit_zone(vars(M), sunk=[(cuts, 1.2)],
             ground=[("turned", ("mulgore/ground/na_mesa_clay.png", 1.18, 0.95), cuts.grow(0.55), 2.0, 0.4), ("cut", ("mulgore/ground/mu_burial_earth.png", 0.62), cuts, 5.0, 0.2)])
    return n
