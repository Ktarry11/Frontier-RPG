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
    main(*sys.argv[1:5])
