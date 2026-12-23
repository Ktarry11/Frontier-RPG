"""Stratholme's city wall, seen from the road: a length of it that joins to the next, with battlements, a buttress and the fires behind
it showing over the top. Made from the city's own stone (22 Dec 2026, for tools/handbuilt_epl_west.py).

    PYTHONPATH=. python3 tools/draw_city_wall.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

D = "assets/tiles/plaguelands/"


def wall(broken=False, seed=3):
    W, H = 512, 512
    t = np.asarray(Image.open(D + "dungeon_ground/strat_wall.png").convert("RGB").resize((256, 256), Image.LANCZOS), np.float32)
    tex = np.tile(t, (2, 2, 1))
    a = np.zeros((H, W), np.float32)
    top = np.full(W, 150)
    if broken:
        n = ndi.gaussian_filter1d(np.random.default_rng(seed).random(W), 9, mode="wrap")
        n = (n - n.min()) / (n.max() - n.min())
        dip = np.exp(-((np.arange(W) - 262) / 105.0) ** 2)
        top = top + (dip * (120 + 70 * n)).astype(int)
    for x in range(W):
        a[top[x]:, x] = 1
        if not broken or abs(x - 262) > 150:
            if (x // 32) % 2 == 0:
                a[top[x] - 34:top[x], x] = 1                              # battlements
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    lum = 0.74 - 0.34 * np.clip((yy - 160) / 340, 0, 1)
    lum *= np.where((yy > top[None, :]) & (yy < top[None, :] + 14), 1.30, 1.0)      # the walk along the top
    lum *= np.where((yy >= top[None, :] + 14) & (yy < top[None, :] + 30), 0.62, 1.0)
    but = (np.abs(xx - 48) < 30) & (yy > 185)                                       # a buttress
    lum = np.where(but, lum * 1.22, lum)
    lum = np.where((xx - 78 >= 0) & (xx - 78 < 16) & (yy > 195), lum * 0.66, lum)
    for cx in (176, 336):                                                           # arrow slits
        lum = np.where((np.abs(xx - cx) < 6) & (np.abs(yy - 290) < 26) & (a > 0), 0.12, lum)
    rgb = tex * lum[..., None] * np.array([0.94, 0.90, 0.98], np.float32)
    streak = ndi.gaussian_filter(np.random.default_rng(seed + 1).random((H, W)), (60, 3), mode="wrap")
    streak = (streak - streak.min()) / (streak.max() - streak.min())
    rgb *= (0.80 + 0.35 * streak)[..., None]
    # the glow of the burning city over the top of it
    glow = np.clip(1 - np.abs(yy - 150) / 150, 0, 1) ** 1.6 * (yy < top[None, :] + 10) * (0.55 + 0.45 * np.sin(xx / W * 2 * np.pi * 2 + 1) * 0.5)
    fire = np.array([255, 120, 40], np.float32)
    al = np.maximum(a, 0.55 * glow)
    out = np.where(a[..., None] > 0, rgb + fire * 0.10 * np.clip(1 - (yy - 116) / 90, 0, 1)[..., None], fire)
    return Image.fromarray(np.dstack([np.clip(out, 0, 255), al * 255]).astype(np.uint8), "RGBA")


if __name__ == "__main__":
    wall().save(D + "props/pl_city_wall.png")
    wall(True).save(D + "props/pl_city_wall_broken.png")
    print("two lengths of wall")
