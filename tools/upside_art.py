#!/usr/bin/env python3
"""The Upside-Down Forest's art (docs/upside_down_brief.md): trees that we already had, put together the other way up. The roots are at the top, and what's coming out of the ground at the bottom is the leaves.

    python3 tools/upside_art.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from tools.petrified_art import find, turn  # noqa: E402

OUT = ROOT / "assets/tiles/upside/props"
C = "assets/creatures/"


def pic(name):
    im = Image.open(find(name)).convert("RGBA")
    return im.crop(im.getbbox())


def recolor(im, hue=None, sat=1.0, val=1.0):
    from tools.colorless_art import one
    return one(im, hue, sat, val)


def hole(size, box, leaves=None, squash=1.0):
    """A dark hole in the ground with the top of a tree in it."""
    W = Image.new("RGBA", size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(W)
    d.ellipse((x0 - 5, y0 - 3, x1 + 5, y1 + 5), fill=(52, 36, 22, 255))
    d.ellipse(box, fill=(14, 12, 10, 255))
    if leaves is not None:
        top = leaves.crop((0, 0, leaves.width, int(leaves.height * .55))).resize((int((x1 - x0) * 1.02), int((y1 - y0) * 1.25)), Image.LANCZOS)
        L = Image.new("RGBA", size, (0, 0, 0, 0))
        L.alpha_composite(top, (int((x0 + x1 - top.width) / 2), int((y0 + y1 - top.height) / 2)))
        yy, xx = np.mgrid[0:size[1], 0:size[0]]
        cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 * 1.04, (y1 - y0) / 2 * 1.12
        r = np.hypot((xx - cx) / rx, (yy - cy) / ry)
        a = np.asarray(L).copy().astype(np.float32)
        a[..., :3] *= np.clip(.55 + r * .55, 0, 1.05)[..., None]            # darker towards the middle, where it goes down
        a[..., 3] *= np.clip((1.06 - r) * 12, 0, 1)
        W.alpha_composite(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA"))
    return W


#: bark: its shadow, its middle and its light
BROWN, RUST, HONEY, PALE = ((38, 22, 12), (142, 98, 60), (244, 214, 164)), ((44, 18, 12), (158, 84, 54), (246, 200, 160)), ((48, 28, 8), (176, 122, 56), (255, 230, 166)), ((44, 44, 60), (156, 160, 176), (246, 248, 255))


def upside(leaves, roots, wide=1.0, bark=BROWN, flip=False):
    """The bare top of one tree for roots, up in the air, and the leaves of another coming out of the hole that it goes down."""
    size = (256, 320)
    W = hole(size, (34, 236, 222, 306), pic(leaves))
    r = turn(pic(roots), bark, .22)
    if flip:
        r = r.transpose(Image.FLIP_LEFT_RIGHT)
    k = min(236 * wide / r.width, 268 / r.height)
    r = r.resize((int(r.width * k), int(r.height * k)), Image.LANCZOS)
    a = np.asarray(r).copy().astype(np.float32)
    y = np.linspace(0, 1, r.height)[:, None]
    a[..., 3] *= np.clip((1.0 - y) * 14, 0, 1)                              # it goes down among the leaves
    W.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA"), ((256 - r.width) // 2, 278 - r.height))
    front = hole(size, (34, 236, 222, 306), pic(leaves))
    f = np.asarray(front).copy().astype(np.float32)
    yy = np.mgrid[0:320, 0:256][0]
    f[..., 3] *= np.clip((yy - 272) / 10, 0, 1) * (np.asarray(front)[..., :3].max(-1) > 34)
    W.alpha_composite(Image.fromarray(f.astype(np.uint8), "RGBA"))
    return W.crop(W.getbbox())


def pool(w=220, h=84, lift=46, hue=(70, 168, 190)):
    """A pool that isn't on anything: the water, a bright edge, drips off the bottom of it, and its shadow on the ground."""
    W = Image.new("RGBA", (w + 20, h + lift + 40), (0, 0, 0, 0))
    s = Image.new("RGBA", W.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).ellipse((30, h + lift - 14, w - 10, h + lift + 26), fill=(0, 0, 0, 120))
    W.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)))
    tex = np.asarray(Image.open(find("mg_lake_mid")).convert("RGB").resize((w + 20, (w + 20) // 2)), np.float32)
    yy, xx = np.mgrid[0:W.height, 0:W.width].astype(np.float32)
    cx, cy = W.width / 2, h / 2 + 6
    r = np.hypot((xx - cx) / (w / 2), (yy - cy) / np.where(yy > cy, h / 2 * 1.0, h / 2 * .72)) + .03 * np.sin(np.arctan2(yy - cy, xx - cx) * 5 + 1)
    t = np.resize(tex, (W.height, W.width, 3)) if tex.shape[0] < W.height else tex[:W.height, :W.width]
    lit = np.clip(1.15 - (yy - cy) / h * 1.3, .35, 1.4)[..., None]
    px = t * lit * .8 + np.array(hue, np.float32) * .25
    edge = np.clip(1 - np.abs(r - .95) * 14, 0, 1)[..., None]
    px = px * (1 - edge * .7) + 255 * edge * .7
    W.alpha_composite(Image.fromarray(np.dstack([np.clip(px, 0, 255), np.clip((1 - r) * 30, 0, 1) * 235]).astype(np.uint8), "RGBA"))
    d = ImageDraw.Draw(W)
    for x, y in ((.3, .1), (.46, .3), (.58, .16), (.7, .34)):                # and it's dripping upward, into itself
        px_, py_ = int(20 + x * w), int(h + 4 + y * lift)
        d.ellipse((px_, py_, px_ + 5, py_ + 8), fill=(190, 236, 246, 220))
    return W


PROPS = {
    "tree_green": lambda: upside("mg_ancient_oak", "cs_scorched_tree"), "tree_gold": lambda: upside("cs_great_tree", "cs_scorched_tree", bark=HONEY, flip=True), "tree_red": lambda: upside("az_autumn_tree", "cs_scorched_tree", bark=RUST), "tree_blossom": lambda: upside("mg_blossom_tree", "cs_scorched_tree", bark=PALE, flip=True),
    "tree_snag": lambda: upside("fe_giant_tree", "fe_dead_snag", .5, HONEY), "tree_old": lambda: upside("fe_giant_tree", "st_giant_snag", .6, RUST), "tree_birch": lambda: upside("mg_silver_birch", "cs_scorched_tree", .8, PALE),
    "pool": pool, "pool_small": lambda: pool(150, 60, 34), "pool_gold": lambda: pool(190, 72, 40, (230, 190, 90)),
}
#: creature: (from, hue or None to leave it, how much color, how bright)
CREATURES = {
    "bark_beetle": ("st_bark_beetle", 70, 1.1, 1.0), "root_crawler": ("cs_root_crawler", 28, 1.1, 1.0), "sky_mole": ("kw_pale_mole", 26, 1.6, .8), "badger": ("kw_crust_badger", None, .5, 1.05), "squirrel": ("cs_canopy_squirrel", 18, 1.3, 1.0), "burrow_owl": ("cs_canopy_owl", 30, 1.0, 1.0), "ground_bat": ("cs_shardlight_bat", 40, .8, .9),
    "root_stag": ("fw_jadefire_stag", 95, .9, 1.0), "moss_boar": ("rr_moss_boar", 90, 1.0, 1.0), "spider": ("wt_canopy_spider", 80, 1.1, 1.0), "sprite": ("cs_goldleaf_sprite", 60, 1.2, 1.05), "treant": ("treant_1", 30, .9, 1.0), "strangler": ("cs_root_strangler", 24, 1.0, .9), "netter": ("cs_salvage_bandit", 200, .7, 1.0),
    "cloud_ray": ("cs_cloud_ray_gold", 205, .5, 1.15), "caterpillar": ("si_boss_dune_worm", 88, 1.3, 1.1), "leaf_mite": ("cs_heartwood_beetle", 95, 1.2, 1.0),
    "rare_fox": ("rr_white_fox", 24, 2.6, .95), "rare_moth": ("wt_leafwing_moth", 45, 1.3, 1.1), "rare_tortoise": ("sk_moss_tortoise", 90, 1.1, 1.0),
    "boss_squirrel": ("cs_canopy_squirrel", 8, 1.5, .85), "boss_owl": ("st_canopy_owl", 35, .9, 1.0), "boss_netter": ("cs_rogue_scholar", 205, .8, 1.0), "boss_hollow": ("st_redwood_ancient", 34, 1.0, 1.0), "boss_eater": ("si_boss_dune_worm", 100, 1.5, 1.15), "boss_blossom": ("cs_boss_rootmother", 330, 1.1, 1.15), "boss_mole": ("kw_pale_mole", 20, 1.3, .7), "boss_puddle": ("elemental_water", 170, .9, 1.1),
    "newt": ("rr_salamander", 200, .9, 1.1), "cabbage": ("hb_root_lasher", 100, 1.1, 1.1), "boss_seed": ("md_dreamt_treant", 90, 1.1, 1.05), "boss_star": ("cs_moss_golem", 48, 1.3, 1.1), "crown_guard": ("cs_grove_treant", 330, .8, 1.1), "petal": ("cs_goldleaf_sprite", 335, .9, 1.15),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for n, make in PROPS.items():
        make().save(OUT / f"ud_{n}.png")
    for n, (src, hue, sat, val) in CREATURES.items():
        recolor(Image.open(ROOT / C / f"{src}.png").convert("RGBA"), hue, sat, val).save(ROOT / C / f"ud_{n}.png")
    from tools.petrified_art import JET
    turn(Image.open(ROOT / C / "ps_forsaken_fisherwoman.png").convert("RGBA"), JET, .06, .8).save(ROOT / C / "ud_shadow.png")
    for n, (src, hue, val) in {"well": ("fe_sinking_tree", 30, 1.05), "arch": ("cs_root_arch", 28, .95), "larder": ("wt_knot_hole", 30, 1.0), "pond": ("wt_bark_pool", None, 1.0)}.items():
        (recolor(pic(src), hue, 1.0, val) if hue else pic(src)).save(ROOT / f"assets/tiles/cave_entrances/ent_ud_{n}.png")
    (OUT.parent / "ground").mkdir(exist_ok=True)                            # what the blossom's made of: silk, with veins in it
    from tools.petrified_art import ground
    ground("cl_golden_meadow", "sk_crown_bark", ((176, 60, 116), (240, 140, 186), (255, 232, 240)), .5, 1.0).save(OUT.parent / "ground" / "ud_petal.png")
    print(len(PROPS), "props,", len(CREATURES), "creatures")


if __name__ == "__main__":
    main()
