"""
The helpers most of the older caves share: CaveLayout (guarded props, flood-fill QA), pools and register_baked. The Burning Blade Coven itself is in
tools/handbuilt_first_caves.py and The Den in tools/handbuilt_last_caves.py.

Prop rule (Kyle): less is more. Common props must make sense where they sit (eggs in a nursery, bookshelves in a library), plus a few centrepieces. Every
prop goes through CaveLayout.prop, which refuses placements that sit on water or markers or that would wall off any part of the cave.
"""
import math
import os
from collections import deque

import numpy as np

from world.tilemap import Tilemap
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

DP = "assets/tiles/dungeon_props/"
OLD_DEN = "assets/tiles/the_den/props/"


# ------------------------------------------------------------------ pools
def pool_fields(pools, gx, gy):
    """Analytic smooth pools shared by the layout and the baker.
    pools: [(cx, cy, rx, ry, phase)].  Returns (shallow_extent, deep_extent)
    in tiles (>0 inside).  Integer harmonics only (no seam)."""
    s_best = np.full(np.shape(gx), -99.0, np.float32)
    d_best = np.full(np.shape(gx), -99.0, np.float32)
    for (cx, cy, rx, ry, ph) in pools:
        dx, dy = (gx - cx) / rx, (gy - cy) / ry
        a = np.arctan2(dy, dx)
        r = np.hypot(dx, dy)
        f = 1 + 0.10 * np.sin(2 * a + ph) + 0.07 * np.sin(3 * a + ph * 1.7) + 0.04 * np.sin(5 * a + ph * 0.3)
        sc = (rx + ry) / 2
        s_best = np.maximum(s_best, ((f * 0.95 - r) * sc).astype(np.float32))
        d_best = np.maximum(d_best, ((f * 0.60 - r) * sc).astype(np.float32))
    return s_best, d_best


def _apply_pools(zone, pools, deep_ok=True, shallow_only=False):
    from tools.dungeon_builder import Builder  # noqa: F401  (ensures import order)
    h, w = zone.height, zone.width
    ys, xs = np.mgrid[0:h, 0:w]
    s, d = pool_fields(pools, xs + 0.5, ys + 0.5)
    for y in range(h):
        for x in range(w):
            if zone.collision_layer[y][x] == "rock":
                continue
            if d[y, x] > 0 and not shallow_only:
                zone.set_tile(x, y, "deep_water", "base")
                zone.collision_layer[y][x] = None
            elif s[y, x] > 0:
                zone.set_tile(x, y, "shallow_water", "base")
                zone.collision_layer[y][x] = None


# ------------------------------------------------------------------ helper
class CaveLayout:
    """Builder wrapper: guarded props, flood-fill QA."""

    def __init__(self, zone, start):
        from tools.dungeon_builder import Builder, _aspect
        self.z = zone
        self.b = Builder(zone, wall_id="rock", floor_id="dirt")
        self._aspect = _aspect
        self.start = start
        self.critical = []
        self.skipped = []
        self.placed = 0

    def mark(self, kind, x, y):
        self.z.set_tile(x, y, kind, "interaction")
        if kind in ("portal", "boss_marker", "chest"):
            self.critical.append((x, y))

    def _reach(self, blocked=frozenset()):
        z = self.z
        seen = {self.start}
        q = deque([self.start])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (x + dx, y + dy)
                if n not in seen and n not in blocked and z.is_walkable(*n):
                    seen.add(n)
                    q.append(n)
        return seen

    def prop(self, name, cx, base_y, height, solid=False, fraction=0.5, avoid=2,
             where=DP, near_ok=False):
        path = f"{where}{name}.png"
        z = self.z
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        if not z.is_walkable(cx, base_y) or z.base_layer[base_y][cx] in ("shallow_water", "deep_water", "lava"):
            self.skipped.append((name, cx, base_y, "base not dry floor"))
            return False
        if not near_ok:
            for (qx, qy) in self.critical:
                if max(abs(qx - cx), abs(qy - base_y)) <= avoid:
                    self.skipped.append((name, cx, base_y, "near marker"))
                    return False
        wt = max(1, round(height * self._aspect(path)))
        ax, ay = cx - wt // 2, base_y - height + 1
        blocked = set()
        if solid:
            if solid is True:
                rows, c0, c1 = height, ax, ax + wt
            else:
                rows = max(1, round(height * fraction))
                c0 = ax + int(wt * 0.2)
                c1 = ax + max(int(wt * 0.8), int(wt * 0.2) + 1)
            for y in range(ay + height - rows, ay + height):
                for x in range(c0, c1):
                    if 0 <= x < z.width and 0 <= y < z.height and z.is_walkable(x, y):
                        blocked.add((x, y))
            if any((qx, qy) in blocked for (qx, qy) in self.critical):
                self.skipped.append((name, cx, base_y, "covers marker"))
                return False
            before = self._reach()
            after = self._reach(frozenset(blocked))
            lost = (before - blocked) - after
            if lost:
                self.skipped.append((name, cx, base_y, f"would isolate {len(lost)} tiles"))
                return False
        self.b.prop(path, cx, base_y, height, solid=solid, fraction=fraction)
        self.placed += 1
        return True

    def finish(self, targets):
        """Flood-fill QA: raise on unreachable markers or isolated walkable pockets."""
        seen = self._reach()
        missing = [t for t in targets if tuple(t[:2]) not in seen]
        if missing:
            raise AssertionError(f"{self.z.name}: unreachable {missing}")
        total = sum(self.z.is_walkable(x, y) for y in range(self.z.height) for x in range(self.z.width))
        if total != len(seen):
            raise AssertionError(f"{self.z.name}: {total - len(seen)} walkable tiles unreachable (isolated pockets)")
        return len(seen)


# ------------------------------------------------------------- registration
def register_baked(zone, baked_dir, chunk=20):
    for cy in range(0, zone.height, chunk):
        for cx in range(0, zone.width, chunk):
            fn = f"{baked_dir}/ground_{cx}_{cy}.jpg"
            if not _chunk_exists(fn):
                raise FileNotFoundError(f"{fn} - run python3 tools/bake_vot_caves.py")
            w, h = min(chunk, zone.width - cx), min(chunk, zone.height - cy)
            zone.add_ground_chunk(fn, cx, cy, w, h)
            zone.ground_chunks[-1]["exact"] = True
            zone.add_water_chunk(fn, cx, cy, w, h)
            zone.add_obstacle_chunk(fn, cx, cy, w, h)


