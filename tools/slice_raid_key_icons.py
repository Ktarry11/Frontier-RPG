#!/usr/bin/env python3
"""Slice sheet RK1 (claude/raid_keys_icon_prompt.md) into the four T1 raid keys' icons, and sheet RM1
(claude/raid_materials_icon_prompt.md) into the four raids' materials.

    PYTHONPATH=. python3 tools/slice_raid_key_icons.py tools/icon_sheets/raid_keys_rk1.png
    PYTHONPATH=. python3 tools/slice_raid_key_icons.py tools/icon_sheets/raid_materials_rm1.png --materials

The Breach Seal Sigil is violet, close to the #FF00FF key, so only the magenta CONNECTED TO THE SHEET'S EDGE is keyed
out (tools/slice_windwool_silk_icons.py does the same), with closed holes of pure magenta keyed as well, and each cell is cropped to everything in it, the horn's
feathers and the seal's sparks included. Saved at 96x96 into assets/icons/quest_items/ like the other key icons.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
COLS, ROWS, OUT = 2, 2, 96
#: the sheet's order: Gallery Zero, the Fallen Bluff, the Tempest raid, the Celestial raid
NAMES = ["raid_key_gallery_zero", "raid_key_fallen_bluff", "raid_key_tempest", "raid_key_underforge"]
#: RM1, the same order: Zero-Glass, Eclipse Ember, Stormtide Pearl, Storm-Forged Ingot
MATERIALS = ["zero_glass", "eclipse_ember", "stormtide_pearl", "storm_forged_ingot"]


def main(sheet, names=NAMES, folder="assets/icons/quest_items", holes=True):
    from slice_icon_sheet import key_magenta
    rgb = np.asarray(Image.open(sheet).convert("RGB")).astype(np.float64)
    rgba = key_magenta(rgb)
    mag = np.sqrt(((rgb - [255, 0, 255]) ** 2).sum(axis=2)) < 120
    labels, _n = ndimage.label(mag)
    edge = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))) - {0}
    bg = np.isin(labels, list(edge))
    # a hole closed in by the art (the sigil's ring, the horn's cord loop) is keyed too, but only where it's pure
    # magenta: the sigil's violet crystals sit well away from the key colour
    # (not on RM1: Zero-Glass's own glow runs close enough to the key to be punched through)
    hole = (np.sqrt(((rgb - [255, 0, 255]) ** 2).sum(axis=2)) < 70) if holes else np.zeros(mag.shape, bool)
    inside = ~ndimage.binary_dilation(bg | hole, iterations=2)
    rgba[..., 3] = np.where(inside, 255.0, rgba[..., 3])
    rgba[..., :3] = np.where(inside[..., None], rgb, rgba[..., :3])
    H, W = mag.shape
    out_dir = ROOT / folder
    for i, name in enumerate(names):
        r, c = divmod(i, COLS)
        y0, y1, x0, x1 = int(r * H / ROWS), int((r + 1) * H / ROWS), int(c * W / COLS), int((c + 1) * W / COLS)
        a = rgba[y0:y1, x0:x1, 3] > 24
        ys, xs = np.nonzero(a)
        crop = rgba[y0 + ys.min():y0 + ys.max() + 1, x0 + xs.min():x0 + xs.max() + 1]
        h, w = crop.shape[:2]
        side = int(max(h, w) * 1.06)
        sq = np.zeros((side, side, 4))
        sq[(side - h) // 2:(side - h) // 2 + h, (side - w) // 2:(side - w) // 2 + w] = crop
        Image.fromarray(sq.astype(np.uint8), "RGBA").resize((OUT, OUT), Image.LANCZOS).save(out_dir / f"{name}.png")
    print(f"  {len(names)} icons written to {folder}")


if __name__ == "__main__":
    if "--materials" in sys.argv:
        main(sys.argv[1], MATERIALS, "assets/icons/materials", holes=False)
    else:
        main(sys.argv[1])
