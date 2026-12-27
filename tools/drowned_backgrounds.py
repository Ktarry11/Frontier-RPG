"""The Drowned Cathedral's battle backgrounds, made out of ones we've already got, with a roof to stand on (26 Dec 2026). Run once: PYTHONPATH=. python3 tools/drowned_backgrounds.py"""
import cv2
import numpy as np
from PIL import Image

from tools.colorless_backgrounds import load, save, tint

GROUND = "assets/tiles/drowned/ground/"


def roof(px, ground, top, light=(1.0, 1.0, 1.0), scale=2.2):
    """The bottom of the picture turned into a roof that runs away from you: the tile laid down flat and tipped back, and shaded toward the far edge."""
    h, w = px.shape[:2]
    t = np.asarray(Image.open(GROUND + ground + ".png").convert("RGB"), np.float32) / 255
    n = 6
    big = np.tile(t, (n, n * 2, 1))
    bh, bw = big.shape[:2]
    y0 = int(h * top)
    src = np.float32([[0, 0], [bw, 0], [bw, bh], [0, bh]])
    cx, spread = w / 2, w * scale
    dst = np.float32([[cx - w * .62, y0], [cx + w * .62, y0], [cx + spread, h * 1.25], [cx - spread, h * 1.25]])
    flat = cv2.warpPerspective(big, cv2.getPerspectiveTransform(src, dst), (w, h), flags=cv2.INTER_AREA)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    near = np.clip((yy - top) / (1 - top), 0, 1)
    flat = flat * np.array(light, np.float32) * (.62 + .55 * near)
    ridge = np.exp(-((yy - top) * h / 5) ** 2)                      # a lit edge where the roof stops
    m = np.clip((yy - top) * h / 2, 0, 1)
    return np.clip(px * (1 - m) + (flat + ridge * .16) * m, 0, 1)


if __name__ == "__main__":
    city = load("cv_night_before")
    dusk = city * .55 + tint(city, (.30, .44, .62), 1.0) * .45
    save("dn_roofs", roof(dusk, "dn_slate", .52, (.95, .98, 1.08)))
    save("dn_copper", roof(dusk, "dn_copper", .52, (.85, .98, 1.0)))
    save("dn_water", roof(tint(city, (.26, .42, .60), 1.02), "dn_lead", .56, (.8, .88, 1.0)))
    hall = load("cb_athenaeum_academy")
    save("dn_nave", hall * .42 + tint(hall, (.20, .52, .66), 1.05) * .58)
    loft = load("rr_staff_hall")
    save("dn_attic", loft * .5 + tint(loft, (.52, .46, .40), .92) * .5)
    well = load("cb_cistern_grotto")
    save("dn_font", well * .6 + tint(well, (.36, .46, .62), .95) * .4)
