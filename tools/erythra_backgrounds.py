"""Erythra's battle backgrounds: our own snow, and the snow's red (27 Dec 2026). Run once: PYTHONPATH=. python3 tools/erythra_backgrounds.py"""
import numpy as np

from tools.colorless_backgrounds import load, save, tint

ROSE = np.array((1.0, .42, .40), np.float32)


def red(px, top=.0, power=1.0, rose=ROSE, floor=.30):
    """Whatever's white in the picture, or only blue because it's in the shade, turns red. The trees and the sky keep their own colors."""
    h = px.shape[0]
    hi, lo = px.max(-1), px.min(-1)
    white = np.clip((hi - floor) * 5, 0, 1) * np.clip(1.5 - (hi - lo) * 1.9, 0, 1) * np.clip((px[..., 2] - px[..., 1] + .06) * 9, 0, 1)
    y = np.clip((np.linspace(0, 1, h, dtype=np.float32)[:, None] - top) * 9, 0, 1)
    m = (white * y * power)[..., None]
    g = (px @ np.array([.3, .59, .11], np.float32))[..., None]
    lit = np.clip(np.where(g < .6, g / .6 * rose * .92, rose * .92 + (g - .6) / .4 * (np.array((1.0, .86, .82), np.float32) - rose * .92)), 0, 1)
    return px * (1 - m) + lit * m


if __name__ == "__main__":
    save("ey_snow", red(load("ws_spruce_snowfield"), .28))
    save("ey_wood", np.clip(red(load("ws_owl_wing"), .1) * np.array((.92, .66, .62), np.float32), 0, 1))
    save("ey_white", load("ws_glacier_foot") * np.array((.94, .97, 1.0), np.float32))
    works = load("cb_old_workings")
    blue = np.clip((works[..., 2] - works[..., 0]) * 5, 0, 1)[..., None]
    save("ey_works", works * (1 - blue) + tint(works, (.92, .22, .20), 1.05) * blue)
    save("ey_flue", tint(load("cc_vats"), (.52, .30, .26), .9))
    save("ey_cellar", tint(load("ws_ice_cavern"), (.60, .72, .84), .96))
    save("ey_hold", red(load("frozen_ruins"), .3, floor=.2) * np.array((1.0, .9, .92), np.float32))
