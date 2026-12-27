"""Thunvald's battle backgrounds: our own paintings with the giants' things standing in them, and a floor laid down in perspective out of their own ground (27 Dec 2026).

    PYTHONPATH=. python3 tools/thunvald_backgrounds.py [name ...]
"""
import sys

import cv2
import numpy as np
from PIL import Image

from tools import caverns_kit as K
from tools.colorless_backgrounds import load, save, tint

W, H = 1536, 864


def bg(name):
    return cv2.resize(load(name), (W, H), interpolation=cv2.INTER_AREA)


def tex(name):
    return np.asarray(Image.open(f"assets/tiles/thunvald/th_{name}.png").convert("RGB"), np.float32) / 255


def floor(px, name, top, repeat=5, light=1.0, far=.55, soft=26):
    """Lay one of the ground tiles flat from the line `top` (0 to 1) down to your feet."""
    t = tex(name)
    n = t.shape[0]
    big = np.tile(t, (repeat * 2, repeat * 2, 1))
    s = n * repeat * 2
    y0 = int(H * top)
    src = np.float32([[0, 0], [s, 0], [s, s], [0, s]])
    dst = np.float32([[W * .02, y0], [W * .98, y0], [W * 2.1, H * 1.25], [-W * 1.1, H * 1.25]])
    m = cv2.getPerspectiveTransform(src, dst)
    lay = cv2.warpPerspective(big, m, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    shade = far + (light - far) * np.clip((y - top) / (1 - top), 0, 1) ** .7
    a = np.clip((np.arange(H, dtype=np.float32)[:, None, None] - y0) / soft, 0, 1)
    return px * (1 - a) + np.clip(lay * shade, 0, 1) * a


def stand(px, rows):
    """[(picture, how far across, where its feet are, how tall, how much of the distance is in front of it)], back to front. All of it 0 to 1."""
    for (n, x, foot, h, haze, *flip) in rows:
        im = Image.open(K.where(n) + n + ".png").convert("RGBA")
        im = im.crop(im.getbbox())
        hh = int(H * h)
        im = im.resize((max(1, int(im.width * hh / im.height)), hh), Image.LANCZOS)
        if flip:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        a = np.asarray(im, np.float32) / 255
        x0, y0 = int(W * x - im.width / 2), int(H * foot - hh)
        cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(W, x0 + im.width), min(H, y0 + hh)
        if cx0 >= cx1 or cy0 >= cy1:
            continue
        a = a[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0]
        under = px[cy0:cy1, cx0:cx1]
        # a shadow at its feet, so that it's standing on the ground and not in front of it
        w = (cx1 - cx0) * .5
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        px = px * (1 - .42 * np.exp(-(((xx - W * x) / (w * .95)) ** 2 + ((yy - H * foot) / (hh * .07 + 4)) ** 2)))[..., None]
        far = px[max(0, cy0 - 30):cy0 + 40, cx0:cx1].mean((0, 1)) if cy0 > 5 else np.array((.7, .8, .9), np.float32)
        col = a[..., :3] * (1 - haze) + far * haze
        px[cy0:cy1, cx0:cx1] = px[cy0:cy1, cx0:cx1] * (1 - a[..., 3:]) + col * a[..., 3:]
        del under
    return px


def sky(px_top=(.30, .52, .82), low=(.78, .88, .96), clouds=.5):
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    px = np.array(px_top, np.float32) * (1 - y) + np.array(low, np.float32) * y
    c = np.asarray(Image.open("assets/tiles/thunvald/th_cloud_floor.png").convert("RGB").resize((W, W // 2), Image.LANCZOS), np.float32) / 255
    c = cv2.GaussianBlur(np.concatenate([c, c[::-1]], 0)[:H], (0, 0), 2)
    a = np.clip((np.repeat(y, W, 1) - .22) * 1.5, 0, 1) * clouds
    return px * (1 - a) + c * a


def fjord():
    return stand(floor(bg("hb_headwaters") * np.array((.94, 1.0, 1.06), np.float32), "studded_slabs", .60, 4, .9), [("th_ship_hall", .22, .66, .50, .16), ("th_longhouse", .52, .63, .26, .26), ("th_watchtower", .83, .66, .46, .16), ("th_crystal_torch", .40, .76, .24, .0), ("th_shield_rack", .95, .82, .24, .0)])


def shingle():
    return stand(bg("coast") * np.array((1.12, 1.14, 1.18), np.float32), [("th_longship", .78, .82, .42, .10), ("th_great_anchor", .09, .86, .34, .0)])


def edge():
    px = sky()
    y = np.arange(H, dtype=np.float32)[:, None]
    x = np.arange(W, dtype=np.float32)[None]
    lip = H * .53 + 5 * np.sin(x / 90) + 3 * np.sin(x / 37)
    sea = cv2.resize(tex("open_sky")[:, :, ::-1][:, :, ::-1], (W, H)) * 0 + np.array((.10, .36, .42), np.float32)
    streak = (np.sin(x * .11 + np.sin(x * .031) * 4) * .5 + .5) ** 3
    sea = sea * (.8 + .5 * np.clip((y - lip) / 90, 0, 1))[..., None] + (streak * np.clip(1 - (y - lip) / 80, 0, 1) * .7)[..., None]
    a = np.clip((y - lip) / 3, 0, 1)[..., None]
    px = px * (1 - a) + np.clip(sea, 0, 1) * a
    px = px + (np.exp(-((y - lip) / 7) ** 2) * .8)[..., None]                    # where it goes over
    px = floor(np.clip(px, 0, 1), "tarred_planks", .64, 4, 1.35, .8, 6)
    return stand(px, [("th_winch_house", .13, .74, .44, .02), ("th_chain_bollard", .88, .78, .22, .0), ("th_crystal_torch", .72, .72, .26, .0)])


def fell():
    return stand(bg("mountain") * np.array((.92, .95, 1.02), np.float32), [("th_stone_legs", .20, .60, .42, .30), ("th_stone_hand", .70, .62, .30, .22), ("th_runestone", .90, .80, .32, .0), ("th_wind_pine", .05, .78, .44, .0)])


def keel():
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    wall = cv2.resize(np.tile(tex("log_wall"), (3, 6, 1)), (W, H), interpolation=cv2.INTER_AREA)
    x = np.linspace(-1, 1, W, dtype=np.float32)[None, :, None]
    px = wall * (.20 + .42 * np.exp(-(x / .55) ** 2)) * np.array((.80, .92, 1.15), np.float32)
    for k in range(-4, 5):                                                          # her ribs
        c = k * .26
        r = np.exp(-(((x - c * (1 + .5 * (.6 - y))) / .018) ** 2))
        px = px * (1 - .8 * r) + np.array((.26, .19, .13), np.float32) * r * (1.2 - np.abs(x)) * .8
    px = floor(np.clip(px, 0, 1), "tarred_planks", .58, 5, 1.05, .4, 4)
    sk = sky()
    for cx in (.30, .70):                                                           # the hatches, and it's a long way down
        q = np.float32([[W * (cx - .085), H * .66], [W * (cx + .085), H * .66], [W * (cx + (.12 if cx > .5 else .10)), H * .75], [W * (cx - (.10 if cx > .5 else .12)), H * .75]])
        m = np.zeros((H, W), np.float32)
        cv2.fillConvexPoly(m, q.astype(np.int32), 1.0, cv2.LINE_AA)
        glow = cv2.GaussianBlur(m, (0, 0), 60)[..., None]
        px = px + glow * np.array((.30, .46, .62), np.float32) * .8
        px = px * (1 - m[..., None]) + sk[::-1] * m[..., None]
    return stand(np.clip(px, 0, 1), [("th_shield_rack", .08, .74, .28, .1), ("th_tarred_logs", .93, .76, .22, .1), ("th_crystal_torch", .50, .66, .26, .1)])


def salt():
    px = tint(bg("ws_ice_cavern"), (.93, .92, .90), 1.0)
    return stand(np.clip(px * .92 + .05, 0, 1), [("th_barrel_and_mug", .14, .80, .34, .08), ("si_salt_stack", .88, .80, .30, .06), ("dh_barrels", .74, .70, .16, .2)])


def pool():
    px = bg("hb_sunken_queen")
    return stand(tint(px, (.40, .62, .52), 1.05) * .5 + px * .5, [("sk_ancient_bell", .55, .72, .56, .16), ("th_runestone", .08, .84, .34, .04)])


def _plain(low=(.96, .93, .80), top=(.24, .48, .84)):
    """Grass as far as you can see, and weather going across it."""
    px = sky(top, low, .55)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    for (base, amp, wave, col) in ((.57, .012, 210, (.66, .68, .62)), (.595, .010, 130, (.74, .64, .38))):      # low rises, a long way off
        lip = H * (base + amp * np.sin(x / wave + base * 90) + amp * .5 * np.sin(x / wave * 2.7))
        a = np.clip((y - lip) / 3, 0, 1)[..., None]
        px = px * (1 - a) + np.array(col, np.float32) * a
    return np.clip(px, 0, 1)


def steppe():
    return stand(floor(_plain(), "gold_grass", .62, 4, 1.0), [("th_stone_legs", .74, .66, .60, .34), ("th_stone_hand", .22, .68, .18, .28), ("th_runestone", .06, .80, .30, .0)])


def _shaded(px, k=.62):
    """In the shade of somebody a mile high: it's cooler and dimmer, and there's a bright line of sun a long way off."""
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    a = np.clip((y - .60) / .05, 0, 1)
    return px * (1 - a) + px * np.array((k * .82, k * .95, k * 1.12), np.float32) * a


def shade():
    return stand(_shaded(floor(_plain(), "gold_grass", .60, 4, 1.05), .66), [("th_brewhouse", .20, .70, .46, .10), ("th_longhouse", .50, .66, .26, .22), ("th_giant_cart", .80, .74, .26, .04), ("th_crystal_torch", .93, .80, .30, .0)])


def boots():
    return stand(_shaded(floor(_plain(), "gold_grass", .60, 4, 1.05), .74), [("th_stone_legs", .50, .74, 1.02, .12), ("th_worn_statue", .08, .78, .34, .04), ("th_crystal_torch", .90, .78, .28, .0)])


def shins():
    return stand(floor(_plain((1.0, .95, .78), (.40, .62, .88)), "cracked_clay", .62, 4, 1.05), [("th_stone_legs", .52, .70, .52, .10), ("sn_scaffold", .70, .72, .44, .10), ("sn_scaffold", .33, .72, .40, .12), ("cs_salvaged_blocks", .10, .82, .16, .0)])


def _walled(wall, ground, warm=(1, 1, 1), top=.60, light=.5, rep=(4, 7)):
    x = np.linspace(-1, 1, W, dtype=np.float32)[None, :, None]
    px = cv2.resize(np.tile(tex(wall), (rep[0], rep[1], 1)), (W, H), interpolation=cv2.INTER_AREA) * (.22 + light * np.exp(-(x / .6) ** 2))
    return floor(np.clip(px * np.array(warm, np.float32), 0, 1), ground, top, 5, .95, .45, 4)


def hollow():
    px = _walled("block_wall", "studded_slabs", (.95, 1.0, 1.10), .62, .62)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    for c in (.30, .70):                                   # light, down the whole inside of him from the mouth
        t = x / W - c - (y / H - .1) * (.10 if c < .5 else -.10)
        px = px + (np.exp(-(t / .035) ** 2) * np.clip(1 - y / H * 1.1, 0, 1) * .34)[..., None] * np.array((.9, 1.0, 1.1), np.float32)
    return stand(np.clip(px, 0, 1), [("th_ancestor", .14, .76, .56, .16), ("th_ancestor", .86, .76, .56, .16, 1), ("th_worn_statue", .50, .66, .34, .30), ("sn_scaffold", .30, .72, .46, .14), ("th_crystal_torch", .68, .74, .28, .0)])


def apron():
    return stand(np.clip(_walled("log_wall", "tarred_planks", (1.35, 1.10, .82), .62, .72), 0, 1), [("th_fire_pit", .50, .74, .30, .0), ("th_feast_table", .20, .80, .28, .02), ("th_barrel_and_mug", .84, .80, .30, .02), ("th_beehive", .68, .68, .18, .1)])


def quarry():
    return stand(floor(_walled("scree", "marble_sand", (1.0, .97, .90), .60, .62), "marble_sand", .60, 5, 1.0, .6), [("sn_scaffold", .20, .74, .62, .06), ("sn_scaffold", .84, .74, .52, .08), ("cs_salvaged_blocks", .52, .72, .22, .10), ("th_stone_face", .66, .68, .26, .18)])


def _barley_wood(px, name="cs_sky_wheat", foot=.70, n=7):
    rows = [(name, (i + .5) / n + (.02 if i % 2 else -.02), foot - .06, .78 + .05 * (i % 3), .34) for i in range(n)] + [(name, x, foot + .10, 1.05, .04) for x in (.04, .96)]
    return stand(px, rows)


def farm():
    return stand(floor(_plain((.98, .92, .72)), "rutted_path", .60, 4, 1.1), [("cs_sky_wheat", .06, .62, .16, .3), ("cs_sky_wheat", .16, .62, .17, .3), ("cs_sky_wheat", .26, .62, .16, .3), ("th_barn", .76, .70, .56, .06), ("th_longhouse", .40, .67, .32, .14), ("th_barley_sheaf", .54, .76, .24, .0), ("th_giant_cart", .14, .80, .26, .0)])


def barley():
    px = floor(_plain((1.0, .90, .62), (.50, .62, .72)), "gold_grass", .62, 4, .95)
    px = _barley_wood(px)
    px[..., 2] = np.minimum(px[..., 2], px[..., 1] * .82)                  # the last of the pink off the edges of the cutouts
    return np.clip(px * np.array((.94, .90, .84), np.float32), 0, 1)


def red():
    px = floor(_plain((.92, .66, .52), (.34, .26, .36)), "red_clay", .62, 4, .95)
    px = _barley_wood(px, "th_red_barley", .70, 6)
    px[..., 2] = np.minimum(px[..., 2], px[..., 1] * .95)
    return np.clip(px * np.array((.96, .86, .84), np.float32), 0, 1)


def cabbage():
    return stand(floor(_plain(), "plowed", .60, 4, 1.15), [("cs_sky_cabbage", .16, .70, .44, .12), ("cs_sky_cabbage", .84, .72, .50, .06), ("cs_sky_cabbage", .52, .64, .22, .30), ("cs_sky_cabbage", .66, .63, .18, .34), ("cs_sky_cabbage", .36, .63, .18, .34)])


def furrows():
    return stand(floor(_plain((.92, .92, .90), (.30, .44, .70)), "plowed", .58, 3, 1.2), [("ek_scarecrow", .78, .62, .46, .24), ("th_great_anchor", .20, .74, .46, .02), ("th_barrel_and_mug", .92, .78, .18, .0)])


def barn():
    px = _walled("log_wall", "tarred_planks", (1.45, 1.12, .74), .60, .60, (3, 6))
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    for c in (.20, .42, .66, .88):                         # sun through the boards, and the dust going through it
        t = x / W - c - (y / H) * .16
        px = px + (np.exp(-(t / .016) ** 2) * np.clip(1 - y / H * .9, 0, 1) * .34)[..., None] * np.array((1.0, .86, .54), np.float32)
    return stand(np.clip(px, 0, 1), [("cs_haystack", .16, .74, .50, .08), ("th_barrel_and_mug", .86, .76, .44, .06), ("th_barley_sheaf", .66, .70, .42, .14), ("th_barley_sheaf", .36, .68, .34, .2)])


def mole():
    return stand(np.clip(_walled("plowed", "rutted_path", (1.0, .90, .86), .62, .46), 0, 1), [("cs_salvaged_blocks", .14, .76, .16, .1), ("th_crystal_torch", .84, .76, .30, .0)])


def cellar():
    px = _walled("block_wall", "studded_slabs", (1.05, .84, .80), .62, .50)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    px = px + (np.exp(-((y / H - .5) / .22) ** 2) * .16)[..., None] * np.array((1.0, .22, .14), np.float32)
    return stand(np.clip(px, 0, 1), [("th_red_jars", .16, .72, .44, .04), ("th_red_jars", .84, .72, .44, .04), ("th_red_jars", .50, .66, .30, .16), ("th_barrel_and_mug", .34, .74, .28, .04)])


def _night(px, k=.62):
    """Three in the afternoon: blue, and dimmer the farther up you look."""
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    return np.clip(px * np.array((.62, .78, 1.08), np.float32) * (k + .34 * y), 0, 1)


def _lamps(px, rows, col=(1.0, .62, .26)):
    """[(across, down, how wide, how bright)]"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for (x, y, r, b) in rows:
        d = np.sqrt((xx - W * x) ** 2 + (yy - H * y) ** 2) / (H * r)
        px = px + (np.exp(-d ** 1.3 * 2.2) * b)[..., None] * np.array(col, np.float32)
    return np.clip(px, 0, 1)


def _trunks(px, rows, light=.34):
    """The big ones: a wall with bark on it, and it goes up out of the picture. [(across, half its width, how far off)]"""
    im = np.asarray(Image.open("assets/tiles/worldtree/ground/wt_root_bark.png").convert("RGB"), np.float32) / 255
    big = cv2.resize(np.tile(im, (5, 4, 1)), (W, int(H * 1.3)))[:H]
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    for (cx, half, haze) in rows:
        foot = H * (.70 - .10 * haze)
        flare = np.clip((y - foot + H * .16) / (H * .16), 0, 1) ** 2 * half * .5
        t = (x / W - cx) / (half + flare)
        a = np.clip((1 - np.abs(t)) * 40, 0, 1) * np.clip((foot + 12 * np.sin(x / 26) - y) / 5, 0, 1)
        col = big * (np.sqrt(np.clip(1 - t * t, 0, 1)) * (1.2 - .35 * t))[..., None] * light * (1 - .5 * haze) + np.array((.10, .15, .26), np.float32) * haze
        px = px * (1 - a[..., None]) + col * a[..., None]
    return px


def _wood_base(floor_="packed_snow", bright=1.0):
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    px = np.repeat(np.array((.05, .08, .16), np.float32) * (1 - y) + np.array((.20, .30, .48), np.float32) * y, W, 1)
    return floor(px, floor_, .56, 4, .92 * bright, .42, 40)


def wood():
    px = _trunks(_wood_base(), [(.30, .035, .8), (.56, .045, .7), (.80, .04, .8), (.12, .10, .25), (.92, .12, .1)])
    px = stand(px, [("ps_snow_pines", .44, .64, .26, .5), ("ps_snow_pines", .68, .66, .32, .35)])
    return _lamps(_night(px, .80), [(.50, .54, .05, .8)])


def village():
    px = stand(_trunks(_wood_base("frost_soil", 1.2), [(.08, .06, .7), (.94, .07, .6)]), [("th_cottage", .18, .66, .34, .14), ("th_stump_house", .48, .68, .50, .04), ("th_longhouse", .80, .68, .42, .08), ("ip_lantern_post", .33, .78, .34, .0)])
    return _lamps(_night(px, .84), [(.56, .50, .16, .55), (.365, .52, .14, .7), (.80, .60, .16, .4), (.18, .58, .12, .4)])


def lane():
    px = stand(_trunks(_wood_base(), [(.10, .09, .3), (.93, .10, .2), (.40, .035, .8)]), [("ps_snow_pines", .28, .66, .30, .3), ("ip_lantern_post", .50, .61, .12, .3), ("ip_lantern_post", .62, .66, .20, .2), ("ip_lantern_post", .80, .78, .42, .0)])
    return _lamps(_night(px, .82), [(.515, .52, .06, .7), (.64, .52, .10, .7), (.845, .46, .18, .9)])


def birches():
    px = stand(_wood_base("birch_leaves", 1.2), [("mg_silver_birch", x, .60 + .03 * (i % 3), .44, .45) for i, x in enumerate((.10, .24, .38, .52, .66, .80, .93))] + [("mg_silver_birch", .14, .74, .82, .05), ("mg_silver_birch", .86, .76, .90, .0)])
    return _lamps(_night(px, .92), [(.5, .52, .22, .16)], (.6, .8, 1.0))


def ford():
    px = floor(_wood_base(), "glacier_ice", .62, 4, 1.05, .5, 20)
    px = stand(px, [("ps_snow_pines", .10, .64, .40, .3), ("ps_snow_pines", .90, .65, .44, .25), ("ps_snow_pines", .30, .60, .20, .6), ("ps_snow_pines", .72, .60, .22, .6), ("th_runestone", .20, .76, .28, .0)])
    return _lamps(_night(px, .90), [(.5, .92, .40, .22)], (.35, .75, 1.0))


def still():
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    px = np.repeat(np.array((.02, .03, .07), np.float32) * (1 - y) + np.array((.34, .46, .66), np.float32) * y, W, 1)
    px = floor(px, "packed_snow", .58, 3, .86, .60, 90)
    return _lamps(np.clip(px * np.array((.80, .92, 1.12), np.float32), 0, 1), [(.5, .74, .26, .22)])


def hall():
    px = _walled("log_wall", "tarred_planks", (1.30, 1.0, .78), .60, .52, (3, 7))
    px = stand(px, [("th_shield_rack", .14, .66, .28, .16), ("th_shield_rack", .86, .66, .28, .16), ("th_war_banner", .34, .62, .40, .20), ("th_war_banner", .66, .62, .40, .20), ("th_feast_table", .22, .78, .28, .0), ("th_feast_table", .78, .78, .28, .0, 1), ("th_fire_pit", .50, .74, .30, .0)])
    return _lamps(np.clip(px * np.array((.92, .94, 1.04), np.float32), 0, 1), [(.50, .62, .34, .42)])


def rings():
    im = np.asarray(Image.open("assets/tiles/worldtree/ground/wt_carved_bark.png").convert("RGB"), np.float32) / 255
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((x - W * .5) / W, (y - H * .46) / H * .62) * 30
    big = cv2.resize(np.tile(im, (3, 5, 1)), (W, H))
    k = .52 + .26 * np.cos(r * 3.1 + .5 * np.sin(np.arctan2(y - H * .46, x - W * .5) * 5))
    k = np.where(np.abs(r - 7.2) < .16, .08, k) * np.clip(1.25 - r / 17, .2, 1)
    px = floor(np.clip(big * k[..., None] * 1.3, 0, 1), "stubble", .66, 5, .62, .30, 60)
    return _lamps(px, [(.5, .46, .22, .24)])


def den():
    px = _walled("frost_soil", "pine_needles", (1.0, .92, .92), .62, .42)
    return _lamps(stand(np.clip(px, 0, 1), [("vot_fallen_log", .16, .78, .24, .06), ("vot_fallen_log", .84, .76, .22, .1, 1), ("cs_haystack", .50, .72, .24, .2)]), [(.5, .66, .30, .20)])


ALL = dict(wood=wood, village=village, lane=lane, birches=birches, ford=ford, still=still, hall=hall, rings=rings, den=den, farm=farm, barley=barley, red=red, cabbage=cabbage, furrows=furrows, barn=barn, mole=mole, cellar=cellar, steppe=steppe, shade=shade, boots=boots, shins=shins, hollow=hollow, apron=apron, quarry=quarry, fjord=fjord, shingle=shingle, edge=edge, fell=fell, keel=keel, salt=salt, pool=pool)
if __name__ == "__main__":
    for n in sys.argv[1:] or ALL:
        save("th_" + n, ALL[n]())
