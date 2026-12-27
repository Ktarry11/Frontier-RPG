#!/usr/bin/env python3
"""The Bone Country's art (docs/bone_country_brief.md): ivory to walk on and the inside of it, which is drawn here; and everything else is sand, leaves, trees and animals that we already had, in the country's own colors: cream, rust and a green-blue.

    python3 tools/bone_art.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from tools.petrified_art import find, turn

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/bone_country"
C = ROOT / "assets/creatures"
IVORY, CREAM, RUST = ((92, 66, 44), (214, 190, 150), (255, 246, 222)), ((120, 92, 60), (226, 200, 156), (255, 240, 206)), ((60, 16, 10), (164, 62, 36), (246, 166, 98))
MARROW, TEAL, DARK, GOLD = ((40, 4, 8), (160, 30, 34), (255, 150, 110)), ((8, 40, 48), (40, 140, 140), (190, 246, 226)), ((14, 10, 12), (74, 56, 52), (190, 160, 130)), ((80, 40, 8), (218, 146, 40), (255, 232, 160))
N = 256


def _wrap(a, b):
    d = np.abs(a - b)
    return np.minimum(d, N - d)


def worley(n, seed, sx=1.0, sy=1.0):
    """The nearest seed and the next one, on a tile that joins up with itself."""
    rng = np.random.default_rng(seed)
    k = int(np.ceil(np.sqrt(n)))
    pts = [((i + rng.uniform(.1, .9)) * N / k, (j + rng.uniform(.1, .9)) * N / k) for i in range(k) for j in range(k)]
    y, x = np.mgrid[0:N, 0:N].astype(np.float32)
    d = np.sort(np.stack([np.hypot(_wrap(x, px) * sx, _wrap(y, py) * sy) for px, py in pts]), axis=0)
    return d[0], d[1]


def noise(seed, waves=5, stretch=1.0):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:N, 0:N].astype(np.float32) * 2 * np.pi / N
    out = np.zeros((N, N), np.float32)
    for f in range(1, waves + 1):
        for _ in range(4):
            fx, fy = rng.integers(-f, f + 1), rng.integers(-f, f + 1)
            out += np.sin(x * int(fx * stretch) + y * int(fy) + rng.uniform(0, 6.28)) / f
    return out / out.std()


def ramp(g, stone):
    return np.dstack([np.interp(g, (0.02, 0.5, 0.97), [s[c] for s in stone]) for c in range(3)])


def bone(seed=5, stone=IVORY, cracks=.5):
    """Polished: a long grain, the odd pit, and a few hairline cracks."""
    a, b = worley(9, seed)
    edge = np.clip(1 - (b - a + noise(seed + 1, 7) * 2.2) / 2.0, 0, 1)
    pa, _ = worley(150, seed + 2)
    pits = np.clip(1 - pa / 2.2, 0, 1)
    y, x = np.mgrid[0:N, 0:N].astype(np.float32) * 2 * np.pi / N
    grain = np.sin(y * 34 + 2.2 * np.sin(x * 2) + noise(seed + 3, 4) * .9)
    g = .60 + noise(seed + 4, 4) * .055 + grain * .035 - edge * cracks * .42 - pits * .16
    return ramp(np.clip(g, 0, 1), stone)


def sponge(seed=9, fill=DARK, glow=0.0):
    """What's inside a bone: struts, and holes with something in them."""
    a, b = worley(64, seed)
    strut = np.clip(1 - (b - a) / 9.0, 0, 1) ** .7
    hole = ramp(np.clip(.25 + a / 40 + noise(seed + 1, 6) * .07 + glow * np.clip(1 - a / 12, 0, 1), 0, 1), fill)
    lit = ramp(np.clip(.34 + strut * .5 + noise(seed + 2, 5) * .05, 0, 1), IVORY)
    m = np.clip((strut - .32) * 5, 0, 1)[..., None]
    return hole * (1 - m) + lit * m


def tinted(name, stone, keep=.15, gain=1.0):
    im = Image.open(find(name)).convert("RGB").resize((N, N), Image.LANCZOS)
    return np.asarray(turn(im.convert("RGBA"), stone, keep, gain).convert("RGB")).astype(np.float32)


#: a picture we had: (it, colors, how much of it's left)
PROPS = {
    "tree_red": ("az_autumn_tree", None, 1), "tree_rust": ("ud_tree_red", RUST, .35), "tree_pale": ("ud_tree_birch", RUST, .55), "tree_thread": ("sk_silver_tree", CREAM, .3), "thorns": ("mu_bone_thorn_bush", RUST, .4),
    "skull": ("ds_kodo_skull_giant", IVORY, .35), "ribs": ("ds_kodo_ribcage", IVORY, .35), "spine": ("ds_kodo_spine", IVORY, .35), "arch": ("fz_rib_arch", IVORY, .3), "tusks": ("crab_claw_arch", IVORY, .4), "heap": ("dw_bone_heap", IVORY, .3), "rack": ("pl_bone_barricade", IVORY, .3),
    "geode": ("mu_rib_geode", None, 1), "marrow_spout": ("mu_sinew_bone_heap", MARROW, .5), "crystals": ("cs_crystal_burst", TEAL, .3), "salt": ("cs_crystal_burst", CREAM, .2), "altar": ("fz_bone_altar", IVORY, .35), "nest": ("dw_bone_nest", None, 1), "fungus": ("wd_fungus_bones", RUST, .55),
}
CREATURES = {
    "vulture": ("pl_carrion_vulture", RUST, .45), "grub": ("cs_blight_grub", MARROW, .3), "beetle": ("st_bark_beetle", IVORY, .25), "hyena": ("fe_hyena", RUST, .4), "stag": ("cs_sap_stag", RUST, .4), "spider": ("wt_canopy_spider", IVORY, .3), "crab": ("az_shore_crab", TEAL, .35), "eel": ("sea_reef_moray", MARROW, .3),
    "golem": ("sr_brace_golem", IVORY, .35), "rattler": ("cs_gilded_serpent", IVORY, .3), "bat": ("cs_shardlight_bat", RUST, .4), "goat": ("sk_sky_goat", IVORY, .4),
    "rare_vulture": ("vulture_3", TEAL, .35), "rare_hyena": ("hyena_2", GOLD, .35), "rare_splinter": ("sdb_footing_golem", IVORY, .2),
    "marrow_ooze": ("mar_foulspore_ooze", MARROW, .2), "marrow_sprite": ("md_low_bear", MARROW, .2), "knitter": ("wt_canopy_spider", MARROW, .3),
    "boss_drill": ("sc_slagged_golem", MARROW, .35), "boss_splint": ("cs_anchor_golem", IVORY, .3), "boss_red": ("st_sap_ooze", MARROW, .15), "boss_doctor": ("hin_fallen_doctor", None, 1), "boss_better": ("sr_heart_elemental", MARROW, .35), "boss_ache": ("fz_boss_wound_heart", TEAL, .3),
    "boss_ear": ("ms_boss_skrrath", IVORY, .3), "boss_knuckle": ("sr_boss_stone_hand", IVORY, .25), "wing_hand": ("fb_obj_hand", IVORY, .2), "wing_dream": ("tw_boss_heart", GOLD, .3),
}
DOORS = {"ear": ("ent_wailing_maw", IVORY, .3), "knuckle": ("ent_tan", IVORY, .3), "break": ("ent_collapsed_mine", IVORY, .3), "tusks": ("crab_claw_arch", IVORY, .4)}


def main():
    for d in ("props", "ground"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    ground = {
        "bone": bone(), "bone_old": bone(21, ((70, 52, 38), (178, 150, 112), (236, 214, 176)), .8), "bone_new": bone(33, ((150, 90, 84), (246, 214, 200), (255, 250, 244)), .15), "sponge": sponge(), "sponge_red": sponge(12, MARROW, .5), "sponge_gold": sponge(14, GOLD, .4),
        "meal": tinted("dc_garden_sand", CREAM, .1), "meal_low": tinted("az_dig_sand", CREAM, .1, .92), "drift": tinted("si_dune", CREAM, .1, 1.04) if list((ROOT / "assets/tiles").glob("*/*/si_dune.png")) else tinted("fe_deep_sand", CREAM, .1, 1.04), "rust": tinted("rr_red_leaves", RUST, .45), "rust_deep": tinted("az_leaf_floor", RUST, .3, .85), "gold": tinted("az_leaf_gold", GOLD, .4), "moss": tinted("fe_sorrel_moss", TEAL, .35),
        "salt": tinted("cs_cracked_mud", ((60, 120, 120), (190, 226, 214), (250, 255, 246)), .05), "canal": tinted("cs_cracked_mud", TEAL, .1, .9), "wall": tinted("cl_glacier_wall", IVORY, .05), "wall_red": tinted("cl_glacier_wall", MARROW, .1, .7), "flags": tinted("cs_paving_cracked", CREAM, .2),
    }
    for n, px in ground.items():
        Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), "RGB").save(OUT / "ground" / f"bn_{n}.png")
    for n, (src, stone, keep) in PROPS.items():
        if stone:
            turn(Image.open(find(src)), stone, keep).save(OUT / "props" / f"bn_{n}.png")
    for n, (src, stone, keep) in CREATURES.items():
        if stone:
            turn(Image.open(C / f"{src}.png").convert("RGBA"), stone, keep).save(C / f"bn_{n}.png")
    for n, (src, stone, keep) in DOORS.items():
        f = ROOT / f"assets/tiles/cave_entrances/{src}.png"
        f = f if f.exists() else (find(src) if n == "tusks" else ROOT / "assets/tiles/cave_entrances/entrance_tan_sand.png")
        turn(Image.open(f).convert("RGBA"), stone, keep).save(ROOT / f"assets/tiles/cave_entrances/ent_bn_{n}.png")
    print(len(ground), "grounds,", len(PROPS), "props,", len(CREATURES), "creatures")


if __name__ == "__main__":
    main()
