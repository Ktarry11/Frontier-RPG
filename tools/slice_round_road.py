#!/usr/bin/env python3
"""Cut the four sheets for the Round Road (docs/round_road_brief.md, Kyle's art 26 Dec 2026).

    python3 tools/slice_round_road.py RR1.png RR2.png RR3.png RR4.png

RR1 30 props -> assets/tiles/round_road/props, RR2 24 creatures -> assets/creatures, RR3 16 grounds -> assets/tiles/round_road/ground, RR4 3 backdrops -> assets/backgrounds.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from tools import slice_underdark_expansion as U  # noqa: E402

RR1 = ("farmhouse inn temple_hall pagoda gatehouse red_gate bell_shelter stone_lantern lantern_broken wayside_shrine jizo_row water_basin vine_bridge great_cedar cedar maple_red maple_gold persimmon tea_bush tea_row "
       "hot_spring persimmon_rack staff_rack hat_stand marker steps tea_stall waterwheel firewood staff_heap").split()
RR2 = ("raccoon_dog river_imp white_fox mountain_goblin serow moss_boar macaque salamander centipede hornet three_crow walking_lantern umbrella sandal_beast mist_pilgrim cedar_stump hag long_neck "
       "boss_open_mouth boss_shut_mouth boss_carp boss_bundles boss_bell boss_staffs").split()
RR3 = "moss needles red_leaves gold_leaves old_paving temple_paving raked_gravel path mountain_grass river_stones furrows floorboards matting river sea cliff".split()
RR4 = ("rr_cedar_road", "rr_red_gorge", "rr_staff_hall")
U.PURPLE = ("mist_pilgrim", "boss_shut_mouth", "white_fox", "long_neck", "boss_bell", "mountain_goblin")


TINTS = {"sold_you_that": ("raccoon_dog", 22, 1.35, 1.12), "rain_child": ("umbrella", 165, 1.2, 0.95), "nearly_there": ("mist_pilgrim", 175, 1.5, 0.95), "temple_lantern": ("walking_lantern", -28, 0.9, 0.75),
         "bundle": ("sandal_beast", -30, 1.1, 0.72), "whirl_imp": ("river_imp", 75, 1.1, 0.9), "deep_salamander": ("salamander", 170, 0.3, 1.55), "daughter": ("mist_pilgrim", 110, 1.4, 0.88),
         # the mythic wing's
         "turned_round": ("mist_pilgrim", 150, 1.9, 1.02), "heading_home": ("mist_pilgrim", 285, 1.5, 0.72), "night_lantern": ("walking_lantern", 165, 1.1, 0.78), "night_crow": ("three_crow", 0, 0.5, 2.3), "the_road": ("sandal_beast", 175, 0.55, 0.92)}


def tint(im, hue, sat, val):
    a = np.asarray(im.convert("RGBA"))
    h = np.asarray(Image.fromarray(a[..., :3]).convert("HSV")).astype(np.int32)
    h[..., 0] = (h[..., 0] + round(hue * 256 / 360)) % 256
    h[..., 1], h[..., 2] = np.clip(h[..., 1] * sat, 0, 255), np.clip(h[..., 2] * val, 0, 255)
    return Image.fromarray(np.dstack([np.asarray(Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")), a[..., 3]]), "RGBA")


def tints():
    for name, (of, hue, sat, val) in TINTS.items():
        tint(Image.open(ROOT / "assets/creatures" / f"rr_{of}.png"), hue, sat, val).save(ROOT / "assets/creatures" / f"rr_{name}.png")
    # the staff that only drops on heroic: an old one, in vermilion and lamp-gold
    tint(Image.open(ROOT / "assets/icons/gear/gear_epic_crafted_dreamwillow_greatstaff.png"), 88, 1.2, 1.05).save(ROOT / "assets/icons/gear/gear_epic_walked_here_twice.png")
    for name in ("red_gate", "gatehouse", "farmhouse"):               # the ways in
        Image.open(ROOT / "assets/tiles/round_road/props" / f"rr_{name}.png").save(ROOT / "assets/tiles/cave_entrances" / f"ent_rr_{name}.png")


def main(props, creatures, ground, backs):
    T = ROOT / "assets/tiles/round_road"
    for d in (T / "props", T / "ground"):
        d.mkdir(parents=True, exist_ok=True)
    for name, im in U.cells(props, RR1, 6, 5):
        im.save(T / "props" / f"rr_{name}.png")
    for name, im in U.cells(creatures, RR2, 6, 4):
        im.save(ROOT / "assets/creatures" / f"rr_{name}.png")
    sheet = Image.open(ground).convert("RGB")
    a = np.asarray(sheet).astype(int)
    line = (a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] > 190)
    W, H = sheet.size
    for i, name in enumerate(RR3):
        r, c = divmod(i, 4)
        x0, x1, y0, y1 = (int(c * W / 4), int((c + 1) * W / 4), int(r * H / 4), int((r + 1) * H / 4))
        sub = line[y0:y1, x0:x1]
        cx, cy = np.where(sub.mean(0) < 0.4)[0], np.where(sub.mean(1) < 0.4)[0]
        U.seamless(sheet.crop((x0 + cx[0] + 3, y0 + cy[0] + 3, x0 + cx[-1] - 2, y0 + cy[-1] - 2))).save(T / "ground" / f"rr_{name}.png")
    sheet = Image.open(backs).convert("RGB")
    a = np.asarray(sheet).astype(int)
    keep = ((a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] > 190)).mean(1) < 0.4
    edges = np.flatnonzero(np.diff(np.concatenate([[0], keep.astype(int), [0]])))
    for name, y0, y1 in zip(RR4, edges[::2], edges[1::2]):
        d = ROOT / "assets/backgrounds" / name
        d.mkdir(parents=True, exist_ok=True)
        sheet.crop((0, y0 + 2, sheet.width, y1 - 2)).save(d / f"{name}.jpg", quality=93)


if __name__ == "__main__":
    if len(sys.argv) >= 5:
        main(*sys.argv[1:5])
    tints()
