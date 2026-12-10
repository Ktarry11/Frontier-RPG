#!/usr/bin/env python3
"""Kyle's sea tile, building and prop sheets (claude/underwater_art_prompts.md ST1, PB1, PP1; 9 Dec 2026) -> the game.

    PYTHONPATH=. python3 tools/slice_sea_sheets.py [--preview OUT_DIR]

  ST1  9 ground tiles (3x3, magenta gutters) -> assets/tiles/sea/ground/<name>.png, 512 px, made seamless
  PB1  9 Pearlwatch buildings (3x3)          -> assets/buildings/<name>.png
  PP1  20 props (5x4)                         -> assets/tiles/sea/props/<name>.png

Buildings and props are keyed by magenta-ness (tools/slice_sea_backdrops.key_out), every piece of a sprite kept (a net
between two poles, a lantern on its post), then trimmed to what's left. Sources in assets/source_art/sea/.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from tools.slice_sea_backdrops import key_out, seamless, magentaness

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets/source_art/sea"

TILES = ["sea_lagoon_sand", "sea_lit_sand", "sea_seagrass", "sea_coral_rubble", "sea_reef_rock", "sea_kelp_bed",
         "pw_coral_sand", "pw_beach_grass", "pw_boardwalk"]
BUILDINGS = ["pw_stilt_house", "pw_stilt_house_large", "pw_driftwood_inn", "pw_salvage_yard", "pw_flight_roost",
             "pw_divers_hut", "pw_troll_tide_hut", "pw_castaway_hull", "pw_salvage_boat"]
PROPS = ["pw_lepa_boat", "pw_outrigger", "pw_palm", "pw_palm_cluster", "pw_pearl_basket", "pw_clam_basin",
         "pw_drying_net", "pw_tide_totem", "pw_brass_heap", "pw_lobster_pots", "pw_dive_buoy", "pw_float_lantern",
         "sea_sea_stars", "sea_tube_sponges", "sea_table_coral", "sea_kelp_clump", "sea_anemone_bed", "sea_sea_fan",
         "sea_glow_clam", "sea_barnacle_rock"]


def _runs(mask):
    """Index ranges where mask is False (the cells between the magenta gutters)."""
    out, start = [], None
    for i, m in enumerate(mask):
        if not m and start is None:
            start = i
        elif m and start is not None:
            if i - start > 20:
                out.append((start, i))
            start = None
    if start is not None and len(mask) - start > 20:
        out.append((start, len(mask)))
    return out


def tiles(sheet):
    a = np.asarray(sheet.convert("RGB")).astype(np.float32)
    bg = magentaness(a) > 150
    cols = _runs(bg.mean(0) > 0.6)
    rows = _runs(bg.mean(1) > 0.6)
    assert len(cols) == 3 and len(rows) == 3, (cols, rows)
    out = []
    for (y0, y1) in rows:
        for (x0, x1) in cols:
            pad = 4
            cell = sheet.crop((x0 + pad, y0 + pad, x1 - pad, y1 - pad)).convert("RGB")
            side = min(cell.size)
            cell = cell.crop((0, 0, side, side)).resize((512, 512), Image.LANCZOS)
            out.append(seamless(cell, band=0.18))
    return out


def _drop_scraps(k, keep=0.12):
    """Bits of the neighbouring cell's sprite that strayed over the line: every detached piece under `keep` of the
    biggest one goes. Real detached parts (a net's poles, a lantern) are far bigger than that."""
    from scipy import ndimage
    a = np.asarray(k).copy()
    lab, n = ndimage.label(a[..., 3] > 40)
    if n > 1:
        sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        big = sizes.max()
        for i, sz in enumerate(sizes, 1):
            if sz < keep * big:
                a[lab == i, 3] = 0
    return Image.fromarray(a, "RGBA")


def _unpink(k):
    """Rope and wood never have blue over green: where they do, it's the magenta seen through a mesh. Pull it back to
    the rope's own brown."""
    a = np.asarray(k).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    over = np.clip((b - g) / 30.0, 0, 1)
    a[..., 0] = r * (1 - over) + np.minimum(r, g * 1.35) * over
    a[..., 2] = b * (1 - over) + (g * 0.6) * over
    a[..., 3] = a[..., 3] * (1 - 0.85 * np.clip((b - g - 60) / 60.0, 0, 1) * (r > 150))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


#: sprites whose mesh shows the magenta through it
MESH = {"pw_drying_net", "pw_lobster_pots"}


def grid(sheet, cols, rows):
    w, h = sheet.width / cols, sheet.height / rows
    out = []
    for r in range(rows):
        for c in range(cols):
            cell = sheet.crop((int(c * w), int(r * h), int((c + 1) * w), int((r + 1) * h)))
            k = _drop_scraps(key_out(cell, feather=2))
            bb = k.getbbox()
            out.append(k.crop(bb) if bb else k)
    return out


def main(preview=None):
    made = {}
    td = ROOT / "assets/tiles/sea/ground"
    td.mkdir(parents=True, exist_ok=True)
    for name, im in zip(TILES, tiles(Image.open(SRC / "sea_st1.png"))):
        im.save(td / f"{name}.png")
        made[name] = im
    for name, im in zip(BUILDINGS, grid(Image.open(SRC / "sea_pb1.png"), 3, 3)):
        im.save(ROOT / f"assets/buildings/{name}.png")
        made[name] = im
    pd = ROOT / "assets/tiles/sea/props"
    pd.mkdir(parents=True, exist_ok=True)
    for name, im in zip(PROPS, grid(Image.open(SRC / "sea_pp1.png"), 5, 4)):
        if name in MESH:
            im = _unpink(im)
        im.save(pd / f"{name}.png")
        made[name] = im
    print(f"{len(TILES)} tiles, {len(BUILDINGS)} buildings, {len(PROPS)} props")
    if preview:
        sheet = Image.new("RGBA", (8 * 160, 5 * 170), (50, 60, 70, 255))
        for i, (n, im) in enumerate(made.items()):
            t = im.convert("RGBA")
            s = 150 / max(t.size)
            t = t.resize((max(1, int(t.width * s)), max(1, int(t.height * s))))
            sheet.alpha_composite(t, ((i % 8) * 160 + 5, (i // 8) * 170 + 5))
        sheet.convert("RGB").save(preview)
        print("preview", preview)


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None)
