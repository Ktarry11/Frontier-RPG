#!/usr/bin/env python3
"""Bake each founding biome's ground for the player's town (world/town/biomes.py).

    PYTHONPATH=. python3 tools/bake_town_ground.py [biome ...]      (default: every biome)

The town is built at runtime and grows without limit, so its ground can't be one painting of a fixed map. Each biome
gets a FIELD of FIELD x FIELD tiles, baked once from its materials by the terrain painter (tools/terrain_painter.py)
into 20-tile chunks, and the town lays that field down repeating (world/town/town_map.py). No roads and no features
are painted in: the player builds those.

Materials are copied into assets/tiles/frontier_town/materials/ (the painter reads one folder), and each biome's
chunks go to assets/tiles/frontier_town/baked_<biome>/ground_<x>_<y>.webp.
"""
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

from tools.terrain_painter import Painter      # noqa: E402
from world.town.biomes import BIOMES, ORDER, baked_dir   # noqa: E402

#: The repeating field, in tiles. A multiple of 20 (the chunk) and of 12 (a land chunk), so both grids line up.
FIELD = 120
CHUNK = 20
MAT_DIR = ROOT / "assets/tiles/frontier_town/materials"


def bake(biome_id):
    b = BIOMES[biome_id]
    MAT_DIR.mkdir(parents=True, exist_ok=True)
    names = []
    variants = {}
    for stem, _w in b["ground"]:
        name = Path(stem).name
        shutil.copyfile(ROOT / "assets/tiles" / f"{stem}.png", MAT_DIR / f"{name}.png")
        names.append(name)
        # a second look of the same ground, blended in by noise, so the 256-px texture doesn't repeat on a grid
        # (Kyle: "having a repeating pattern like that looks weird")
        for alt in (f"{stem}2", f"{stem[:-2]}_b" if stem.endswith("_a") else None):
            if alt and (ROOT / "assets/tiles" / f"{alt}.png").exists():
                shutil.copyfile(ROOT / "assets/tiles" / f"{alt}.png", MAT_DIR / f"{Path(alt).name}.png")
                variants[name] = Path(alt).name
                break
    P = Painter(FIELD, FIELD, MAT_DIR, seed=sum(map(ord, biome_id)))
    materials, scores = {}, {}
    for i, ((stem, w), name) in enumerate(zip(b["ground"], names)):
        materials[name] = (name, variants.get(name), 1.0)
        # big soft patches, the first material most common
        scores[name] = (P.noise(10.0 + 3 * i, f"m{i}", octaves=3) * 1.4 + P.noise(3.0, f"f{i}", octaves=2) * 0.4) * w
    out = ROOT / baked_dir(biome_id)
    P.bake(materials, scores, out, chunk_tiles=CHUNK)
    return out


if __name__ == "__main__":
    which = sys.argv[1:] or ORDER
    for bid in which:
        print(bid, "->", bake(bid))
