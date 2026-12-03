#!/usr/bin/env python3
"""Slice the rotating title scenes (claude/ui_background_prompts.md, image 3) into ui/parallax.py's layers.

    python3 tools/slice_title_scenes.py <scene> <sheet.png>      # one scene: barrens, plaguelands, sky, deadwind, azshara
    python3 tools/slice_title_scenes.py                          # every tools/icon_sheets/title_<scene>.png there is

Each sheet is a 2 x 2 grid of 16:9 panels, left to right, top to bottom: the sky (opaque), then the far, middle and
near layers on magenta. The sky is saved as it is; the three layers have the magenta keyed to alpha with a feathered
edge and the pink fringe pulled out. All four go to assets/backgrounds/title/<scene>/ at 1440x810, which leaves the
sway its headroom at 1280x720.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "asset_pipeline"))
from slice_sheet import despill, key_magenta  # noqa: E402

SCENES = ("barrens", "plaguelands", "sky", "deadwind", "azshara")
NAMES = ("1_sky.png", "2_far.png", "3_mid.png", "4_near.png")
SIZE = (1440, 810)


def _panels(sheet):
    im = Image.open(sheet).convert("RGBA")
    w, h = im.size
    for r in range(2):
        for c in range(2):
            yield im.crop((c * w // 2, r * h // 2, (c + 1) * w // 2, (r + 1) * h // 2))


def _keyed(panel):
    arr = np.array(panel)
    bg = key_magenta(arr)
    fg = ndi.binary_opening(~bg, iterations=1)
    arr = despill(arr, fg)
    alpha = ndi.gaussian_filter(fg.astype(float), 0.8)
    arr[:, :, 3] = (np.clip(alpha, 0, 1) * 255).astype(np.uint8)
    return Image.fromarray(arr)


def slice_scene(scene, sheet):
    out = ROOT / "assets" / "backgrounds" / "title" / scene
    out.mkdir(parents=True, exist_ok=True)
    for i, (name, panel) in enumerate(zip(NAMES, _panels(sheet))):
        img = panel.convert("RGB") if i == 0 else _keyed(panel)
        img.resize(SIZE, Image.LANCZOS).save(out / name)
    print(f"{scene}: 4 layers -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        slice_scene(sys.argv[1], sys.argv[2])
    else:
        for s in SCENES:
            p = ROOT / "tools" / "icon_sheets" / f"title_{s}.png"
            if p.exists():
                slice_scene(s, p)
