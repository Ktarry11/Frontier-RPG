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
from slice_sheet import key_magenta  # noqa: E402

SCENES = ("barrens", "plaguelands", "sky", "deadwind", "azshara", "crown_harbor", "crown_storm", "crown_kings", "crown_chain")
NAMES = ("1_sky.png", "2_far.png", "3_mid.png", "4_near.png")
SIZE = (1440, 810)


def _panels(sheet):
    im = Image.open(sheet).convert("RGBA")
    w, h = im.size
    for r in range(2):
        for c in range(2):
            # a few pixels in from each edge: the generator draws a faint seam where the panels meet
            yield im.crop((c * w // 2 + 4, r * h // 2 + 4, (c + 1) * w // 2 - 4, (r + 1) * h // 2 - 4))


def _keyed(panel):
    arr = np.array(panel)
    bg = key_magenta(arr)
    rgb = arr[:, :, :3].astype(int)
    tint = np.minimum(rgb[:, :, 0], rgb[:, :, 2]) - rgb[:, :, 1]
    # magenta the keyer leaves behind: pockets between branches and spokes. Only strong magenta goes, so a purple
    # mountain or a rusty wheel survives.
    pinkish = (tint > 100) & (rgb[:, :, 0] > 160) & (rgb[:, :, 2] > 140)
    fg = ~(bg | pinkish)
    # drop specks rather than opening the mask, which ate thin things like a wheel rim or a fence rail
    lab, n = ndi.label(fg)
    if n:
        sizes = ndi.sum(fg, lab, range(1, n + 1))
        fg &= np.isin(lab, np.nonzero(sizes >= 40)[0] + 1)
    # the generator blends a few pixels of pink into every edge. Rather than despill them (which turns them green
    # and leaves a rim round each ridge), paint them over with the nearest clean colour from inside the shape.
    near_edge = fg & ~ndi.binary_erosion(fg, iterations=5)
    dirty = near_edge & (tint > 55)
    clean = fg & ~dirty
    if dirty.any() and clean.any():
        _, (iy, ix) = ndi.distance_transform_edt(~clean, return_indices=True)
        arr[dirty, :3] = arr[iy[dirty], ix[dirty], :3]
    # what's left is a soft pink cast on thin things (twigs, spokes) that have no clean middle to borrow from
    rgb = arr[:, :, :3].astype(int)
    over = np.clip(np.minimum(rgb[:, :, 0], rgb[:, :, 2]) - rgb[:, :, 1] - 12, 0, None)
    thin = fg & ~ndi.binary_dilation(ndi.binary_erosion(fg, iterations=3), iterations=3)
    for c in (0, 2):
        ch = rgb[:, :, c]
        ch[thin] -= (over[thin] * 0.85).astype(int)
        arr[:, :, c] = np.clip(ch, 0, 255).astype(np.uint8)
    alpha = ndi.gaussian_filter(fg.astype(float), 0.7)
    arr[:, :, 3] = (np.clip(alpha, 0, 1) * 255).astype(np.uint8)
    arr[~fg & (alpha < 0.05), :3] = 0
    return Image.fromarray(arr)


#: 31 Dec 2026, Crown of Storms. The four paintings came back with their middle layers standing taller than the far ones, so the whale, the crown
#: and the sky castle were hidden, and the crest and the buttons cover the middle of the screen. Nothing sways (ui/parallax.py SWAY_PX), so each layer can sit where it looks best:
#: layer -> (left, top, stretch across, stretch down), in parts of the picture
PLACED = {
    "crown_harbor": {"2_far.png": (-.12, -.17, 1.12, 1.12), "3_mid.png": (-.15, 0, 1.15, 1.06), "4_near.png": (0, 0, 1.07, 1.03)},
    "crown_storm": {"2_far.png": (0, -.16, 1.0, 1.1), "3_mid.png": (0, -.05, 1.27, 1.14), "4_near.png": (0, .04, 1.0, 1.0)},
    "crown_kings": {"2_far.png": (-.22, -.37, 1.22, 1.26), "3_mid.png": (0, 0, 1.0, 1.08), "4_near.png": (0, 0, 1.0, 1.07)},
    "crown_chain": {"2_far.png": (-.04, -.36, 1.04, .95), "3_mid.png": (0, 0, 1.0, 1.06), "4_near.png": (0, .05, 1.0, 1.0)},
}


def _no_pink(img):
    """Nothing in these four is meant to be pink: thin it out where it's strong, and take the cast off where it's faint."""
    a = np.array(img).astype(float)
    tint = np.minimum(a[:, :, 0], a[:, :, 2]) - a[:, :, 1]
    a[:, :, 3] *= 1 - np.clip((tint - 45) / 60, 0, 1)
    over = np.clip(tint - 6, 0, None)
    a[:, :, 0] -= over
    a[:, :, 2] -= over * .7
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def _crown(scene, name, img):
    img = _no_pink(img)
    a = np.array(img)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    if scene == "crown_harbor" and name == "4_near.png":        # the hillside behind the posts: the village is back there
        cool = (a[:, :, 2].astype(int) > a[:, :, 0].astype(int) - 6) & (yy < h * .815) & (((xx > w * .119) & (xx < w * .240)) | ((xx > w * .294) & (xx < w * .648)) | ((xx > w * .237) & (xx < w * .314) & (yy < h * .59)) | ((xx < w * .128) & (yy < h * .345)) | ((xx > w * .098) & (xx < w * .128) & (yy < h * .42)))
        cool = ndi.binary_opening(cool, iterations=2)
        cool = ndi.binary_dilation(cool, iterations=2)
        a[:, :, 3] = np.where(cool, 0, a[:, :, 3])
        lab, n = ndi.label(a[:, :, 3] > 40)
        sizes = ndi.sum(np.ones_like(lab), lab, range(1, n + 1))
        a[:, :, 3] = np.where(np.isin(lab, np.nonzero(sizes >= 900)[0] + 1), a[:, :, 3], 0)
    if scene == "crown_chain" and name == "4_near.png":         # the far end of the chain, and its clouds: the middle layer has the whole of it
        gone = (yy < h * .86) & (xx < w * .52)
        a[:, :, 3] = np.where(gone, 0, a[:, :, 3])
        fade = np.clip((yy - h * .84) / (h * .05), 0, 1)
        a[:, :, 3] = np.where(xx < w * .56, a[:, :, 3] * np.maximum(fade, np.clip((xx - w * .50) / (w * .06), 0, 1)), a[:, :, 3])
    img = Image.fromarray(a.astype(np.uint8))
    if scene == "crown_chain" and name == "2_far.png":          # turned round, so that her tail shows to the right of the crest
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    x, y, sx, sy = PLACED[scene].get(name, (0, 0, 1, 1))
    img = img.resize((round(SIZE[0] * sx), round(SIZE[1] * sy)), Image.LANCZOS)
    out = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    out.paste(img, (round(x * SIZE[0]), round(y * SIZE[1])))
    return out


def slice_scene(scene, sheet):
    out = ROOT / "assets" / "backgrounds" / "title" / scene
    out.mkdir(parents=True, exist_ok=True)
    for i, (name, panel) in enumerate(zip(NAMES, _panels(sheet))):
        img = panel.convert("RGB") if i == 0 else _keyed(panel)
        if scene in PLACED and i:
            _crown(scene, name, img).save(out / name)
            continue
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
