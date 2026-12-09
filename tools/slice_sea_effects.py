#!/usr/bin/env python3
"""Kyle's underwater effects sheet (9 Dec 2026, 3x2 on magenta) -> the renderer's effect art.

    PYTHONPATH=. python3 tools/slice_sea_effects.py

  rays      -> assets/effects/light/light_underwater_rays.png      sun shafts from the surface, added (on black)
  jellyfish -> assets/effects/life/life_jellyfish.png              passers-by (RGBA)
  manta     -> assets/effects/life/life_manta.png
  turtle    -> assets/effects/life/life_sea_turtle.png
  plankton  -> assets/effects/weather/uw_plankton.png              drifting specks, added (on black)
  motes     -> assets/effects/weather/uw_bio_motes.png             the abyss's glowing motes, added (on black)

The creatures are keyed the same way as the backdrops (tools/slice_sea_backdrops.key_out). The added layers go onto
black, which is how the renderer's light and weather layers read "nothing here" (glow_on_black).
"""
from pathlib import Path

import numpy as np
from PIL import Image

from tools.slice_sea_backdrops import key_out

ROOT = Path(__file__).resolve().parent.parent
SHEET = ROOT / "assets/source_art/sea/sea_effects_sheet.png"
E = ROOT / "assets/effects"
#: cell (col, row) -> (folder, name, on black?, out size)
CELLS = {
    (0, 0): ("light", "light_underwater_rays", True, 512),
    (1, 0): ("life", "life_jellyfish", False, 256),
    (2, 0): ("life", "life_manta", False, 256),
    (0, 1): ("life", "life_sea_turtle", False, 256),
    (1, 1): ("weather", "uw_plankton", True, 512),
    (2, 1): ("weather", "uw_bio_motes", True, 512),
}


def glow_on_black(cell):
    """A soft glow on magenta can't be un-mixed (it IS mixed, all the way out), so build the light from green, which
    the magenta has none of: green is the glow's strength, and red and blue are held to it, so cyan, white and gold
    light stay themselves and the magenta haze round them goes to nothing."""
    a = np.asarray(cell).astype(np.float32)
    g = np.clip(a[..., 1] - 4, 0, 255)
    rgb = np.stack([np.minimum(a[..., 0], g * 1.1), g, np.minimum(a[..., 2], g * 1.2)], -1)
    h, w = g.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.clip(np.minimum.reduce([xs, w - 1 - xs, ys, h - 1 - ys]) / 12.0, 0, 1)[..., None]
    return Image.fromarray(np.clip(rgb * edge, 0, 255).astype(np.uint8), "RGB")


def main():
    sheet = Image.open(SHEET).convert("RGB")
    cw, ch = sheet.width // 3, sheet.height // 2
    for (c, r), (folder, name, black, size) in CELLS.items():
        cell = sheet.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
        k = key_out(cell, feather=6)
        if black:
            out = glow_on_black(cell).resize((size, size), Image.LANCZOS)
        else:
            k = k.crop(k.getbbox())
            s = size / max(k.size)
            out = k.resize((max(1, int(k.width * s)), max(1, int(k.height * s))), Image.LANCZOS)
        out.save(E / folder / f"{name}.png")
        print("wrote", E / folder / f"{name}.png", out.size)


if __name__ == "__main__":
    main()
