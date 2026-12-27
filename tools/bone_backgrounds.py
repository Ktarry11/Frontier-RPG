"""The Bone Country's battle backgrounds, made out of ones we've already got, with himself to stand on (26 Dec 2026). Run once: PYTHONPATH=. python3 tools/bone_backgrounds.py"""
import cv2
import numpy as np
from PIL import Image

from tools.bone_art import find
from tools.colorless_backgrounds import load, save, tint

GROUND = "assets/tiles/bone_country/ground/bn_"


def floor(px, ground, top, light=(1.0, 1.0, 1.0), scale=2.2, soft=.02):
    """The bottom of the picture turned into a floor that runs away from you."""
    h, w = px.shape[:2]
    t = np.asarray(Image.open(GROUND + ground + ".png").convert("RGB"), np.float32) / 255
    big = np.tile(t, (5, 10, 1))
    bh, bw = big.shape[:2]
    y0 = int(h * top)
    dst = np.float32([[w / 2 - w * .62, y0], [w / 2 + w * .62, y0], [w / 2 + w * scale, h * 1.25], [w / 2 - w * scale, h * 1.25]])
    flat = cv2.warpPerspective(big, cv2.getPerspectiveTransform(np.float32([[0, 0], [bw, 0], [bw, bh], [0, bh]]), dst), (w, h), flags=cv2.INTER_AREA)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    flat = flat * np.array(light, np.float32) * (.66 + .5 * np.clip((yy - top) / (1 - top), 0, 1))
    m = np.clip((yy - top) / soft, 0, 1)
    return np.clip(px * (1 - m) + flat * m, 0, 1)


def stand(px, name, x, foot, tall, fade=0.0, haze=(.93, .84, .68), flip=False):
    """One of our own pictures, standing in it: x and foot are where, and tall's how much of the height. fade: how far off it is."""
    h, w = px.shape[:2]
    im = Image.open(find(name)).convert("RGBA")
    k = tall * h / im.height
    a = np.asarray(im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS), np.float32) / 255
    a = a[:, ::-1] if flip else a
    x0, y0 = int(x * w - a.shape[1] / 2), int(foot * h - a.shape[0])
    xs, ys = max(0, x0), max(0, y0)
    xe, ye = min(w, x0 + a.shape[1]), min(h, y0 + a.shape[0])
    a = a[ys - y0:ye - y0, xs - x0:xe - x0]
    m = a[..., 3:]
    px = px.copy()
    px[ys:ye, xs:xe] = px[ys:ye, xs:xe] * (1 - m) + (a[..., :3] * (1 - fade) + np.array(haze, np.float32) * fade) * m
    return px


if __name__ == "__main__":
    sky = load("savanna")
    sky = np.clip(cv2.resize(sky[:, 4:-4], None, fx=2.4, fy=2.4, interpolation=cv2.INTER_CUBIC), 0, 1)
    h, w = sky.shape[:2]
    dry = sky * .55 + tint(sky, (.72, .58, .40), 1.05) * .45
    flats = dry
    for x, foot, tall, fade, flip in ((.20, .55, .40, .55, False), (.80, .56, .44, .5, True), (.5, .54, .30, .66, False)):
        flats = stand(flats, "bn_arch", x, foot, tall, fade, flip=flip)
    save("bn_flats", stand(floor(flats, "drift", .53, (1.0, .92, .74)), "bn_skull", .9, .66, .2, .06))
    wood = load("az_autumn_forest")
    ribs = wood * .7 + tint(wood, (.70, .34, .20), 1.0) * .3
    for x, tall, fade, flip in ((.5, .30, .5, False), (.16, .46, .16, False), (.86, .48, .14, True)):
        ribs = stand(ribs, "bn_arch", x, .62, tall, fade, (.72, .40, .28), flip)
    save("bn_ribwood", floor(ribs, "rust", .57, (.86, .82, .8), soft=.04))
    canal = load("cb_glimmerpools")
    save("bn_canal", canal * .6 + tint(canal, (.56, .66, .56), 1.06) * .4)
    hole = load("crystal")
    save("bn_marrow", floor(tint(hole, (.62, .16, .16), 1.12) * .75 + hole * .15, "sponge_red", .6, (.92, .8, .8), soft=.08))
    save("bn_hollow", floor(tint(hole, (.70, .60, .46), 1.2) * .9 + hole * .1, "bone", .6, (.95, .92, .86), soft=.08))
