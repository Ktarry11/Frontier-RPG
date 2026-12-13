#!/usr/bin/env python3
"""Slice sheet WS-I1 (claude/windwool_silk_icon_prompt.md) into the six Windwool and Imperial Silk piece icons.

    PYTHONPATH=. python3 tools/slice_windwool_silk_icons.py tools/icon_sheets/windwool_silk_sheet1.png

The Imperial Silk row is royal purple, close enough to the #FF00FF key that the colour-distance key in
tools/slice_icon_sheet.py would turn it half see-through. So only the magenta CONNECTED TO THE SHEET'S EDGE is keyed
out: everything inside an icon's dark frame stays solid, and the frame's own edge gets the soft key so it isn't
jagged. Each icon is cropped to its frame, padded square and saved at 96x96 like every other gear icon, then
data/items/crafted_icons.json and the recipes are pointed at it.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
COLS, ROWS, OUT = 3, 2, 96
NAMES = [("Windwool Sash", "gear_epic_crafted_windwool_sash"),
         ("Windwool Slippers", "gear_epic_crafted_windwool_slippers"),
         ("Windwool Cloak", "gear_epic_crafted_windwool_cloak"),
         ("Imperial Silk Mantle", "gear_epic_crafted_imperial_silk_mantle"),
         ("Imperial Silk Cuffs", "gear_epic_crafted_imperial_silk_cuffs"),
         ("Imperial Silk Cloak", "gear_epic_crafted_imperial_silk_cloak")]


def main(sheet):
    from slice_icon_sheet import key_magenta
    rgb = np.asarray(Image.open(sheet).convert("RGB")).astype(np.float64)
    rgba = key_magenta(rgb)
    mag = np.sqrt(((rgb - [255, 0, 255]) ** 2).sum(axis=2)) < 120
    labels, _n = ndimage.label(mag)
    edge = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))) - {0}
    bg = np.isin(labels, list(edge))
    inside = ~ndimage.binary_dilation(bg, iterations=2)
    rgba[..., 3] = np.where(inside, 255.0, rgba[..., 3])
    rgba[..., :3] = np.where(inside[..., None], rgb, rgba[..., :3])
    H, W = mag.shape
    obj, n = ndimage.label(~bg)
    boxes = []
    for i, sl in enumerate(ndimage.find_objects(obj), 1):
        ys, xs = sl
        if (ys.stop - ys.start) > H / 6 and (xs.stop - xs.start) > W / 6:
            boxes.append(sl)
    if len(boxes) != COLS * ROWS:
        raise SystemExit(f"found {len(boxes)} icons, wanted {COLS * ROWS}")
    boxes.sort(key=lambda s: (int((s[0].start + s[0].stop) / 2 // (H / ROWS)), s[1].start))
    out_dir = ROOT / "assets/icons/gear"
    for (name, fid), (ys, xs) in zip(NAMES, boxes):
        crop = rgba[ys, xs]
        h, w = crop.shape[:2]
        side = max(h, w)
        sq = np.zeros((side, side, 4))
        sq[(side - h) // 2:(side - h) // 2 + h, (side - w) // 2:(side - w) // 2 + w] = crop
        Image.fromarray(sq.astype(np.uint8), "RGBA").resize((OUT, OUT), Image.LANCZOS).save(out_dir / f"{fid}.png")
    # point the pieces at their icons
    ci_path = ROOT / "data/items/crafted_icons.json"
    ci = json.loads(ci_path.read_text(encoding="utf-8"))
    ci["icons"].update({n: f for n, f in NAMES})
    ci_path.write_text(json.dumps(ci, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    rp = ROOT / "data/crafting/recipes.json"
    doc = json.loads(rp.read_text(encoding="utf-8"))
    by = dict(NAMES)
    for r in doc["professions"]["tailoring"]["recipes"].values():
        it = (r.get("output") or {}).get("item") if isinstance(r.get("output"), dict) else None
        if it and it.get("name") in by:
            it["icon_id"] = by[it["name"]]
    rp.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"  {len(NAMES)} icons written")


if __name__ == "__main__":
    main(sys.argv[1])
