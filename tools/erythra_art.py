#!/usr/bin/env python3
"""Erythra's art (docs/erythra_brief.md): snow that's red, and a pine wood underneath it. The snow's our own snow and the creatures are our own creatures, in warm reds; what's come up from below the snow has no color in it at all.

    python3 tools/erythra_art.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from tools.petrified_art import find, turn

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/erythra"
C = ROOT / "assets/creatures"
N = 256
RED, DEEP, ROSE = ((96, 14, 26), (204, 58, 62), (255, 206, 194)), ((48, 6, 18), (142, 28, 42), (232, 122, 112)), ((168, 60, 64), (240, 150, 140), (255, 238, 228))
WHITE, IRON, SOOT = ((40, 58, 84), (146, 174, 204), (246, 251, 255)), ((14, 14, 20), (70, 72, 82), (168, 170, 180)), ((12, 6, 8), (58, 34, 34), (150, 96, 84))
RUST = ((44, 12, 10), (150, 58, 34), (244, 188, 132))
#: the ground's own reds: the hollows in it stay red, since anything darker looks like meat and not like snow
SNOWY, TRODDEN = ((168, 44, 50), (214, 82, 82), (255, 214, 204)), ((112, 20, 34), (164, 42, 52), (236, 138, 126))
GROUND = {  # name: (from, colors, how much is left, how bright)
    "snow": ("cl_snow_wind", SNOWY, .06, .98), "soft": ("ft_snow_powder", ROSE, .05, .96), "deep": ("cl_snow_trampled", TRODDEN, .06, 1.0), "packed": ("cl_snow_trampled", ((188, 92, 92), (232, 150, 140), (255, 232, 222)), .05, .86), "white": ("cl_snow_wind", WHITE, .2, 1.0), "frost": ("cl_scree_snow", WHITE, .3, .82), "iron": ("az_scree", IRON, .05, .8), "wall": ("cl_glacier_wall", DEEP, .06, .9),
    "wall_white": ("cl_glacier_wall", WHITE, .3, .72),
}
PROPS = {  # name: (from, how high the snow's come up it, or None for a picture that's red all over)
    "pine_tall": ("ek_pine_tall", .16), "pine_trio": ("ek_pine_trio", .2), "pine_young": ("asp_pine_young", .3), "pine_bent": ("asp_pine_bent", .2), "tip": ("asp_pine_tall", .5), "tips": ("ek_pine_trio", .58), "cabin": ("fe_cabin", .14), "small_cabin": ("fe_small_cabin", .34), "chimney": ("dn_chimney_brick", .3), "chimney_stone": ("dn_chimney_stone", .3),
    "chain": ("cs_chain_pile", .2), "boulder": ("ps_snow_boulder", None), "pines_red": ("ps_snow_pines", None), "drift": ("asp_red_drift", None), "dead": ("dead_pine_cluster", .2),
}
CREATURES = {
    "fox": ("rr_white_fox", RED, .2), "hare": ("cc_warren_hare", ROSE, .2), "wolf": ("az_timber_wolf", RUST, .25), "stag": ("cc_paled_stag", RUST, .3), "bear": ("st_black_bear", RED, .25), "owl": ("cc_grey_owl", ROSE, .3), "moth": ("cs_lantern_moth", ROSE, .4), "mole": ("ud_sky_mole", DEEP, .25), "beetle": ("st_bark_beetle", RED, .3), "drift": ("elemental_earth_2", RED, .15), "melt": ("elemental_water", RED, .12),
    "white_wolf": ("ps_dire_wolf", WHITE, .2), "white_walker": ("cs_shard_elemental_dim", WHITE, .3), "white_stag": ("pl_blighted_stag", WHITE, .15), "shoveller": ("cs_worker_golem", SOOT, .4),
    "rare_fox": ("ud_rare_fox", WHITE, .35), "rare_bear": ("ps_cave_bear", DEEP, .25), "rare_engine": ("cs_hauling_golem", RUST, .35),
    "boss_shovel": ("st_venture_shredder", SOOT, .4), "boss_white": ("sf_hoarfrost_stalker", WHITE, .5), "boss_pressed": ("bn_boss_red", RED, .3), "boss_knock": ("sk_lightning_elemental", ((10, 14, 40), (70, 120, 236), (236, 246, 255)), .45), "boss_soot": ("cs_mist_prowler", SOOT, .15), "boss_january": ("ps_boss_mammoth_matriarch", WHITE, .3),
    "boss_foreman": ("st_venture_foreman", ((40, 12, 12), (150, 62, 50), (250, 206, 170)), .55), "boss_madam": ("scholo_boss_noble_lady", ((40, 6, 14), (176, 40, 48), (255, 214, 198)), .35), "presser": ("kw_oil_miner", ((36, 14, 14), (136, 74, 62), (244, 210, 186)), .4), "soot_moth": ("cs_lantern_moth", SOOT, .15), "soot_mole": ("ud_sky_mole", SOOT, .15),
    "wing_flake": ("cs_rare_squallmother", ROSE, .2), "wing_quiet": ("cv_boss_last_wave", WHITE, .2), "wing_still": ("wt_gust_elemental", ROSE, .25),
}
DOORS = {"way": ("ent_gate_kodo_tusks", IRON, .1), "works": ("ent_wailing_maw", DEEP, .35), "flue": ("ent_exit_wishing_well", SOOT, .3), "cellar": ("ent_sinkhole_stairs", WHITE, .3)}


def snowed(im, high):
    """The same thing with red snow drifted up against it and lying along the top of it."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    h, w = a.shape[:2]
    al = a[..., 3]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    box = np.where(al.max(1) > 40)[0]
    top, bottom = box[0], box[-1]
    line = bottom - (bottom - top) * high + np.sin(x / w * 9 + 1) * h * .018 + np.sin(x / w * 23) * h * .008
    m = np.clip((y - line) / (h * .012), 0, 1)
    lit = np.asarray(Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)
    lip = np.clip((lit - np.roll(lit, max(2, h // 46), 0)) / 90, 0, 1) * (y < line)          # where there's nothing over it, it lies
    tex = np.asarray(turn(Image.open(find("cl_snow_wind")).convert("RGB").resize((N, N), Image.LANCZOS).convert("RGBA"), RED, .06)).astype(np.float32)[..., :3]
    lay = np.tile(np.asarray(Image.fromarray(tex.astype(np.uint8)).resize((max(8, w // 2), max(8, w // 2))), np.float32), (3, 3, 1))[:h, :w]
    if lay.shape[0] < h or lay.shape[1] < w:
        lay = np.asarray(Image.fromarray(tex.astype(np.uint8)).resize((w, h)), np.float32)
    base = lay * (1.12 - .34 * np.clip((y - line) / (h * .3), 0, 1))[..., None]
    k = np.maximum(m, lip * .85)[..., None]
    a[..., :3] = a[..., :3] * np.array((.92, .84, .84)) * (1 - k) + np.clip(base + np.array((40, 26, 24), np.float32) * lip[..., None], 0, 255) * k
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def main():
    for d in ("props", "ground"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    for n, (src, col, keep, gain) in GROUND.items():
        im = Image.open(find(src)).convert("RGB").resize((N, N), Image.LANCZOS).convert("RGBA")
        turn(im, col, keep, gain).convert("RGB").save(OUT / "ground" / f"ey_{n}.png")
    for n, (src, high) in PROPS.items():
        im = Image.open(find(src)).convert("RGBA")
        (snowed(im, high) if high else turn(im, RED, .3)).save(OUT / "props" / f"ey_{n}.png")
    for n, (src, col, keep) in CREATURES.items():
        turn(Image.open(C / f"{src}.png").convert("RGBA"), col, keep).save(C / f"ey_{n}.png")
    for n, (src, col, keep) in DOORS.items():
        turn(Image.open(ROOT / f"assets/tiles/cave_entrances/{src}.png"), col, keep).save(ROOT / f"assets/tiles/cave_entrances/ent_ey_{n}.png")
    print(len(GROUND), "grounds,", len(PROPS), "props,", len(CREATURES), "creatures")


if __name__ == "__main__":
    main()
