"""The paintings that a raid boss's fight changes to (Kyle, 29 Dec 2026: "We should have backgrounds change in different phases").

    PYTHONPATH=.:tools python3 tools/raid_scenes.py [name ...] [--sheet OUT.png]

A boss names its own in SCENES (combat/encounters/raid.py), or calls scene(), and the battle screen fades from one to the next. Each is a painting we've got already, with what's happened done to it: the lamps put out, slag over
the floor, a storm come in. They're saved as assets/backgrounds/<name>/<name>.jpg like any other.
"""
import glob
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from tools.colorless_backgrounds import load, save


def _yx(px):
    H, W = px.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    return yy / H, xx / W


def _blur(a, r):
    lo, hi = float(a.min()), float(a.max()) + 1e-6
    im = Image.fromarray(((a - lo) / (hi - lo) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))
    return np.asarray(im, np.float32) / 255 * (hi - lo) + lo


def light(px, tint=(1, 1, 1), k=1.0, gray=0.0):
    g = px.mean(axis=2, keepdims=True)
    return np.clip((px * (1 - gray) + g * gray) * np.array(tint, np.float32) * k, 0, 1)


def flip(px):
    return px[:, ::-1]


def lamps_out(px, k=.55, tint=(.74, .80, 1.12)):
    """Every warm light in the painting goes out, and what it was shining on goes with it."""
    warm = np.clip((px[..., 0] - px[..., 2] * 1.12 - .06) * 5, 0, 1)
    near = np.clip(np.maximum(_blur(warm, 14) * 1.6, _blur(warm, 5) * 2.4), 0, 1)[..., None]
    g = px.mean(axis=2, keepdims=True)
    cold = g * np.array((.50, .56, .82), np.float32) * .34
    return np.clip((px * (1 - near) + cold * near) * np.array(tint, np.float32) * k, 0, 1)


def floor_glow(px, color, top=.62, k=1.0):
    """Light coming up off the ground, and running in the cracks of it."""
    y, _x = _yx(px)
    up = np.clip((y - top) / (1 - top), 0, 1)[..., None]
    lum = px.mean(axis=2)
    dark = np.clip((_blur(lum, 7) - lum) * 14, 0, 1)[..., None]                              # the cracks are darker than what's round them
    c = np.array(color, np.float32)
    wash = np.exp(-((y - top) / .16) ** 2)[..., None]
    return np.clip(px * (1 + up * .1) + c * (dark * up ** .5 * 1.05 + up * .16 + wash * .10) * k, 0, 1)


def bolts(px, seeds, color=(.80, .84, 1.0), top=0.0, foot=.58, wide=3):
    H, W = px.shape[:2]
    m = Image.new("L", (W, H))
    d = ImageDraw.Draw(m)
    for x0, seed in seeds:
        rng = np.random.default_rng(seed)

        def run(x, y, to, w, side):
            pts = [(x, y)]
            while y < to:
                x, y = x + rng.normal(side, 1.0) * W * .014, y + H * rng.uniform(.018, .045)
                pts.append((x, y))
                if w > 2 and rng.random() < .24:
                    run(x, y, min(to, y + H * rng.uniform(.08, .2)), w - 2, rng.choice((-1.2, 1.2)))
            d.line(pts, fill=255, width=w, joint="curve")
        run(x0 * W, top * H, foot * H, wide + 2, 0)
    core = np.asarray(m, np.float32)[..., None] / 255
    halo = np.asarray(m.filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255
    wide_ = np.asarray(m.filter(ImageFilter.GaussianBlur(50)), np.float32)[..., None] / 255
    return np.clip(px + core * .95 + (halo * 1.5 + wide_ * 2.4) * np.array(color, np.float32), 0, 1)


def edges(px, k=.6, r=.75):
    y, x = _yx(px)
    d = np.hypot((x - .5) / .62, (y - .5) / .62)
    return np.clip(px * (1 - k * np.clip((d - r) / (1.25 - r), 0, 1))[..., None], 0, 1)


def middle(px, color, at=(.5, .42), size=(.30, .30), k=.5):
    """A light in the middle of it that wasn't there."""
    y, x = _yx(px)
    g = np.exp(-(((x - at[0]) / size[0]) ** 2 + ((y - at[1]) / size[1]) ** 2))[..., None]
    return np.clip(px * (1 + g * k * .5) + g * np.array(color, np.float32) * k, 0, 1)


def moon(px, at=(.70, .16), r=.055, color=(.93, .92, 1.0), shut=0.0):
    """A moon, and `shut` is how far something's gone across it."""
    y, x = _yx(px)
    a = px.shape[1] / px.shape[0]
    d = np.hypot((x - at[0]) * a, y - at[1])
    disc = np.clip((r - d) * 260, 0, 1)
    if r > .1:                                                  # a big one has got its seas on
        for mx, my, mr in ((-.35, -.25, .34), (.28, -.40, .22), (.10, .22, .40), (-.42, .38, .18), (.52, .16, .16)):
            dd = np.hypot((x - at[0]) * a - mx * r, y - at[1] - my * r)
            disc = disc * (1 - .20 * np.clip((mr * r - dd) / (.30 * mr * r), 0, 1))
    c = np.array(color, np.float32)
    halo = np.exp(-np.maximum(d - r, 0) * (11 if shut < .9 else 17))[..., None]
    if shut:
        d2 = np.hypot((x - at[0] - r * a ** 0 * (1 - shut) * 1.1) * a, y - at[1])
        cover = np.clip((r * .985 - d2) * 260, 0, 1)
        ring = np.exp(-((d - r) / (r * .10)) ** 2)[..., None]
        px = px * (1 - disc[..., None]) + disc[..., None] * (c * .95 * (1 - cover[..., None]) + np.array((.02, .01, .05), np.float32) * cover[..., None])
        return np.clip(px + halo * c * .34 + ring * c * .8, 0, 1)
    return np.clip(px * (1 - disc[..., None]) + disc[..., None] * c * .97 + halo * (1 - disc[..., None]) * c * .30, 0, 1)


def deep(px, tint=(.46, .80, 1.10), k=.8, shafts=.0, seed=3, bubbles=60):
    """Under the sea: everything goes blue the farther off it is, with light coming down in bars, and bubbles."""
    y, x = _yx(px)
    g = px.mean(axis=2, keepdims=True)
    far = np.clip(1.15 - y * 1.1, 0, 1)[..., None]
    out = (px * (1 - .55 * far) + g * .55 * far) * np.array(tint, np.float32) * k
    out = out * (1 - .35 * far) + np.array(tint, np.float32) * .10 * far
    if shafts:
        a = x + (y - .2) * .35
        bars = np.clip(np.sin(a * 23) * .5 + np.sin(a * 41 + 1.3) * .35 + np.sin(a * 9) * .5 - .35, 0, 1) * np.clip(1 - y * 1.25, 0, 1)
        out += _blur(bars, 8)[..., None] * np.array((.45, .85, 1.0), np.float32) * shafts
    H, W = px.shape[:2]
    m = Image.new("L", (W, H))
    d = ImageDraw.Draw(m)
    rng = np.random.default_rng(seed)
    for _ in range(bubbles):
        r, bx, by = rng.uniform(1.5, 6), rng.uniform(0, W), rng.uniform(0, H)
        d.ellipse((bx - r, by - r, bx + r, by + r), outline=int(rng.uniform(60, 170)), width=1)
    return np.clip(out + np.asarray(m, np.float32)[..., None] / 255 * np.array((.5, .8, .95), np.float32) * .8, 0, 1)


SHIP = lambda: np.asarray(Image.open(glob.glob("assets/backgrounds/nautical/*/s3_08.png")[0]).convert("RGB"), np.float32) / 255
LAMP = (1.0, .78, .42)
FORGE = lambda: flip(load("th_chimney"))
EDGE = lambda: load("th_edge")
SCENES = {
    # ------------------------------------------------ the Three Nights
    "tn_forge": lambda: light(FORGE(), (1.02, .98, 1.0), 1.0), "tn_forge_air": lambda: middle(floor_glow(light(FORGE(), (1.22, .92, .74), 1.12), (1.0, .42, .10), .60, .7), (1.0, .46, .12), (.42, .52), (.34, .30), .55),
    "tn_forge_slag": lambda: floor_glow(light(FORGE(), (1.20, .74, .58), .84), (1.0, .36, .06), .62, 1.55),
    "tn_causeway": lambda: moon(light(EDGE(), (.72, .80, 1.12), .86), (.60, .15), .045), "tn_causeway_wind": lambda: light(EDGE(), (.62, .74, 1.06), .66, .25), "tn_causeway_storm": lambda: bolts(light(EDGE(), (.62, .66, 1.08), .60, .35), ((.42, 3), (.63, 8), (.86, 5))),
    "tn_feast": lambda: light(load("th_highseat"), (1.10, 1.0, .88), 1.16), "tn_feast_kneel": lambda: edges(middle(light(load("th_highseat"), (.88, .90, 1.10), .56, .3), (1.0, .86, .52), (.5, .40), (.13, .34), .42), .8, .45),
    "tn_feast_after": lambda: edges(floor_glow(light(load("th_highseat"), (1.10, .74, .70), .74), (.72, .08, .06), .74, .45), .6),
    "tn_street": lambda: lamps_out(load("th_village"), .66), "tn_street_above": lambda: edges(lamps_out(load("th_village"), .34, (.66, .70, 1.24)), .75, .35), "tn_street_down": lambda: light(lamps_out(load("th_village"), .74), (1.06, .84, 1.12), 1.0),
    "tn_court": lambda: light(load("th_lane"), (1.0, .98, .96), .90), "tn_court_out": lambda: edges(lamps_out(load("th_lane"), .30), .8, .35), "tn_court_burn": lambda: middle(light(load("th_lane"), (1.22, 1.10, .84), 1.16), (1.0, .90, .62), (.5, .44), (.36, .42), .42),
    "tn_moor": lambda: moon(light(load("th_tundra"), (.92, .86, 1.10), .82)), "tn_moor_four": lambda: edges(moon(light(load("th_tundra"), (.80, .62, 1.22), .60, .2), shut=.45), .6, .5), "tn_moor_black": lambda: edges(moon(light(load("th_tundra"), (.74, .50, 1.10), .38, .3), color=(.86, .62, 1.0), r=.07, shut=1.0), .7, .4),
    "tn_step": lambda: light(load("cb_shattered_reaches"), (.90, .94, 1.08), .84, .35), "tn_step_two": lambda: light(load("cb_shattered_reaches"), (1.10, .78, .74), .74, .35), "tn_step_three": lambda: edges(light(load("cb_shattered_reaches"), (.76, .84, 1.12), .52, .70), .55),
    "tn_her": lambda: light(load("hb_thunderhead"), (.86, .92, 1.06), .74), "tn_her_song": lambda: bolts(light(load("hb_thunderhead"), (.80, .84, 1.16), .82), ((.16, 11), (.80, 4), (.90, 7)), foot=.66),
    "tn_her_white": lambda: middle(bolts(light(load("hb_thunderhead"), (1.0, 1.02, 1.08), .84, .80), ((.10, 21), (.93, 13)), (.40, .42, .48), foot=.72, wide=4), (1, 1, 1), (.5, .34), (.50, .34), .24),
    # ------------------------------------------------ Longfall
    "lf_field": lambda: edges(deep(load("hb_underbed"), (.42, .66, 1.05), .60, .28), .5), "lf_field_silt": lambda: middle(deep(load("hb_underbed"), (.95, .82, .62), .56, .06, 5, 110), (.62, .50, .34), (.5, .66), (.60, .30), .42),
    "lf_field_red": lambda: edges(deep(load("hb_underbed"), (1.10, .48, .52), .52, .10, 6), .6),
    "lf_dark": lambda: edges(deep(load("th_behind"), (.30, .42, .85), .34, 0, 7, 40), .7, .4), "lf_dark_lamp": lambda: middle(edges(deep(load("th_behind"), (.36, .48, .90), .40, 0, 8, 40), .6, .5), LAMP, (.70, .30), (.13, .22), .85),
    "lf_dark_three": lambda: middle(middle(middle(edges(deep(load("th_behind"), (.36, .44, .90), .36, 0, 9, 40), .6, .5), LAMP, (.70, .28), (.10, .17), .85), LAMP, (.22, .42), (.08, .14), .7), LAMP, (.48, .16), (.07, .12), .6),
    "lf_hall": lambda: deep(load("th_drownedtemple"), (.50, .72, 1.18), .86, .16, 11), "lf_hall_sleep": lambda: edges(deep(load("th_drownedtemple"), (.72, .52, 1.26), .58, .10, 12, 90), .6, .5), "lf_hall_choir": lambda: middle(deep(load("th_drownedtemple"), (.46, .92, .96), .74, .42, 13, 120), (.42, .98, .86), (.5, .40), (.24, .44), .34),
    "lf_throne": lambda: deep(SHIP(), (.46, .92, 1.10), 1.25, .20, 15), "lf_throne_still": lambda: edges(deep(SHIP(), (.40, .60, 1.20), .82, .06, 16, 30), .6, .5), "lf_throne_hands": lambda: floor_glow(deep(SHIP(), (.44, .90, .78), .86, .05, 17, 140), (.25, .95, .70), .60, .55),
    # ------------------------------------------------ the Eighteen Thrones
    "et_door": lambda: light(load("th_cloakroom"), (1.04, 1.0, .98), 1.02), "et_door_cold": lambda: edges(light(load("th_cloakroom"), (.72, .84, 1.20), .70, .4), .45), "et_door_cracked": lambda: floor_glow(light(load("th_cloakroom"), (.92, .92, 1.02), .66, .5), (1.0, .82, .40), .58, 1.1),
    "et_harbor": lambda: light(load("th_ropetown"), (.96, 1.04, 1.04), .96), "et_harbor_high": lambda: edges(light(load("th_ropetown"), (.52, .92, 1.0), .72, .25), .5), "et_harbor_under": lambda: edges(deep(load("th_ropetown"), (.26, .62, .82), .62, 0, 21, 60), .6),
    "et_rain": lambda: light(load("th_drownedtemple"), (.94, 1.06, 1.08), 1.0), "et_rain_hard": lambda: light(load("th_drownedtemple"), (.66, .84, 1.12), .74, .3), "et_rain_black": lambda: edges(light(load("th_drownedtemple"), (.42, .46, .80), .46, .55), .7),
    "et_mire": lambda: light(load("th_fenroad"), (1.02, 1.06, .92), 1.04), "et_mire_hands": lambda: light(load("th_fenroad"), (.74, 1.10, .60), .80, .15), "et_mire_deep": lambda: edges(middle(light(load("th_fenroad"), (.46, .72, .46), .50, .2), (.80, 1.0, .40), (.5, .52), (.22, .16), .45), .7),
    "et_table": lambda: light(load("th_feast"), (1.08, 1.0, .90), 1.06), "et_table_gold": lambda: light(load("th_feast"), (1.36, 1.06, .60), 1.10), "et_table_bare": lambda: edges(light(load("th_feast"), (.82, .84, .96), .60, .7), .6),
    "et_wood": lambda: light(load("th_ashorchard"), (.94, 1.06, .92), .94), "et_wood_autumn": lambda: light(load("th_kingswood"), (1.22, .92, .62), .92), "et_wood_red": lambda: edges(light(load("th_kingswood"), (1.40, .50, .40), .74, .2), .55),
    "et_storm": lambda: light(load("th_kettlestacks"), (.92, .92, 1.10), .90), "et_storm_near": lambda: bolts(light(load("th_kettlestacks"), (.74, .74, 1.16), .66), ((.18, 61), (.62, 62)), foot=.60), "et_storm_in": lambda: bolts(light(load("th_kettlestacks"), (.92, .74, 1.24), .56, .2), ((.08, 63), (.32, 64), (.58, 65), (.86, 66)), (.92, .80, 1.0), foot=.68),
    "et_snow": lambda: light(load("th_snowline"), (.98, 1.0, 1.04), .96), "et_snow_blow": lambda: light(load("th_sailfield"), (.92, .98, 1.10), .92, .4), "et_snow_white": lambda: middle(light(load("th_sailfield"), (.90, .96, 1.08), .98, .75), (.94, .97, 1.0), (.5, .45), (.62, .5), .36),
    "et_forge": lambda: light(load("th_linkworks"), (1.04, .96, .92), .96), "et_forge_hot": lambda: floor_glow(light(load("th_linkworks"), (1.30, .80, .60), 1.0), (1.0, .42, .10), .60, 1.0), "et_forge_white": lambda: middle(floor_glow(light(load("th_linkworks"), (1.40, .84, .56), 1.10), (1.0, .56, .18), .56, 1.5), (1.0, .82, .48), (.5, .5), (.26, .34), .5),
    "et_lamps": lambda: light(load("th_longaudience"), (1.24, 1.0, .70), 1.06), "et_lamps_bright": lambda: middle(light(load("th_longaudience"), (1.40, 1.12, .74), 1.34), (1.0, .92, .66), (.5, .40), (.40, .42), .42), "et_lamps_white": lambda: middle(light(load("th_longaudience"), (1.40, 1.26, 1.0), 1.34), (1.0, .96, .84), (.5, .42), (.56, .56), .46),
    "et_chain": lambda: light(load("th_chainfort"), (.96, .96, 1.02), .92), "et_chain_red": lambda: light(load("th_chainfort"), (1.30, .66, .60), .84, .1), "et_chain_sky": lambda: edges(bolts(light(load("th_chainfort"), (.70, .72, 1.10), .60, .35), ((.70, 71), (.90, 72)), foot=.55), .5),
    "et_last": lambda: light(load("th_skypool"), (.86, .78, 1.10), .82), "et_last_lamp": lambda: middle(light(load("th_skypool"), (1.02, .80, .90), .76), LAMP, (.5, .44), (.26, .34), .70), "et_last_forge": lambda: floor_glow(light(load("th_skypool"), (1.16, .64, .74), .70), (1.0, .44, .14), .60, 1.2), "et_last_dark": lambda: edges(light(load("th_skypool"), (.50, .44, .84), .42, .3), .7),
    "et_oath": lambda: light(load("th_crownband"), (1.0, .98, 1.02), .96), "et_oath_chain": lambda: light(load("th_crownband"), (1.10, .62, .72), .72, .2), "et_oath_breaking": lambda: floor_glow(bolts(light(load("th_crownband"), (1.04, .92, 1.16), .86), ((.10, 81), (.38, 82), (.66, 83), (.92, 84)), (1.0, .88, .60), foot=.46), (1.0, .80, .36), .52, 1.3),
    # ------------------------------------------------ the Nine of Thunvald
    "hu_mountain": lambda: light(load("th_mounds"), (1.0, 1.0, 1.02), 1.0), "hu_mountain_dust": lambda: middle(light(load("th_mounds"), (1.02, .92, .80), .80, .30), (.78, .64, .46), (.5, .62), (.7, .30), .34), "hu_mountain_down": lambda: edges(light(load("th_mounds"), (1.10, .80, .66), .66, .15), .5),
    "hu_storm": lambda: light(load("hb_thunderhead"), (1.0, 1.0, .98), .98), "hu_storm_black": lambda: bolts(light(load("hb_thunderhead"), (.62, .70, 1.04), .56, .35), ((.24, 31), (.72, 33)), foot=.62), "hu_storm_gold": lambda: bolts(light(load("hb_thunderhead"), (1.22, .98, .66), .84, .45), ((.12, 35), (.50, 36), (.88, 37)), (1.0, .86, .50), foot=.66),
    "hu_sale": lambda: light(load("th_whitedunes"), (1.12, .86, .76), .82), "hu_sale_torches": lambda: middle(middle(light(load("th_whitedunes"), (.62, .60, 1.0), .50, .3), (1.0, .52, .16), (.14, .74), (.16, .30), .55), (1.0, .52, .16), (.86, .74), (.16, .30), .55),
    "hu_sale_gold": lambda: middle(light(load("th_whitedunes"), (1.24, .96, .50), .72, .5), (1.0, .80, .34), (.5, .40), (.36, .36), .40),
    "hu_duel": lambda: light(load("th_duelisle"), (1.02, .98, 1.0), .98), "hu_duel_wind": lambda: light(load("th_reedisles"), (.80, .88, 1.10), .70, .2), "hu_duel_moon": lambda: moon(edges(light(load("th_reedisles"), (.70, .60, 1.24), .46, .35), .5), at=(.50, .20), r=.13, color=(.80, .70, .96)),
    "hu_barley": lambda: light(load("th_barley"), (1.04, 1.02, .92), 1.06), "hu_barley_swarm": lambda: edges(light(load("th_barley"), (1.12, .84, .56), .72), .6, .5), "hu_barley_royal": lambda: middle(light(load("th_barley"), (1.26, .94, .48), .86), (1.0, .74, .20), (.5, .42), (.34, .40), .45),
    "hu_comet": lambda: light(load("th_barepoint"), (.86, .96, 1.22), .96), "hu_comet_falling": lambda: floor_glow(light(load("th_barepoint"), (1.0, .92, 1.06), .80), (1.0, .46, .16), .55, .9), "hu_comet_all": lambda: floor_glow(bolts(light(load("th_barepoint"), (1.08, .80, .74), .72), ((.18, 41), (.44, 42), (.70, 43), (.92, 44)), (1.0, .60, .28), foot=.40), (1.0, .38, .10), .52, 1.5),
    "hu_ridge": lambda: light(load("sg_cauldron"), (.80, .84, .92), .74, .45), "hu_ridge_lava": lambda: light(load("sg_cauldron"), (1.06, .96, .90), .96), "hu_ridge_both": lambda: edges(middle(light(load("sg_cauldron"), (1.26, .82, .64), 1.0), (1.0, .52, .16), (.5, .34), (.30, .34), .45), .5),
    "hu_steppe": lambda: light(load("th_steppe"), (1.0, 1.0, 1.0), .98), "hu_steppe_red": lambda: light(load("th_steppe"), (1.16, .82, .68), .78, .1), "hu_steppe_dusk": lambda: edges(light(load("th_steppe"), (1.04, .60, .72), .54, .15), .55),
    "hu_deck": lambda: light(load("th_skyquay"), (1.0, .98, 1.0), .96), "hu_deck_ink": lambda: edges(light(load("th_skyquay"), (.52, .58, .98), .50, .3), .75, .4), "hu_deck_storm": lambda: bolts(light(load("th_skyquay"), (.72, .70, 1.02), .58, .3), ((.12, 51), (.38, 52)), foot=.55),
    # ------------------------------------------------ Himmelhval
    "hv_ship_wind": lambda: light(load("th_hvalship"), (.78, .88, 1.10), .74, .3), "hv_ship_storm": lambda: bolts(light(load("th_hvalship"), (.70, .78, 1.12), .58, .4), ((.30, 6), (.56, 14))),
    "hv_cut_smoke": lambda: middle(light(load("th_redcut"), (1.16, .84, .62), .90), (1.0, .44, .12), (.5, .55), (.42, .22), .42), "hv_cut_fire": lambda: floor_glow(middle(light(load("th_redcut"), (1.22, .70, .48), .86), (1.0, .36, .06), (.5, .52), (.5, .24), .6), (1.0, .34, .05), .64, 1.1),
    "hv_mouth_tight": lambda: edges(light(load("th_hvalhalls"), (1.10, .70, .72), .74), .7, .45), "hv_mouth_dark": lambda: edges(light(load("th_hvalhalls"), (1.24, .46, .50), .56), .85, .3),
    "hv_iron_warm": lambda: middle(light(load("th_hvalhalls"), (1.08, .82, .74), .84, .45), (1.0, .40, .12), (.5, .5), (.3, .3), .35), "hv_iron_red": lambda: floor_glow(light(load("th_hvalhalls"), (1.10, .72, .60), .66, .55), (1.0, .32, .08), .60, 1.2),
    "hv_flood_boil": lambda: floor_glow(light(load("th_hvalhalls"), (1.26, .74, .52), .92), (1.0, .42, .10), .55, .9), "hv_flood_ice": lambda: light(load("th_hvalhalls"), (.62, .92, 1.42), .92, .6),
    "hv_door_moon": lambda: light(load("th_hvalheart"), (.84, .98, 1.26), 1.02, .65), "hv_door_shut": lambda: edges(light(load("th_hvalheart"), (.72, .82, 1.24), .66, .7), .6), "hv_lock_hot": lambda: floor_glow(light(load("th_hvalheart"), (1.10, .86, .72), .72, .55), (1.0, .40, .10), .62, .9),
    "hv_lock_white": lambda: middle(floor_glow(light(load("th_hvalheart"), (1.16, .92, .74), .92, .45), (1.0, .60, .24), .60, 1.2), (1.0, .70, .36), (.5, .5), (.4, .34), .4),
    "hv_heart_fast": lambda: middle(light(load("th_hvalheart"), (1.10, .70, .72), .66), (1.0, .28, .22), (.5, .42), (.26, .28), .36), "hv_heart_free": lambda: middle(light(load("th_hvalheart"), (1.06, 1.0, 1.04), 1.10, .25), (1.0, .84, .56), (.5, .40), (.46, .44), .65),
}


def main(argv):
    out = argv[argv.index("--sheet") + 1] if "--sheet" in argv else None
    names = [a for a in argv if a in SCENES] or list(SCENES)
    pics = []
    for n in names:
        px = SCENES[n]()
        save(n, px)
        pics.append((n, Image.fromarray((px * 255).astype(np.uint8)).resize((372, 209))))
    if out:
        S = Image.new("RGB", (4 * 376, (len(pics) + 3) // 4 * 226))
        d = ImageDraw.Draw(S)
        for i, (n, im) in enumerate(pics):
            S.paste(im, (i % 4 * 376, i // 4 * 226))
            d.text((i % 4 * 376 + 4, i // 4 * 226 + 211), n, fill="white")
        S.save(out)
    print(len(pics), "painted")


if __name__ == "__main__":
    main(sys.argv[1:])
