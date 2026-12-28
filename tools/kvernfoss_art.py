"""Kvernfoss's creatures, its mills and its falling water, made out of pictures we've already got (docs/kvernfoss_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/kvernfoss_art.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

from tools.petrified_art import turn

A = "assets/creatures/"
#: shadow, middle, light
FOAM, WOOD, FLOUR, PINK, GRANITE, MOSS, UMBER, IRON = (((20, 58, 92), (118, 182, 214), (246, 254, 255)), ((40, 24, 14), (142, 98, 58), (246, 214, 160)), ((104, 88, 70), (222, 210, 190), (255, 253, 246)), ((66, 14, 26), (212, 104, 112), (255, 224, 216)),
                                                       ((26, 28, 34), (118, 122, 130), (232, 236, 240)), ((16, 34, 18), (92, 128, 66), (222, 240, 170)), ((24, 14, 10), (106, 70, 46), (230, 196, 152)), ((16, 18, 24), (92, 98, 112), (214, 222, 236)))
ROWS = {
    # name: (made from, stone, how much of its own color it keeps, light, mirrored)
    "th_weir_heron": ("ps_reed_heron", IRON, .30, 1.10, True), "th_spray_toad": ("cs_glow_toad", MOSS, .35, 1.10, True), "th_race_otter": ("th_silver_otter", UMBER, .10, 1.10, True), "th_pit_crab": ("kw_barrel_crab", WOOD, .20, 1.05, False), "th_loose_water": ("elemental_water", FOAM, .30, 1.05, True),
    "th_flour_man": ("ol_salt_golem", FLOUR, .05, 1.05, True), "th_flour_moth": ("kw_soot_moth", FLOUR, .12, 1.10, True), "th_warm_eel": ("bn_eel", PINK, .25, 1.08, True), "th_blind_crayfish": ("md_pale_crayfish", FLOUR, .30, 1.05, True),
    "th_lost_word": ("cs_downward_wisp", FOAM, .35, 1.10, True), "th_rare_heron": ("dn_rare_heron", IRON, .25, 1.12, True), "th_rare_pike": ("md_boss_fish", MOSS, .25, 1.12, True), "th_rare_tenthmill": ("rl_gilded_golem", WOOD, .30, 1.06, True),
    "th_boss_pit_eel": ("ps_bog_eel", PINK, .35, 1.10, True), "th_boss_damsel": ("kw_dipping_mother", WOOD, .25, 1.10, True), "th_boss_spurwheel": ("dm_arcane_aberration", WOOD, .28, 1.12, False), "th_boss_flourdust": ("ar_rare_dust", FLOUR, .08, 1.12, True), "th_boss_runner": ("ms_boss_grindstone", GRANITE, .18, 1.08, True),
    "th_boss_quern": ("cs_rune_golem", FLOUR, .30, 1.06, True), "th_boss_unheard": ("cw_folly_wisp", FOAM, .30, 1.10, True), "th_boss_dogotter": ("th_silver_otter", IRON, .10, .86, False),
}


def falling(n=512, seed=7):
    """A ground of falling water: long white threads, and blue where it's thin. It tiles."""
    rng = np.random.default_rng(seed)
    a = sum(w * ndi.gaussian_filter(rng.standard_normal((n, n)), (sy, sx), mode="wrap") / s for sy, sx, w, s in ((60, 2.2, 1.0, .026), (90, 6, 1.0, .013), (26, 1.1, .6, .055)))
    a = (a - a.min()) / (a.max() - a.min())
    a = np.clip((a - .28) / .46, 0, 1)[..., None]
    lo, mid, hi = (np.array(c, np.float32) for c in ((54, 116, 158), (150, 204, 226), (250, 254, 255)))
    return Image.fromarray(np.where(a < .5, lo + (mid - lo) * a * 2, mid + (hi - mid) * (a * 2 - 1)).astype(np.uint8))


if __name__ == "__main__":
    for out, (src, stone, keep, gain, flip) in ROWS.items():
        im = turn(Image.open(A + src + ".png"), stone, keep, gain)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        (im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im).save(A + out + ".png")
    from tools import caverns_kit as K
    cog = turn(Image.open(K.where("sk_giant_gear") + "sk_giant_gear.png").convert("RGBA"), WOOD, .25, 1.10)
    (cog if isinstance(cog, Image.Image) else Image.fromarray(cog)).save(A + "th_slipped_cog.png")
    falling().save("assets/tiles/thunvald/th_falling_water.png")
    mill = Image.open(K.where("th_watermill") + "th_watermill.png").convert("RGBA")
    mill.transpose(Image.FLIP_LEFT_RIGHT).save("assets/props/th_watermill_b.png")
    red = np.asarray(mill, np.float32).copy()
    blue = (red[..., 2] > red[..., 0] + 24) & (red[..., 2] > 90)                    # the water, and the banner: both of them have gone pink
    lum = red[..., :3].mean(axis=2, keepdims=True)
    red[..., :3] = np.where(blue[..., None], lum * np.array((1.30, .62, .62), np.float32), red[..., :3] * np.array((.86, .80, .82), np.float32))
    Image.fromarray(np.clip(red, 0, 255).astype(np.uint8)).save("assets/tiles/cave_entrances/ent_th_ninth_mill.png")
