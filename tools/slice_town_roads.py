#!/usr/bin/env python3
"""Slice the town's road surfaces sheet (RD1, claude/town_buildings_tb2_tb4_prompts.md) into seamless textures.

    python3 tools/slice_town_roads.py tools/tile_sheets/town_rd1.png
    python3 tools/slice_town_roads.py tools/tile_sheets/town_rd2.png rd2

A 4 x 2 grid of cells, left to right then top to bottom, named NAMES. Generated "seamless" textures rarely are, so
each cell is made to tile here: the cell is laid over a copy of itself rolled by half in each direction, the copy
showing only near the edges (a smooth weight that is 1 in the middle and 0 at the border). The edges then come from
the middle of the picture, which continues into itself, and the seams vanish. Output: assets/tiles/frontier_town/roads/.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/frontier_town/roads"
SHEETS = {
    "rd1": (4, 2, ["road_brick", "road_boardwalk", "road_gravel", "road_sand",
                   "road_snow", "road_terracotta", "road_elven", "road_seamglass"]),
    # RD2 (Kyle, 12 Dec 2026: "another 16 road options... variety is the spice of life")
    "rd2": (4, 4, ["road_basalt", "road_limestone", "road_mud", "road_corduroy",
                   "road_shell", "road_sandstone", "road_pine", "road_autumn",
                   "road_reed", "road_ash", "road_glowmoss", "road_moonstone",
                   "road_orcish", "road_frostslate", "road_mosaic", "road_overgrown"]),
    # MF1 (Kyle, 12 Dec 2026: sixteen meadows and flower beds to paint as ground covers, world/town/roads.py COVERS)
    "mf1": (4, 4, ["cover_poppies", "cover_lupines", "cover_cornflowers", "cover_forget_me_nots",
                   "cover_tulips", "cover_pansies", "cover_dandelions", "cover_fireweed",
                   "cover_blossom_petals", "cover_marigolds", "cover_wild_roses", "cover_edelweiss",
                   "cover_moonflowers", "cover_frost_flowers", "cover_desert_bloom", "cover_crocus"]),    # MF2 (Kyle, 12 Dec 2026: "I wanted fantasy ones that can be unlocked"): sixteen fantasy meadows, each earned
    # (world/town/roads.py FANTASY)
    # IF1 (claude/town_interiors_art_prompts.md): 36 indoor floors, seamless, for the town's interiors
    "if1": (6, 6, """floor_pine floor_oak floor_weathered floor_parquet floor_split_log floor_straw
        floor_flagstone floor_slate floor_hearthstone floor_terracotta floor_adobe_tile floor_clay
        floor_bamboo floor_reed floor_frost floor_fur_stone floor_hide floor_painted
        floor_elven floor_moonstone floor_living_wood floor_seam floor_floating floor_starfield
        floor_tavern floor_inn floor_hall_marble floor_bank floor_shop floor_shrine
        floor_carpet_red floor_carpet_green floor_carpet_blue floor_patchwork floor_tribal_rug floor_fur_carpet""".split()),
    "mf2": (4, 4, ["cover_starlily", "cover_twilight_lily", "cover_sunfire_lily", "cover_starlight_lily", "cover_bloodrose", "cover_glowcap", "cover_pearl_lily", "cover_arcane_wisp", "cover_moonbell", "cover_flame_lily", "cover_storm_iris", "cover_fey_plume", "cover_emberbud", "cover_silverfrost_lily", "cover_duskheart", "cover_sky_lotus"]),
}
INSET = 6


def seamless(a):
    h, w = a.shape[:2]
    rolled = np.roll(np.roll(a, h // 2, axis=0), w // 2, axis=1)
    ys = np.minimum(np.arange(h), h - 1 - np.arange(h)) / (h / 2)
    xs = np.minimum(np.arange(w), w - 1 - np.arange(w)) / (w / 2)
    wgt = np.clip(np.minimum(ys[:, None], xs[None, :]) * 3.0, 0, 1)[..., None]
    return a * wgt + rolled * (1 - wgt)


#: sheets whose textures go somewhere other than the roads (the town's indoor floors, IF1)
OUT_OF = {"if1": ROOT / "assets/tiles/frontier_town/interiors"}


def main(sheet, which="rd1"):
    cols, rows, names = SHEETS[which]
    out = OUT_OF.get(which, OUT)
    im = Image.open(sheet).convert("RGB")
    W, H = im.size
    cw, ch = W / cols, H / rows
    out.mkdir(parents=True, exist_ok=True)
    for i, name in enumerate(names):
        x0, y0 = int((i % cols) * cw) + INSET, int((i // cols) * ch) + INSET
        cell = im.crop((x0, y0, int(x0 + cw) - 2 * INSET, int(y0 + ch) - 2 * INSET))
        a = seamless(np.asarray(cell, np.float32))
        Image.fromarray(np.clip(a, 0, 255).astype("uint8")).save(out / f"{name}.png")
        print(name, cell.size)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "rd1")
