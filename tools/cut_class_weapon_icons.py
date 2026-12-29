"""Cuts Kyle's four sheets of class weapon icons (29 Dec 2026, docs/class_weapon_icon_prompts.md) into one picture for each form.

    PYTHONPATH=.:tools python3 tools/cut_class_weapon_icons.py set1.png set2.png set3.png set4.png [--out DIR]

Each piece goes to the cell that most of it's in, since a glow can cross the line into the next one. The magenta's taken back out of the glows, and what's solid keeps its own color."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

ROOT = Path(__file__).resolve().parent.parent
COLS, ROWS, SIZE = 7, 4, 96
COUNTS = (27, 26, 26, 28)


def clear(rgb):
    """The sheet with its magenta gone: solid paint as it was, and glows and smoke with what the magenta added to them taken away."""
    p = rgb.astype(float)
    pink = np.clip(np.minimum(p[..., 0], p[..., 2]) - p[..., 1], 0, 255) / 255
    a = 1 - pink
    out = p.copy()
    soft = a > .02
    for c, m in enumerate((255, 0, 255)):
        out[..., c] = np.where(soft, (p[..., c] - pink * m) / np.maximum(a, .02), 0)
    # violet paint inside a weapon isn't background: keep it as it is, wherever a strong dark or bright outline shuts it off from the magenta
    ground = nd.binary_propagation(pink > .93, mask=pink > .30)
    inside = ~nd.binary_dilation(ground, iterations=2) & (pink < .5)
    out[inside], a = p[inside], np.where(inside, 1.0, a)
    a[a < .06] = 0
    return np.dstack([np.clip(out, 0, 255), a * 255]).astype(np.uint8)


def cells(sheet, count):
    im = clear(np.asarray(Image.open(sheet).convert("RGB")))
    h, w = im.shape[:2]
    near = nd.binary_dilation(im[..., 3] > 60, iterations=3)
    lab, n = nd.label(near)
    mass = nd.sum(im[..., 3] > 60, lab, range(1, n + 1))
    owner = np.full(n + 1, -1)
    for i, (y, x) in enumerate(nd.center_of_mass(near, lab, range(1, n + 1)), 1):
        if mass[i - 1] >= 12:
            owner[i] = min(ROWS - 1, int(y * ROWS / h)) * COLS + min(COLS - 1, int(x * COLS / w))
    # what's fainter than that goes with whichever piece it's nearest to
    at = nd.distance_transform_edt(owner[lab] < 0, return_distances=False, return_indices=True)
    whose = owner[lab][tuple(at)]
    whose[nd.distance_transform_edt(owner[lab] < 0) > 9] = -1               # a stray speck a long way off is dust on the sheet
    for k in range(count):
        one = im.copy()
        one[whose != k] = 0
        ys, xs = np.nonzero(one[..., 3] > 24)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        piece = Image.fromarray(one[y0:y1, x0:x1], "RGBA")
        side = max(piece.size) + 6
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(piece, ((side - piece.width) // 2, (side - piece.height) // 2))
        r = np.asarray(sq).astype(float)                           # shrunk with its alpha multiplied in, so that no edge goes pink or black
        r[..., :3] *= r[..., 3:] / 255
        small = np.dstack([np.asarray(Image.fromarray(r[..., c].astype(np.float32), "F").resize((SIZE, SIZE), Image.LANCZOS)) for c in range(4)])
        al = np.clip(small[..., 3:], 0, 255)
        small = np.concatenate([np.clip(small[..., :3] / np.maximum(al / 255, .004), 0, 255) * (al > 1), al], axis=2)
        yield Image.fromarray(small.astype(np.uint8), "RGBA")


def main():
    from build_class_weapons import chains, icon_of
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / "assets/icons/gear"
    names = iter([icon_of(m.ID, f) for m in chains() for f in m.FORMS])
    for sheet, count in zip(sys.argv[1:5], COUNTS):
        for im in cells(sheet, count):
            im.save(out / f"{next(names)}.png", optimize=True)
    assert next(names, None) is None


if __name__ == "__main__":
    main()
