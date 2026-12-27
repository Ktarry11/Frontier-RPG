"""Arrebol's battle backgrounds: our own canyons and diggings, with the evenings laid across the rock (27 Dec 2026). Run once: PYTHONPATH=. python3 tools/arrebol_backgrounds.py"""
import cv2
import numpy as np

from tools.arrebol_art import EVENINGS
from tools.colorless_backgrounds import load, save, tint

ORDER = ("carmine", "tangerine", "gold", "cream", "rose", "violet", "teal", "cream", "gold", "carmine", "rose", "cream", "violet", "tangerine", "teal", "gold")


def striped(px, order=ORDER, wide=17.0, floor=.62, power=.80, seed=1, flat=.45):
    """The rock's red, so wherever the picture's red it gets the evenings, one thin band on the next. The bands get wider toward you, and the shading of the rock stays."""
    h, w = px.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    x, y = x / w, y / h
    g = px @ np.array([.3, .59, .11], np.float32)
    red = np.clip((px[..., 0] - px[..., 2] - .04) * 6, 0, 1)
    red = cv2.GaussianBlur(red, (0, 0), w / 640)
    # over the ground the lines lie down and spread; on the walls they follow a slow fold
    fold = y + .035 * np.sin(x * 7 + seed) + .016 * np.sin(x * 17 + seed * 2.1) + .10 * np.abs(x - .5)
    lay = np.where(y < floor, fold, floor + (fold - floor) * flat) * wide * 2.2
    rng = np.random.default_rng(seed)
    edges = np.cumsum(rng.uniform(.5, 1.5, 90)) - 4
    at = np.searchsorted(edges, lay)
    big = cv2.GaussianBlur(g, (0, 0), w / 24)
    lit = np.clip(.52 + (g - big) * 1.5 + (big - .45) * .5, 0, 1)[..., None]
    out = np.zeros_like(px)
    for i in range(at.max() + 1):
        a, b, c = (np.array(v, np.float32) / 255 for v in EVENINGS[order[i % len(order)]])
        col = np.where(lit < .5, a + (b - a) * lit * 2, b + (c - b) * (lit - .5) * 2)
        out = np.where((at == i)[..., None], col, out)
    m = (red * power * np.where(y < floor, 1.0, .74))[..., None]
    return px * (1 - m) + out * m


def evening(px, top=(.98, .66, .52), low=(1.0, .86, .62)):
    """The sky goes over from blue to a low sun."""
    h = px.shape[0]
    blue = np.clip((px[..., 2] - px[..., 0] + .10) * 5, 0, 1)[..., None]
    y = np.clip(np.linspace(0, 2.6, h, dtype=np.float32), 0, 1)[:, None, None]
    sky = (np.array(top, np.float32) * (1 - y) + np.array(low, np.float32) * y) * (.55 + .5 * (px @ np.array([.3, .59, .11], np.float32))[..., None])
    return px * (1 - blue * .85) + sky * blue * .85


def night(px, k=.34):
    return np.clip(tint(px, (.36, .40, .78), .9) * .55 + px * np.array((.5, .55, 1.0), np.float32) * .45, 0, 1) * k * 2


if __name__ == "__main__":
    hills = load("bd_slot_canyons")
    save("ar_hills", evening(striped(hills)))
    save("ar_week", evening(striped(hills, ("teal", "cream") * 8, 13.0, seed=3), (.72, .82, .84), (.95, .93, .82)))
    save("ar_dark", night(striped(hills), .30))
    dig = load("ul_excavation")
    save("ar_quarry", evening(striped(dig, seed=5, wide=15.0, power=.72)))
    save("ar_seam", night(striped(dig, seed=5, wide=15.0, power=.72), .24))
    save("ar_cut", np.clip(tint(load("cv_first_morning"), (.95, .66, .30), 1.06), 0, 1))
    save("ar_shift", tint(load("cb_old_workings"), (.34, .32, .52), .62))
