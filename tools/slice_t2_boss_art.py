#!/usr/bin/env python3
"""Kyle's three sheets of T2 bosses (28 Dec 2026), cut off their magenta and put where they go.

    PYTHONPATH=. python3 tools/slice_t2_boss_art.py KB1.png KB2.png KB3.png
    PYTHONPATH=. python3 tools/slice_t2_boss_art.py --two KC1.png KC2.png KC3.png        the second round, 29 Dec 2026

KB1 is the twelve kings and KB2 the four enormous ones: they're waiting for their raid. KB3's first two rows are Kongsfall's (tools/kongsfall_art.py had other pictures standing in under
the same names) and its last row is for Himmelhval's raid. A crown or a gauntlet that floats by itself goes with whoever's cell its middle is in.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

OUT = Path(__file__).resolve().parent.parent / "assets/creatures"
KINGS = ["harvest", "drowned", "winter", "forest", "lantern", "chain", "storm", "forge", "marble", "fen", "rain", "nobody"]
SHEETS = [((4, 3), 340, [f"th_boss_king_{k}" for k in KINGS]),
          ((2, 2), 560, ["th_boss_eighteen", "th_boss_eighteen_breaking", "th_boss_heart_bound", "th_boss_heart_awake"]),
          ((6, 3), 300, ["th_boss_usher", "th_boss_nextinline", "th_boss_regent", "th_boss_stardragon", "th_boss_coats", "th_boss_petitions",
                         "th_hollow_sentry", "th_court_herald", "th_boss_hollowshell", "th_boss_noctiluca", "th_moon_hound", "th_rare_glassqueen",
                         "th_boss_lamprey_queen", "th_boss_link_colossus", "th_boss_red_flood", "th_boss_pearl_warden", "th_boss_iron_clamp", "th_boss_hook_flock"])]
#: the second round: everybody else in tier 2
SECOND = [((4, 3), 340, ["th_boss_hrafnir", "th_boss_ulfgrim", "t2_boss_young_king", "t2_boss_champion_harpoon", "t2_boss_champion_flail", "t2_boss_champion_storm", "t2_boss_high_king", "t2_boss_last_giant",
                         "t2_boss_dark_lantern", "t2_boss_night_lord", "t2_boss_siren", "t2_boss_warlord"]),
          ((4, 3), 360, ["t2_boss_masked_auctioneer", "t2_boss_moonlit_blade", "t2_boss_moonlit_blade_final", "t2_boss_hive_queen", "t2_boss_thunderbird", "t2_boss_comet_drake", "t2_boss_lava_brother", "t2_boss_ash_brother",
                         "t2_boss_war_elephant", "t2_boss_shellbreaker", "t2_boss_lurker", "t2_boss_deep_king"]),
          ((2, 2), 560, ["t2_boss_walking_mountain", "t2_boss_kraken", "t2_boss_house_eater", "t2_boss_himmelhval_raging"])]
#: what the sheet's magenta has bled into a pale or a fiery edge, and the color that it ought to be
BLED = {"t2_boss_thunderbird": (1.0, .97, .88), "t2_boss_masked_auctioneer": (1.12, .98, .74), "t2_boss_young_king": (1.35, .92, .45), "t2_boss_ash_brother": (1.35, .80, .50), "t2_boss_hive_queen": (1.08, 1.0, .84), "t2_boss_champion_flail": (1, 1, 1),
        "th_boss_hrafnir": (1, 1, 1), "th_boss_ulfgrim": (1.1, .95, .85), "t2_boss_lava_brother": (1.35, .72, .40), "t2_boss_kraken": (1.25, .82, .80)}
SMALL = {"th_hollow_sentry": 230, "th_court_herald": 230, "th_moon_hound": 200}


def cut(path, grid, side, names):
    p = np.asarray(Image.open(path).convert("RGB")).astype(float)
    m = np.minimum(p[..., 0], p[..., 2]) - p[..., 1]                    # 255 on the magenta. The purples in the art don't go over about 150
    even = np.abs(p[..., 0] - p[..., 2]) < 55
    sure = (m > 205) & (p[..., 1] < 45) & even
    back = sure | ((m > 105) & (p[..., 1] < .42 * np.maximum(p[..., 0], p[..., 2])) & even)      # and the dirty magenta in the small gaps
    near = ndi.binary_dilation(back, iterations=3)
    a = np.where(back, 0, np.where(near, 1 - np.clip(m - 12, 0, 243) / 243, 1.0))
    bg = np.array([255.0, 0, 255.0])
    c = np.clip((p - (1 - a)[..., None] * bg) / np.maximum(a, .25)[..., None], 0, 255)
    pink = near & (c[..., 0] > c[..., 2] - 40)                          # what's left of it round the edge; a real purple's bluer than that
    spill = np.maximum(np.minimum(c[..., 0], c[..., 2]) - c[..., 1] - 6, 0) * pink
    c[..., 0] -= spill
    c[..., 2] -= spill
    a[a < .12] = 0
    H, W = a.shape
    nx, ny = grid
    lab, n = ndi.label(ndi.binary_dilation(a > .3, iterations=2))
    mid = ndi.center_of_mass(a > .3, lab, range(1, n + 1))
    size = ndi.sum(a > .3, lab, range(1, n + 1))
    own = np.zeros(n + 1, int) - 1
    for i, ((y, x), s) in enumerate(zip(mid, size)):
        if s > 12:
            own[i + 1] = min(int(y * ny / H), ny - 1) * nx + min(int(x * nx / W), nx - 1)
    cell = own[lab]
    for i in range(1, n + 1):                                           # two that touch: each keeps what's in its own cell
        xs = np.where((lab == i).any(0))[0]
        if xs[-1] - xs[0] > 1.35 * W / nx:
            ys, xx = np.where(lab == i)
            cell[ys, xx] = np.minimum((ys * ny / H).astype(int), ny - 1) * nx + np.minimum((xx * nx / W).astype(int), nx - 1)
    for i, name in enumerate(names):
        mine = np.where(cell == i, a, 0)
        bits, many = ndi.label(mine > .1)
        if many > 1:                                                    # a scrap of whoever's next door, cut off at the line
            sizes = ndi.sum(mine > .1, bits, range(1, many + 1))
            edge = {b for col in (i % nx * W // nx, (i % nx + 1) * W // nx - 1) for b in np.unique(bits[:, max(0, col - 1):col + 2])} - {0}
            for b in edge:
                if sizes[b - 1] < .02 * sizes.max():
                    mine[bits == b] = 0
        ys, xs = np.where(mine > .1)
        box = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
        rgba = np.dstack([c[box], mine[box] * 255]).round().astype(np.uint8)
        rgba[rgba[..., 3] == 0] = 0
        if name in BLED:
            v = rgba[..., :3].astype(float)
            r, g, b = v[..., 0], v[..., 1], v[..., 2]
            pink = np.clip((np.minimum(r, b) - g - 14) / 40, 0, 1) * (r > b * .92)
            pink = pink[..., None]
            v = v * (1 - pink) + (v.mean(axis=2, keepdims=True) * np.array(BLED[name])) * pink
            rgba[..., :3] = v.clip(0, 255)
        im = Image.fromarray(rgba, "RGBA")
        k = SMALL.get(name, side) / max(im.size)
        if k < 1:
            im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        im.save(OUT / f"{name}.png", optimize=True)
        print(name, im.size)


if __name__ == "__main__":
    two = "--two" in sys.argv
    for path, sheet in zip([a for a in sys.argv[1:] if a != "--two"], SECOND if two else SHEETS):
        cut(path, *sheet)
