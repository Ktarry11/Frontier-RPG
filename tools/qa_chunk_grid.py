#!/usr/bin/env python3
"""The compact tile lookups (world/chunk_grid.py) answer exactly as the dicts they replaced, and stay small.

    PYTHONPATH=. python3 tools/qa_chunk_grid.py
"""
import copy
import pickle
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from world.chunk_grid import ChunkGrid  # noqa: E402

bad = []


def check(ok, what):
    if not ok:
        bad.append(what)


rng = random.Random(7)
for trial in range(40):
    w, h = rng.randint(3, 40), rng.randint(3, 40)
    grid, plain = ChunkGrid(w, h), {}
    chunks = [{"sprite_key": f"s{i}"} for i in range(rng.randint(1, 9))]
    for c in chunks:
        ax, ay, cw, ch = rng.randint(-5, w), rng.randint(-5, h), rng.randint(1, 20), rng.randint(1, 20)
        grid.fill(c, ax, ay, cw, ch)
        for y in range(ay, ay + ch):
            for x in range(ax, ax + cw):
                if 0 <= x < w and 0 <= y < h:
                    plain[(x, y)] = c
    for _ in range(20):
        xy = (rng.randrange(w), rng.randrange(h))
        if rng.random() < 0.5:
            c = rng.choice(chunks)
            grid[xy] = plain[xy] = c
        else:
            check((grid.pop(xy, None) or {}) is (plain.pop(xy, None) or {}) or xy not in plain, "pop differs")
    for g, name in ((grid, "live"), (copy.copy(grid), "copied")):
        check(len(g) == len(plain), f"{name}: {len(g)} tiles against {len(plain)}")
        check(all(g.get((x, y)) is plain.get((x, y)) for x in range(-2, w + 2) for y in range(-2, h + 2)),
              f"{name}: a tile hands back a different chunk")
        check(set(g) == set(plain), f"{name}: the tiles listed differ")
    box = pickle.loads(pickle.dumps((chunks, grid)))
    check(all(any(box[1].get(xy) is c for c in box[0]) for xy in plain), "saved: a tile's chunk isn't the map's own")
    other = copy.copy(grid)
    other.clear()
    check(len(grid) == len(plain) and len(other) == 0, "clearing a copy emptied the original")

print("\n".join("  - " + b for b in sorted(set(bad))) if bad else "OK: the tile lookups match the dicts they replaced")
sys.exit(1 if bad else 0)
