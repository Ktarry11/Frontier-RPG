#!/usr/bin/env python3
"""The World Below the World's art (docs/world_below_brief.md): the Barrens, from underneath, at night. It's the Barrens' own pictures with every color turned round to the other side of the wheel, and a ground that's drawn here: dark glass, with the
fires of the people overhead shining up through it.

    python3 tools/under_art.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from tools.bone_art import noise
from tools.petrified_art import find, turn

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/under"
C = ROOT / "assets/creatures"
N = 256
NIGHT, ASH, EMBER, FROST = ((4, 6, 20), (44, 60, 116), (176, 206, 255)), ((10, 10, 16), (70, 74, 92), (190, 196, 214)), ((40, 12, 4), (214, 112, 30), (255, 226, 150)), ((8, 22, 48), (92, 150, 200), (232, 250, 255))


def other(im, deg=196, sat=.92, val=.92, lift=0.0):
    """The same thing with its colors turned round to the other side."""
    a = np.asarray(im.convert("RGBA"))
    h = np.asarray(Image.fromarray(a[..., :3]).convert("HSV")).astype(np.float32)
    h[..., 0] = (h[..., 0] + deg / 360 * 256) % 256
    h[..., 1], h[..., 2] = np.clip(h[..., 1] * sat, 0, 255), np.clip(h[..., 2] * val + lift, 0, 255)
    return Image.fromarray(np.dstack([np.asarray(Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")), a[..., 3]]), "RGBA")


def _wrapped(a, r):
    big = Image.fromarray(np.tile(np.clip(a, 0, 255).astype(np.uint8), (3, 3) if a.ndim == 2 else (3, 3, 1))).filter(ImageFilter.GaussianBlur(r))
    return np.asarray(big, np.float32)[N:2 * N, N:2 * N]


def dark(seed, warm=0.0):
    """Glass at night: nearly black, with a slow drift of blue in it."""
    n = _wrapped(noise(seed, 5) * 26 + 128, 5) / 128 - 1
    f = noise(seed + 1, 9) * .5
    v = np.clip(1 + n * .55 + f * .07, .35, 1.8)[..., None]
    return v * (np.array((15, 20, 47), np.float32) * (1 - warm) + np.array((74, 38, 20), np.float32) * warm)


def glass(stars, big, seed, warm=0.0):
    """Dark ground with lights a long way down in it."""
    rng = np.random.default_rng(seed)
    dots = np.zeros((N, N, 3), np.float32)
    for k in range(stars):
        x, y = rng.integers(0, N, 2)
        c = np.array([(255, 214, 140), (255, 170, 84), (255, 240, 210)][rng.integers(0, 3)], np.float32) * rng.uniform(.3, 1.0)
        dots[y, x] += c
        if k < big:
            for dx, dy in ((1, 0), (0, 1), (1, 1), (-1, 0), (0, -1)):
                dots[(y + dy) % N, (x + dx) % N] += c * .8
    return dark(7, warm) + dots + _wrapped(np.clip(dots * 3, 0, 255), 1.6) * 1.5 + _wrapped(np.clip(dots * 4, 0, 255), 6) * 2.4


def window():
    """The bottom of a pool, with somebody's noon on the other side of it."""
    a = np.asarray(Image.open(find("az_drowned_mosaic")).convert("RGB").resize((N, N), Image.LANCZOS), np.float32)
    g = a.mean(2, keepdims=True)
    return np.clip(np.array((150, 226, 255)) * (.55 + g / 255 * .75), 0, 255)


PROPS = ("acacia_tree", "barrens_cactus", "br_agave_spike", "br_baobab", "br_caravan_wagon", "br_crossroads_watchtower", "br_dead_tree_vulture", "br_golden_grass_tuft", "br_green_oak", "br_hitching_trough", "br_kodo_skeleton", "br_kodo_tusk_gate", "br_kolkar_tent", "br_mossy_boulder", "br_quilboar_hut", "br_raptor_nest",
         "br_razorfen_bramble_gate", "br_sandstone_arch", "br_sandstone_boulders", "br_sandstone_spire", "br_signpost", "br_tauren_tipi", "br_tauren_totem", "br_termite_mound", "br_thorn_scrub", "br_umbrella_acacia", "kodo_skull", "nb_harpy_eyrie")
CREATURES = {  # name: (from, None for the other side of the wheel, or a set of colors, how much is left)
    "kodo": ("kodo_2", None), "raptor": ("raptor_1", None), "hyena": ("hyena_1", None), "lizard": ("az_thunder_lizard", None), "crocolisk": ("crocolisk_1", None), "quilboar": ("quilboar_2", None), "geomancer": ("quilboar_geomancer", None), "vulture": ("vulture_2", None), "scorpion": ("scorpion", None),
    "centaur": ("dc_magram_boneshaper", None), "grunt": ("skeleton_warrior_2", (ASH, .2)), "snuffer": ("spirit_shade" if (C / "spirit_shade.png").exists() else "dw_spectral_stablehand", (NIGHT, .15)),
    "rare_kodo": ("kodo_3", (FROST, .2)), "rare_raptor": ("raptor_4", (ASH, .2)), "rare_roc": ("sk_thunderbird", None),
    "boss_hand": ("sr_boss_stone_hand", (NIGHT, .2)), "boss_twins": ("strat_boss_crypt_lord", None), "boss_sergeant": ("strat_boss_cannon_master", (ASH, .25)), "boss_eater": ("abyss_abyssal_lanternfish", (EMBER, .3)), "boss_khan": ("dc_rare_khan_hratha", (NIGHT, .25)), "boss_dark": ("dw_rare_many_eyes" if (C / "dw_rare_many_eyes.png").exists() else "dw_many_eyed_crow", (NIGHT, .2)),
    "boss_well": ("wt_sap_crocolisk", (FROST, .3)), "boss_herd": ("dm_ghost_kodo", (FROST, .3)), "wing_feet": ("golem_stone_3", (NIGHT, .2)), "wing_sun": ("sr_heart_elemental", (EMBER, .2)),
}
DOORS = {"well": ("ent_exit_wishing_well", None), "embers": ("ent_wailing_maw", None), "deep": ("ent_sinkhole_stairs", None), "road": ("ent_gate_kodo_tusks", None)}


def main():
    for d in ("props", "ground"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    ground = {"glass": glass(20, 3, 1), "stars": glass(90, 22, 2, .12), "blaze": glass(260, 130, 3, .16), "dark": glass(0, 0, 5), "cold": dark(11) * np.array((.62, .5, .36), np.float32), "road": glass(620, 170, 4, .42), "window": window()}
    for n in ("savanna_dry_grass", "tall_dry_grass", "red_grass_mix"):
        im = Image.open(ROOT / f"assets/tiles/barrens/grass/{n}.png").convert("RGBA").resize((N, N), Image.LANCZOS)
        ground[{"savanna_dry_grass": "grass", "tall_dry_grass": "tall", "red_grass_mix": "teal"}[n]] = np.asarray(other(im, 196, .8, .62).convert("RGB")).astype(np.float32)
    for n, (src, stone, gain) in {"wall": ("cl_glacier_wall", NIGHT, .9), "void": ("cl_mere_deep", ((2, 2, 8), (10, 14, 34), (60, 80, 150)), .8), "ash": ("az_scree", ASH, .7)}.items():
        ground[n] = np.asarray(turn(Image.open(find(src)).convert("RGB").resize((N, N), Image.LANCZOS).convert("RGBA"), stone, .05, gain).convert("RGB")).astype(np.float32)
    for n, px in ground.items():
        Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), "RGB").save(OUT / "ground" / f"un_{n}.png")
    for n in PROPS:
        other(Image.open(ROOT / f"assets/tiles/barrens/props/{n}.png")).save(OUT / "props" / f"un_{n.replace('br_', '').replace('nb_', '').replace('barrens_', '')}.png")
    for n, (src, how) in CREATURES.items():
        im = Image.open(C / f"{src}.png").convert("RGBA")
        (turn(im, how[0], how[1]) if how else other(im)).save(C / f"un_{n}.png")
    for n, (src, _) in DOORS.items():
        other(Image.open(ROOT / f"assets/tiles/cave_entrances/{src}.png")).save(ROOT / f"assets/tiles/cave_entrances/ent_un_{n}.png")
    print(len(ground), "grounds,", len(PROPS), "props,", len(CREATURES), "creatures")


if __name__ == "__main__":
    main()
