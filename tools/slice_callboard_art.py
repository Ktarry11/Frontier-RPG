#!/usr/bin/env python3
"""Slice Kyle's two callboard sheets (claude/callboard_art_prompts.md, 3 Dec 2026) into the game.

    python3 tools/slice_callboard_art.py [props.png] [icons.png]

Defaults: tools/icon_sheets/callboard_props.png and tools/icon_sheets/callboard_icons.png.

SHEET A (4 x 4 props) -> assets/buildings/cb_*.png, scaled to stand beside the Talrendis notice board (the field
board smaller, being waist high; the counter and the crates at prop scale). tools/build_callboard.py picks a town's
board up by name (BOARD_ART).

SHEET B (8 x 6 icons) -> row 1 to assets/icons/ui/ (64 px; the Callboard Mark also as its 32 px material), rows 2-6 to
assets/icons/quest_items/cb_*.png (96 px, transparent), with the recoloured copies the prompt doc lists (a scale in four
colours, a hide in four, and so on). Each cell's object is keyed off the magenta, cropped to its own pixels and centred
on a square.
"""
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "asset_pipeline"))
from slice_sheet import despill, key_magenta  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402

PROPS = ["cb_board_orc", "cb_board_forsaken", "cb_board_aetherian", "cb_board_druid",
         "cb_board_furbolg", "cb_board_dwarf", "cb_board_goblin", "cb_board_liquidator",
         "cb_board_argent", "cb_board_frontier", "cb_board_lastlight", "cb_board_warden",
         "cb_board_wreck", "cb_board_field", "cb_quartermaster_counter", "cb_order_crates"]
#: how far each prop shrinks from the sheet (a board then stands about as wide as tl_notice_board)
PROP_SCALE = {"cb_board_field": 0.42, "cb_quartermaster_counter": 0.5, "cb_order_crates": 0.5}

UI = ["callboard_mark", "mini_callboard", "cb_bundle", "cb_tab_timewalk",
      "cb_tab_world", "cb_tab_craft", "cb_tab_gather", "cb_tab_heroic"]
ITEMS = ["vial_green", "lead_jar", "sealed_jar", "vial_dust", "wisp_jar", "storm_cell", "mote", "ember_tin",
         "songstone", "ward_crystal", "cut_crystal", "time_shard", "vent_glass", "forge_slag", "arcane_core",
         "drone_core",
         "scale", "hide", "pearl", "brass_fitting", "gear", "highborne_silver", "resin_sac", "lantern_cap",
         "scarlet_letter", "cipher_letter", "brass_tube", "cinder_script", "ranger_badge", "bone_charm", "fel_brand",
         "finger_bone",
         "bone_shard", "jadefire_horn", "ash_pouch", "silk_spool", "phantom_lace", "plank", "living_seed",
         "order_slips"]
#: recoloured copies: name -> (base, colour it's tinted toward, how much)
TINTS = {
    "vial_green_dark": ("vial_green", (60, 120, 40), 0.45),
    "lead_jar_grey": ("lead_jar", (150, 150, 140), 0.65),
    "sealed_jar_pale": ("sealed_jar", (200, 190, 160), 0.55),
    "sealed_jar_plague": ("sealed_jar", (120, 150, 90), 0.55),
    "mote_gold": ("mote", (255, 200, 80), 0.55),
    "ember_tin_dim": ("ember_tin", (110, 80, 70), 0.45),
    "scale_red": ("scale", (220, 70, 40), 0.85),
    "scale_pale": ("scale", (215, 210, 195), 0.7),
    "scale_blue": ("scale", (70, 140, 230), 0.85),
    "hide_green": ("hide", (110, 150, 80), 0.7),
    "hide_grey": ("hide", (160, 160, 155), 0.75),
    "hide_dark": ("hide", (90, 75, 65), 0.6),
    "hide_russet": ("hide", (200, 100, 50), 0.6),
    "pearl_storm": ("pearl", (190, 210, 240), 0.6),
}


def _keyed(path):
    arr = np.array(Image.open(path).convert("RGBA"))
    bg = key_magenta(arr)
    fg = ndi.binary_opening(~bg, iterations=1)
    arr = despill(arr, fg)
    arr[:, :, 3] = np.where(fg, 255, 0)
    return arr


def _cells(arr, cols, rows):
    H, W = arr.shape[:2]
    cw, ch = W / cols, H / rows
    for r in range(rows):
        for c in range(cols):
            cell = arr[int(r * ch):int((r + 1) * ch), int(c * cw):int((c + 1) * cw)].copy()
            a = cell[:, :, 3] > 0
            lab, n = ndi.label(a)
            if n:
                # the cell's own object: its biggest piece, and any other good-sized piece that doesn't run off the
                # cell's edge (a neighbour's tip poking in does)
                sizes = ndi.sum(a, lab, range(1, n + 1))
                big = int(np.argmax(sizes)) + 1
                keep = [big]
                for i, sl in enumerate(ndi.find_objects(lab), start=1):
                    if i == big or sizes[i - 1] < 0.04 * sizes.max():
                        continue
                    edge = sl[0].start == 0 or sl[1].start == 0 or sl[0].stop >= a.shape[0] or sl[1].stop >= a.shape[1]
                    if not edge:
                        keep.append(i)
                cell[:, :, 3] = np.where(np.isin(lab, keep), cell[:, :, 3], 0)
            ys, xs = np.nonzero(cell[:, :, 3])
            yield Image.fromarray(cell[ys.min():ys.max() + 1, xs.min():xs.max() + 1])


def _square(im, size, pad=0.06):
    side = int(max(im.size) * (1 + 2 * pad))
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.alpha_composite(im, ((side - im.width) // 2, (side - im.height) // 2))
    return sq.resize((size, size), Image.LANCZOS)


def _tint(im, colour, amount):
    """Re-colour toward `colour`, keeping the light and shade: the icon's own brightness times the colour."""
    rgb = np.asarray(im.convert("RGB")).astype(float)
    lum = rgb.mean(axis=2, keepdims=True)
    lum = lum / max(1.0, float(np.percentile(lum[np.asarray(im.getchannel("A")) > 0], 90))) * 255
    toned = np.clip(lum / 255.0 * np.array(colour, dtype=float) * 1.25, 0, 255)
    out = Image.fromarray((rgb * (1 - amount) + toned * amount).astype(np.uint8)).convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


def props(sheet):
    for name, im in zip(PROPS, _cells(_keyed(sheet), 4, 4)):
        k = PROP_SCALE.get(name, 0.6)
        im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS).save(
            ROOT / "assets" / "buildings" / f"{name}.png")
    print(f"{len(PROPS)} callboard props -> assets/buildings/")


def icons(sheet):
    out = dict(zip(UI + ITEMS, _cells(_keyed(sheet), 8, 6)))
    ui = ROOT / "assets" / "icons" / "ui"
    for name in UI:
        _square(out[name], 64).save(ui / f"{name}.png")
    _square(out["callboard_mark"], 32).save(ROOT / "assets" / "gathering_nodes" / "reagents" / "callboard_mark.png")
    qi = ROOT / "assets" / "icons" / "quest_items"
    made = {}
    for name in ITEMS:
        made[name] = _square(out[name], 96)
        made[name].save(qi / f"cb_{name}.png")
    for name, (base, colour, amount) in TINTS.items():
        _tint(made[base], colour, amount).save(qi / f"cb_{name}.png")
    print(f"{len(UI)} UI icons, {len(ITEMS)} item icons and {len(TINTS)} recoloured copies")


if __name__ == "__main__":
    args = sys.argv[1:]
    props(args[0] if args else ROOT / "tools" / "icon_sheets" / "callboard_props.png")
    icons(args[1] if len(args) > 1 else ROOT / "tools" / "icon_sheets" / "callboard_icons.png")
    os.sys.exit(0)
