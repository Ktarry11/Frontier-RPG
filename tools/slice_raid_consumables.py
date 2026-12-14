#!/usr/bin/env python3
"""Slice Kyle's sheet RC1 (claude/raid_consumables_art_prompt.md) into the twelve raid brews' and meals' icons.

    PYTHONPATH=. python3 tools/slice_raid_consumables.py tools/icon_sheets/raid_consumables_rc1.png

The sheet is on GREEN, not magenta, because Gallery Zero's violet glass sits close to magenta. The green connected to
the sheet's edge is keyed out, the green that bleeds onto the edges of the art is pulled back to grey, and each cell is
cropped to what's in it, padded square and saved at 32x32 into assets/icons/consumables/<id>.png, the size every other
consumable icon is. Then tools/build_raid_crafting.py --write puts each one in the game.

RECOLOURS (Kyle, 14 Dec 2026: "Feel free to recolor potions as needed"): the raid kit's other ten (the fourth flask,
the guardian and battle elixirs that weren't on the sheet, two meals and the drinks) are the sheet's own art with the
hue turned, each from a different piece so no two icons match; the two meals are mirrored as well.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
COLS, ROWS, OUT = 4, 3, 32
#: the sheet's order, row by row
NAMES = ["raid_flask_storm_forge", "raid_elixir_thanes_draught", "raid_feast_forge_hall", "raid_flask_zero_light",
         "raid_elixir_mirror_tonic", "raid_potion_zero_glass_mana", "raid_meal_survey_camp_stew", "raid_flask_undertow",
         "raid_elixir_drowned_eye", "raid_potion_stormtide_healing", "raid_meal_pearl_divers_chowder",
         "raid_meal_tidewardens_steak"]


#: new id -> (the sheet piece it's made from, hue turn in degrees, saturation multiplier, mirrored)
RECOLOURS = {
    "raid_flask_thunderhall": ("raid_flask_storm_forge", 165, 1.1, False),
    "raid_drink_thunderhall_mead": ("raid_elixir_thanes_draught", 22, 1.25, True),
    "raid_elixir_lattice_sight": ("raid_potion_zero_glass_mana", -32, 1.0, False),
    "raid_elixir_gate_thane": ("raid_potion_stormtide_healing", -145, 1.05, False),
    "raid_elixir_pearl_calm": ("raid_flask_undertow", 55, 1.1, False),
    "raid_elixir_glass_skin": ("raid_elixir_mirror_tonic", -185, 1.5, False),
    "raid_drink_zero_glass_tea": ("raid_flask_zero_light", -85, 1.0, False),
    "raid_drink_deep_eye_grog": ("raid_elixir_drowned_eye", -175, 1.0, False),
    "raid_meal_stormfin_steak": ("raid_meal_tidewardens_steak", -18, 1.35, True),
    "raid_meal_saffron_bisque": ("raid_meal_pearl_divers_chowder", 18, 1.7, True),
}


def recolour(img, turn, sat, mirror):
    """The hue turned on everything coloured (greys, blacks and whites stay), the colour pushed by sat."""
    rgba = np.asarray(img.convert("RGBA")).astype(np.float64)
    hsv = np.asarray(img.convert("RGB").convert("HSV")).astype(np.float64)
    coloured = hsv[..., 1] > 40
    hsv[..., 0] = np.where(coloured, (hsv[..., 0] + turn * 255.0 / 360.0) % 255.0, hsv[..., 0])
    hsv[..., 1] = np.where(coloured, np.clip(hsv[..., 1] * sat, 0, 255), hsv[..., 1])
    rgb = np.asarray(Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB"))
    out = Image.fromarray(np.dstack([rgb, rgba[..., 3].astype(np.uint8)]), "RGBA")
    return out.transpose(Image.FLIP_LEFT_RIGHT) if mirror else out


def key_green(rgb):
    """RGBA with the edge-connected green background gone and the green fringe on the art neutralised."""
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    green = (g - np.maximum(r, b))                       # how much greener than anything else
    bg_like = green > 90
    labels, _n = ndimage.label(bg_like)
    edge = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))) - {0}
    bg = np.isin(labels, list(edge))
    alpha = np.where(bg, 0.0, 255.0)
    # a soft edge: the rim of the art that's still part green fades out with it
    rim = ndimage.binary_dilation(bg, iterations=2) & ~bg
    soft = np.clip(1.0 - (green - 30) / 60.0, 0, 1) * 255.0
    alpha = np.where(rim, np.minimum(alpha, soft), alpha)
    # spill: no pixel of the art keeps more green than its other channels can carry
    out = rgb.copy()
    cap = np.maximum(r, b) + 12
    out[..., 1] = np.where(~bg & (g > cap), cap, g)
    return np.dstack([out, alpha]).clip(0, 255).astype(np.uint8)


def main(sheet):
    rgb = np.asarray(Image.open(sheet).convert("RGB")).astype(np.float64)
    rgba = key_green(rgb)
    h, w = rgba.shape[:2]
    cw, ch = w / COLS, h / ROWS
    dest = ROOT / "assets/icons/consumables"
    for i, name in enumerate(NAMES):
        c, r = i % COLS, i // COLS
        cell = rgba[int(r * ch):int((r + 1) * ch), int(c * cw):int((c + 1) * cw)]
        a = cell[..., 3] > 20
        lab, n = ndimage.label(a)
        if n == 0:
            print(f"  {name}: empty cell")
            return 1
        # keep the art and anything close to it; drop specks
        sizes = ndimage.sum(a, lab, range(1, n + 1))
        keep = np.isin(lab, [k + 1 for k, s in enumerate(sizes) if s >= max(40, 0.01 * sizes.max())])
        cell = cell.copy()
        cell[~keep, 3] = 0
        ys, xs = np.nonzero(cell[..., 3] > 20)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        crop = Image.fromarray(cell[y0:y1, x0:x1])
        side = int(max(crop.size) * 1.06)
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(crop, ((side - crop.size[0]) // 2, (side - crop.size[1]) // 2))
        sq.resize((OUT, OUT), Image.LANCZOS).save(dest / f"{name}.png")
        for new, (src, turn, sat, mirror) in RECOLOURS.items():
            if src == name:
                recolour(sq, turn, sat, mirror).resize((OUT, OUT), Image.LANCZOS).save(dest / f"{new}.png")
    print(f"RC1: {len(NAMES)} icons and {len(RECOLOURS)} recolours -> assets/icons/consumables")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
