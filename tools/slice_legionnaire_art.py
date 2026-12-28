#!/usr/bin/env python3
"""Kyle's seven Legionnaire sheets (28 Dec 2026), cut and put where they go.

    PYTHONPATH=. python3 tools/slice_legionnaire_art.py LG1.png LG2.png LG3.png LG4.png LG5.png LG6.png LG7.png

The ids come from docs/legionnaire_art_prompts.md, under each prompt. LG1 to LG4 are 36 icons each (skills, talents, the class icon, his class book and its trinkets, the statuses), LG5 is
the T0 and T1 armor, LG6 the stamp in the spellbook and LG7 the figure behind his stars, whose outline is what `LATE` in tools/stars/classes.py is drawn round.
"""
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "tools/asset_pipeline")]
import slice_ability_icons as A  # noqa: E402
import slice_t0_set_icons as S  # noqa: E402

ICONS = ROOT / "assets/icons"


def ids():
    text = (ROOT / "docs/legionnaire_art_prompts.md").read_text(encoding="utf-8")
    return [re.findall(r"[a-z_0-9]+", line) for line in re.findall(r"Cut with the ids: `([^`]+)`\n", text)][:4]


def grid(path, names):
    im = Image.open(path).convert("RGB")
    w, h = im.width / 6, im.height / 6
    for k, name in enumerate(names):
        c, r = k % 6, k // 6
        cell = im.crop((round(c * w), round(r * h), round((c + 1) * w), round((r + 1) * h)))
        box = A.art_box(cell)
        assert box, (path, name)
        art = cell.crop(box)
        side = min(art.size)
        x, y = (art.width - side) // 2, (art.height - side) // 2
        art = art.crop((x, y, x + side, y + side))
        out, size = ICONS / "abilities" / f"{name}.png", 64
        if name == "class_icon_a":
            out, size = ROOT / "assets/ui/class_icons/legionnaire.png", 56
        elif name == "class_icon_b":
            continue
        elif name.startswith("status_"):
            out = ICONS / "abilities" / f"legionnaire_{name}.png"
        elif name.startswith(("cb_", "gear_")):
            out, size = ICONS / "gear" / f"{name}.png", 96
        elif re.match(r"legionnaire_(requital|ravager|cataclysm)_", name):
            out, size = ICONS / "talents" / f"{name}.png", 56
        art.resize((size, size), Image.LANCZOS).save(out)
    print(f"{path}: {len(names)}")


def armor(path):
    rgb = np.asarray(Image.open(path).convert("RGB"))
    rows = S.find_icons(rgb.astype(np.float64))
    flat = sorted((f for r in rows for f in r), key=lambda f: (f[1][0].start > rgb.shape[0] * .4, f[1][1].start))
    where = [f"t0_legionnaire_{s}" for s in ("head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet")] + [f"t1_legionnaire_{s}" for s in ("head", "shoulder", "chest", "hands", "legs", "feet")]
    assert len(flat) == len(where), len(flat)
    for (mask, sl), name in zip(flat, where):
        S.cut(rgb, mask, sl).save(ICONS / "gear" / f"{name}.png")
    print(f"{path}: {len(where)}")


def stamp(path):
    """Ink on nothing: how dark each spot is becomes how solid it is, in the ink of the others."""
    lum = np.asarray(Image.open(path).convert("L")).astype(float)
    paper, ink = np.median(lum[:60]), np.percentile(lum, 2)
    a = np.clip((paper - lum - 14) / (paper - ink - 24), 0, 1)
    ys, xs = np.where(a > .4)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    im = Image.fromarray((a * 255).astype(np.uint8))
    k = 208 / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    out = Image.new("RGBA", im.size, (75, 44, 25, 0))
    out.putalpha(im)
    out.save(ROOT / "assets/ui/spellbook/class_legionnaire.png")


def figure(path):
    im = Image.open(path).convert("RGB").resize((320, 320), Image.LANCZOS)
    a = np.asarray(im).copy()
    a[a.max(2) < 7] = 0
    Image.fromarray(a).save(ROOT / "assets/ui/sky/fig_legionnaire.png", optimize=False, compress_level=9)


if __name__ == "__main__":
    for sheet, names in zip(sys.argv[1:5], ids()):
        grid(sheet, names)
    armor(sys.argv[5])
    stamp(sys.argv[6])
    figure(sys.argv[7])
