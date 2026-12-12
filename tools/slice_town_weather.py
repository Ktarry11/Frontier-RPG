"""Slice Kyle's seasonal particle sheet (12 Dec 2026, a 4 x 4 grid on magenta) into the town's weather sprites.

    python3 tools/slice_town_weather.py <sheet.png> [ws1|ws2]

Each cell is keyed off the magenta with a chroma key and spill removal. The soft glows (snow, frost, the summer motes,
dandelion seeds) pick up the magenta where they're see-through, so those cells are recoloured from their brightness.
Every cell is then cut into its separate pieces (one petal, one leaf, one snowflake), which go to
assets/effects/town_weather/<cell>_<n>.png. The two "wisp" cells (the autumn wind swirl and the winter frost mist) are
kept whole, as one drifting overlay each: <cell>.png. world/town/weather.py says how each one moves.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "effects" / "town_weather"

#: each sheet's grid, row by row. WS1 is the first seasonal sheet; WS2 (Kyle, 12 Dec 2026) adds more seasonal pieces and
#: the fantasy ones the fantasy meadows shed.
SHEETS = {
    "ws1": ["cherry_petals", "blossom_petals", "spring_flowers", "green_leaves",
            "motes", "dandelion_seeds", "grass_blades", "butterflies",
            "maple_leaves", "autumn_leaves", "twigs", "wind_swirl",
            "snowflakes", "soft_snow", "ice_shards", "frost_mist"],
    "ws2": ["pink_petals", "spring_leaves", "warm_motes", "glint_seeds",
            "spring_gust", "twinkles", "red_leaves", "star_snow",
            "meadow_flowers", "pollen_haze", "mist_clouds", "tall_grass",
            "spirit_wisps", "red_petals", "violet_petals", "sparkle_streak"],
    # WS3 (Kyle, 12 Dec 2026): sakura, ice and snow, and two soft mists
    "ws3": ["sakura_petals", "sakura_blossoms", "ember_motes", "petal_swirl",
            "sakura_mixed", "white_seeds", "dew_glints", "gold_pollen",
            "crystal_snowflakes", "ice_crystals", "snow_glints", "snow_swirl",
            "frost_sparkles", "star_twinkles", "snow_mist", "snow_mist_2"],
}
CELLS = SHEETS["ws1"]
WHOLE = {"wind_swirl", "frost_mist", "spring_gust", "pollen_haze", "mist_clouds", "sparkle_streak",
         "petal_swirl", "gold_pollen", "snow_swirl", "snow_mist", "snow_mist_2"}
#: recolour from brightness: (tint, how much of the tint to use; the rest keeps the keyed colour)
RETINT = {"motes": ((255, 220, 120), 1.0), "dandelion_seeds": ((250, 248, 240), 1.0),
          "snowflakes": ((228, 240, 255), 1.0), "soft_snow": ((236, 244, 255), 1.0),
          "ice_shards": ((190, 220, 255), 0.75), "frost_mist": ((225, 236, 252), 1.0),
          "wind_swirl": ((235, 230, 220), 0.7),
          "warm_motes": ((255, 214, 130), 1.0), "glint_seeds": ((252, 248, 238), 1.0),
          "spring_gust": ((250, 236, 240), 0.6), "twinkles": ((205, 228, 255), 1.0),
          "star_snow": ((232, 242, 255), 1.0), "pollen_haze": ((255, 222, 120), 1.0),
          "mist_clouds": ((232, 238, 250), 1.0), "spirit_wisps": ((170, 205, 255), 0.85),
          "violet_petals": ((200, 190, 255), 0.5), "sparkle_streak": ((240, 232, 255), 0.8),
          "ember_motes": ((255, 205, 120), 1.0), "petal_swirl": ((252, 236, 242), 0.55),
          "white_seeds": ((252, 248, 240), 1.0), "dew_glints": ((215, 232, 255), 1.0),
          "gold_pollen": ((255, 220, 120), 1.0), "crystal_snowflakes": ((228, 240, 255), 1.0),
          "ice_crystals": ((200, 218, 255), 0.6), "snow_glints": ((232, 242, 255), 1.0),
          "snow_swirl": ((235, 242, 255), 0.85), "frost_sparkles": ((226, 236, 255), 1.0),
          "star_twinkles": ((242, 246, 255), 1.0), "snow_mist": ((235, 240, 252), 1.0),
          "snow_mist_2": ((235, 240, 252), 1.0)}
#: cells whose pieces keep a pink fringe from the key get a harder spill pull
HARD_SPILL = {"grass_blades", "green_leaves", "twigs", "spring_leaves", "tall_grass", "red_leaves", "meadow_flowers"}
MAX_PIECES = 14
MIN_AREA = 90


def key(a):
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    mag = np.minimum(R, B) - G
    alpha = np.clip((215 - mag) / 110, 0, 1)
    return alpha


def despill(rgb, hard=False):
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    spill = np.clip(np.minimum(R, B) - (G + (25 if hard else 60)), 0, None)
    out = rgb.copy()
    out[..., 0] -= spill * 0.85
    out[..., 2] -= spill * 0.85
    return np.clip(out, 0, 255)


def retint(rgb, tint, amount):
    lum = rgb.max(axis=2, keepdims=True) / 255.0
    tinted = lum * np.array(tint, np.float32)
    return np.clip(tinted * amount + rgb * (1 - amount), 0, 255)


def main(sheet, which="ws1"):
    cells = SHEETS[which]
    a = np.asarray(Image.open(sheet).convert("RGB")).astype(np.float32)
    H, W = a.shape[:2]
    ch, cw = H // 4, W // 4
    OUT.mkdir(parents=True, exist_ok=True)
    for name in cells:                              # only this sheet's pieces are replaced
        for old in OUT.glob(f"{name}*.png"):
            if old.stem == name or (old.stem.rsplit("_", 1)[0] == name and name not in WHOLE):
                old.unlink()
    made = {}
    for n, name in enumerate(cells):
        r, c = divmod(n, 4)
        cell = a[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw]
        alpha = key(cell)
        inset = 6                                   # the sheet's cells bleed a little at their edges
        alpha[:inset], alpha[-inset:], alpha[:, :inset], alpha[:, -inset:] = 0, 0, 0, 0
        rgb = despill(cell, name in HARD_SPILL)
        if name in RETINT:
            rgb = retint(rgb, *RETINT[name])
        rgba = np.dstack([rgb, alpha * 255]).astype(np.uint8)
        if name in WHOLE:
            ys, xs = np.nonzero(alpha > 0.04)
            Image.fromarray(rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).save(OUT / f"{name}.png")
            made[name] = 1
            continue
        # pieces: what's solid enough, grown a little so a petal keeps its soft edge with it
        solid = ndimage.binary_dilation(alpha > 0.25, iterations=3)
        lab, count = ndimage.label(solid)
        boxes = ndimage.find_objects(lab)
        sizes = ndimage.sum(np.ones_like(alpha), lab, range(1, count + 1))
        order = [i for i in np.argsort(-sizes) if sizes[i] >= MIN_AREA][:MAX_PIECES]
        k = 0
        for i in order:
            ys, xs = boxes[i]
            piece = rgba[ys, xs].copy()
            piece[..., 3] = (piece[..., 3] * (lab[ys, xs] == i + 1)).astype(np.uint8)
            Image.fromarray(piece).save(OUT / f"{name}_{k}.png")
            k += 1
        made[name] = k
    for name, k in made.items():
        print(name, k)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "ws1")
