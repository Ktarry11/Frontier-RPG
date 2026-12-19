#!/usr/bin/env python3
"""Slice the Caelora route recruits' four art sheets (CR-A to CR-D, project doc claude/recruit_caelora_route.md).

    PYTHONPATH=. python3 tools/asset_pipeline/slice_caelora_recruits.py SPRITES.png PORTRAITS.png ICONS.png KEEPSAKES.png

All four sheets sit on flat magenta. Sprites and portraits are keyed with the recruit slicer's own key and extractor
(4 x 3 grids). The 48 ability icons sit in a magenta gutter, which the ability slicer would read as picture, so each
cell is trimmed to its non-magenta box here, inset past the bevel, squared and scaled to 64. Keepsakes are keyed out
and centred at 96 x 96, like every other keepsake.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "asset_pipeline"))
import slice_recruit_sheet as RS  # noqa: E402

IDS = ["sjoerd_hunter", "doina_starcaller", "urska_chronomancer", "tibor_reaper",
       "karmenu_runemaster", "stoyan_warlock", "reto_priest", "edgars_cultist",
       "arben_rogue", "markus_warlock", "mantas_witchhunter", "andreas_venomancer"]
FIRST = ["sjoerd", "doina", "urska", "tibor", "karmenu", "stoyan", "reto", "edgars", "arben", "markus", "mantas",
         "andreas"]

#: three traits a recruit, in roster order, then the twelve Sworn skills (CR-C's 48 cells)
TRAITS = [
    "sjoerd_dike_watch", "sjoerd_four_in_the_morning", "sjoerd_never_lost_a_calf",
    "doina_first_pressing", "doina_moon_over_the_rows", "doina_cellar_cool",
    "urska_ten_thousand_years_a_drop", "urska_torch_count", "urska_the_olm_can_wait",
    "tibor_shift_bell", "tibor_gluck_auf", "tibor_props_before_picks",
    "karmenu_eye_on_the_bow", "karmenu_dry_stone", "karmenu_salt_pans",
    "stoyan_live_wire", "stoyan_earth_the_line", "stoyan_martenitsa",
    "reto_winch_line", "reto_golden_hour", "reto_probe_line",
    "edgars_block_the_lane", "edgars_drop_the_gloves", "edgars_on_the_boards",
    "arben_concrete_mushroom", "arben_besa", "arben_koman_fog",
    "markus_fire_in_the_hole", "markus_shot_pattern", "markus_clear_the_bench",
    "mantas_root_pass", "mantas_under_the_hood", "mantas_stitch_the_hull",
    "andreas_dose_by_weight", "andreas_counter_prescription", "andreas_the_antidote_shelf",
]
SWORN = ["sjoerd_the_land_holds", "doina_pour_one", "urska_stalactite_time", "tibor_every_lamp_back_up",
         "karmenu_the_luzzu_comes_home", "stoyan_nobody_goes_up_alone", "reto_nobody_left_on_the_mountain",
         "edgars_last_man_back", "arben_besa_kept", "markus_last_blast_of_the_day", "mantas_weld_it_shut",
         "andreas_nobody_leaves_without"]
ICON_IDS = [f"personal_{t}" for t in TRAITS] + [f"personal_sworn_{s}" for s in SWORN]


def sprites(path, out=ROOT / "assets/npcs/recruits"):
    RS.COLS, RS.ROWS, RS.IDS = 4, 3, IDS
    RS.main(str(path), str(out))


def portraits(path, out=ROOT / "assets/ui/portraits"):
    RS.COLS, RS.ROWS, RS.IDS = 4, 3, IDS
    for cid, im in zip(IDS, RS.extract(str(path))):
        im.save(out / f"{cid}.png")


def _magenta(a):
    r, g, b = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
    return (np.minimum(r, b) - g) > 120


def icons(path, out=ROOT / "assets/icons/abilities", inset=7):
    """The cards aren't on an even grid, so each one is found as its own block of non-magenta and sorted into rows."""
    from scipy import ndimage
    sheet = Image.open(path).convert("RGB")
    art = ~_magenta(np.asarray(sheet))
    lab, n = ndimage.label(ndimage.binary_opening(art, iterations=3))
    boxes = []
    for sl in ndimage.find_objects(lab):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if h > 100 and w > 100:
            boxes.append((sl[1].start, sl[0].start, sl[1].stop, sl[0].stop))
    assert len(boxes) == len(ICON_IDS), len(boxes)
    boxes.sort(key=lambda b: b[1])
    rows = [boxes[i:i + 8] for i in range(0, len(boxes), 8)]
    ordered = [b for row in rows for b in sorted(row)]
    for icon_id, (x0, y0, x1, y1) in zip(ICON_IDS, ordered):
        x0, y0, x1, y1 = x0 + inset, y0 + inset, x1 - inset, y1 - inset
        side = min(x1 - x0, y1 - y0)
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        sq = sheet.crop((cx - side // 2, cy - side // 2, cx - side // 2 + side, cy - side // 2 + side))
        sq.resize((64, 64), Image.LANCZOS).save(out / f"{icon_id}.png")
    print(f"{len(ICON_IDS)} icons")


def keepsakes(path, out=ROOT / "assets/icons/collection", cols=6, rows=2, size=96):
    rgb = np.asarray(Image.open(path).convert("RGB"))
    alpha = RS.key(rgb)
    H, W = alpha.shape
    cw, ch = W // cols, H // rows
    for n, first in enumerate(FIRST):
        c, r = n % cols, n // cols
        sub = rgb[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw]
        a = alpha[r * ch:(r + 1) * ch, c * cw:(c + 1) * cw].copy()
        a[a < 40] = 0
        ys, xs = np.where(a > 128)
        crop = np.dstack([sub, a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()
        rr, gg, bb = (crop[..., k].astype(int) for k in range(3))
        edge = (crop[..., 3] < 255) & (np.minimum(rr, bb) > gg + 20)
        crop[..., 0] = np.where(edge, np.minimum(rr, gg + 20), rr)
        crop[..., 2] = np.where(edge, np.minimum(bb, gg + 20), bb)
        im = Image.fromarray(crop, "RGBA")
        im.thumbnail((size - 6, size - 6), Image.LANCZOS)
        canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        canvas.paste(im, ((size - im.width) // 2, (size - im.height) // 2), im)
        canvas.save(out / f"col_keepsake_{first}.png")
    print(f"{len(FIRST)} keepsakes")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] != "-":
        sprites(a[0])
    if a[1] != "-":
        portraits(a[1])
    icons(a[2])
    keepsakes(a[3])
