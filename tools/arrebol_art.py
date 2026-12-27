#!/usr/bin/env python3
"""Arrebol's art (docs/arrebol_brief.md): hills made out of evenings, one thin stripe of color for each. Everything's a picture that we've already got, with the colors of a sunset laid through it.

    PYTHONPATH=. python3 tools/arrebol_art.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

from tools.petrified_art import find, turn

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/arrebol"
C = ROOT / "assets/creatures"
N = 256
#: shadow, middle, light
EVENINGS = {
    "cream": ((176, 148, 118), (232, 210, 176), (255, 246, 226)), "gold": ((150, 92, 30), (226, 164, 66), (255, 226, 142)), "tangerine": ((138, 56, 24), (218, 110, 54), (255, 188, 122)), "rose": ((140, 62, 70), (218, 124, 122), (255, 206, 192)),
    "carmine": ((90, 20, 30), (164, 52, 54), (236, 132, 112)), "violet": ((60, 36, 80), (122, 84, 142), (206, 170, 212)), "teal": ((40, 78, 82), (98, 148, 142), (190, 218, 200)), "night": ((8, 10, 24), (34, 40, 68), (96, 108, 150)),
}
GROUND = {"cream": ("sn_rippled_sand", .06, 1.0), "gold": ("sn_rippled_sand", .06, .98), "tangerine": ("sk_sandstone", .06, .98), "rose": ("sn_rippled_sand", .05, .98), "carmine": ("sk_sandstone", .06, 1.0), "violet": ("sk_sandstone", .06, .98), "teal": ("sk_sandstone", .06, .98), "night": ("az_scree", .04, 1.0), "trod": ("sn_cracked_clay", .3, 1.0), "wall": ("sn_layered_stone", .1, .96), "wall_night": ("sn_layered_stone", .04, .9)}
OF = {"trod": "cream", "wall": "carmine", "wall_night": "night"}
G, T, R, CA, V, TE, NI, CR = (EVENINGS[k] for k in ("gold", "tangerine", "rose", "carmine", "violet", "teal", "night", "cream"))
PROPS = {"hoodoo": ("ds_badland_hoodoo", 9), "boulder": ("ds_badland_boulder", 6), "spire": ("sn_rock_spire", 13), "arch": ("sn_rock_arch", 10), "rock": ("sn_boulder_red", 7)}
PLAIN = {"house": ("si_mud_house", R, .42), "house_tall": ("si_mud_house_tall", T, .42), "house_gold": ("si_mud_house", G, .5), "tower": ("si_mud_tower", CA, .4), "rock_night": ("sn_boulder_red", NI, .08), "spire_night": ("sn_rock_spire", NI, .08), "tuft": ("asp_grass_tussock", G, .45), "jars": ("ds_jars_baskets", R, .5)}
CREATURES = {
    "goat": ("sk_sky_goat", CR, .4), "ram": ("tf_cloudwool_ram", R, .35), "fox": ("rr_white_fox", T, .2), "hare": ("cs_meadow_hare", G, .3), "vulture": ("vulture_2", CA, .35), "lizard": ("lizard_rock", T, .25), "viper": ("si_viper", V, .3), "owl": ("cs_canopy_owl", NI, .3), "wolf": ("az_timber_wolf", NI, .2),
    "loose": ("elemental_air_2", G, .12), "dust": ("sc_heap_dust_devil", R, .2), "dark": ("cs_drop_shade", NI, .15), "cutter": ("st_venture_foreman", R, .55), "sifter": ("cs_worker_golem", T, .4), "hound": ("sc_war_hound", CA, .4),
    "rare_ram": ("tf_rime_ram", G, .2), "rare_vulture": ("bn_rare_vulture", V, .25), "rare_dust": ("elemental_air_2", TE, .1),
    "boss_gang": ("dark_iron_warlord", CA, .5), "boss_noon": ("sk_lightning_elemental", G, .12), "boss_sieve": ("cs_hauling_golem", T, .35), "boss_lady": ("scholo_boss_noble_lady", V, .45), "boss_night": ("un_boss_dark", NI, .2), "boss_first": ("cs_rare_squallmother", CR, .2), "boss_guest": ("scholo_boss_ghost_lady", R, .25), "boss_wolf": ("ey_white_wolf", NI, .12),
    "wing_week": ("elemental_air_2", V, .1), "wing_keeper": ("cs_mist_prowler", NI, .2), "wing_all": ("cs_rare_squallmother", CA, .2),
}
DOORS = {"way": ("ent_exit_slot_canyon", T, .25), "quarry": ("ent_collapsed_mine", CA, .4), "cut": ("ent_exit_cave_daylight", R, .35), "shift": ("ent_exit_mine_adit", NI, .35)}


def striped(im, n, keep=.2, seed=1):
    """n evenings laid one on top of another through a rock, thick ones and thin ones."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    h, w = a.shape[:2]
    rng = np.random.default_rng(seed)
    order = ["carmine", "tangerine", "gold", "cream", "rose", "violet", "teal", "gold", "rose", "cream", "tangerine", "carmine", "teal"]
    edges = np.cumsum(rng.uniform(.4, 1.6, n))
    edges = edges / edges[-1]
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    lay = y / h + .018 * np.sin(x / w * 7 + 1) + .008 * np.sin(x / w * 19)
    out, at = np.zeros_like(a), np.searchsorted(edges, np.clip(lay, 0, .999))
    for i in range(n):
        got = np.asarray(turn(im, EVENINGS[order[(i + seed) % len(order)]], keep)).astype(np.float32)
        out = np.where((at == i)[..., None], got, out)
    out[..., 3] = a[..., 3]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


def main():
    for d in ("props", "ground"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    for n, (src, keep, gain) in GROUND.items():
        im = Image.open(find(src)).convert("RGB").resize((N, N), Image.LANCZOS).convert("RGBA")
        turn(im, EVENINGS[OF.get(n, n)], keep, gain).convert("RGB").save(OUT / "ground" / f"ar_{n}.png")
    for i, (n, (src, bands)) in enumerate(PROPS.items()):
        striped(Image.open(find(src)), bands, seed=i + 2).save(OUT / "props" / f"ar_{n}.png")
    for n, (src, col, keep) in PLAIN.items():
        turn(Image.open(find(src)).convert("RGBA"), col, keep).save(OUT / "props" / f"ar_{n}.png")
    for n, (src, col, keep) in CREATURES.items():
        turn(Image.open(C / f"{src}.png").convert("RGBA"), col, keep).save(C / f"ar_{n}.png")
    for n, (src, col, keep) in DOORS.items():
        turn(Image.open(ROOT / f"assets/tiles/cave_entrances/{src}.png"), col, keep).save(ROOT / f"assets/tiles/cave_entrances/ent_ar_{n}.png")
    print(len(GROUND), "grounds,", len(PROPS) + len(PLAIN), "props,", len(CREATURES), "creatures")


if __name__ == "__main__":
    main()
