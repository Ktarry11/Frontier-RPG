"""Regndal's creatures, and the green door of the Rain-Wives' Hall, made out of pictures we've already got (docs/regndal_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/regndal_art.py
"""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

from tools.haugland_art import A, BONE, EARTH, GRAVE, MOSS, made, pile

#: shadow, middle, light
LEAF, WET, ORCHID, BARK, SKY, RUST, CREAM = ((12, 30, 12), (70, 126, 58), (206, 236, 150)), ((10, 34, 40), (62, 130, 132), (214, 250, 240)), ((44, 14, 48), (176, 92, 168), (255, 226, 244)), ((24, 16, 12), (104, 82, 58), (216, 200, 160)), ((24, 48, 84), (116, 172, 214), (246, 253, 255)), ((34, 14, 8), (148, 74, 40), (240, 196, 150)), ((60, 44, 40), (206, 184, 168), (255, 250, 240))
ROWS = {
    # outside: Kyle's own croc, cat, frog and bird are used as he drew them
    "th_strangler": ("vine_strangler_2", LEAF, .35, 1.05, True), "th_up_rain": ("th_loose_water", SKY, .10, 1.08, True), "th_rain_caller": ("th_seer", WET, .35, 1.0, True), "th_bough_ape": ("cs_goldback_ape", BARK, .25, 1.05, True),
    "th_rare_hill": ("ud_rare_tortoise", EARTH, .55, .95, True), "th_rare_mosscat": ("th_moss_cat", LEAF, .30, .92, True), "th_rare_fig": ("cs_mossback_elder", RUST, .35, 1.0, True),
    # the hall
    "th_choir_frog": ("th_puff_frog", LEAF, .30, 1.05, True), "th_drip": ("cs_water_wisp", WET, .20, 1.05, True), "th_wall_root": ("mar_constrictor_vine", BARK, .35, 1.0, True), "th_hall_sister": ("th_seer", GRAVE, .20, 1.05, False),
    "th_boss_doorcroc": ("th_fern_croc", BARK, .35, .88, True), "th_boss_orchid": ("cs_bloom_horror", ORCHID, .20, 1.05, False), "th_boss_bass": ("cs_bloated_toad", MOSS, .45, 1.0, True),
    # the caves
    "th_still_rain": ("cs_water_wisp", SKY, .10, 1.10, False), "th_boss_halfway": ("sun_drowning_hand", SKY, .15, 1.10, True), "th_ladder_frog": ("th_puff_frog", RUST, .25, 1.05, False), "th_boss_thrower": ("cs_goldback_ape", CREAM, .15, 1.0, False),
}

THROWN = [("th_giant_cart", 130, 120, 120, 24), ("sc_shield_bench", 380, 130, 100, -28), ("sc_barrel_rack", 256, 70, 90, 170), ("th_great_anchor", 330, 250, 130, 40), ("sc_loom", 190, 240, 110, -20), ("sc_silver_chest", 270, 330, 80, 15), ("th_shield_rack", 90, 215, 90, -60), ("sc_carved_post", 420, 225, 130, 65), ("th_barrel_and_mug", 215, 410, 70, -30), ("sc_long_table", 260, 170, 80, -14)]


def door():
    """The same door as the capital's, and nobody's shut it for eight hundred years, and it's rained."""
    im = Image.open("assets/buildings/sc_great_doorway.png").convert("RGBA")
    a = np.asarray(im, np.float32).copy()
    h, w = a.shape[:2]
    lum = a[..., :3].mean(axis=2, keepdims=True)
    fire = ((a[..., 0] > a[..., 2] + 70) & (a[..., 0] > 150))[..., None]
    body = lum * np.array((.86, 1.0, .82), np.float32) * .92
    a[..., :3] = np.where(fire, lum * np.array((.42, .74, .66), np.float32), body * .72 + a[..., :3] * .28)
    # moss, on whatever looks up
    rng = np.random.default_rng(77)
    patch = ndi.gaussian_filter(rng.random((h, w)), 9)
    patch = (patch - patch.min()) / np.ptp(patch)
    light = ndi.gaussian_filter(lum[..., 0], 2)
    up = np.clip(ndi.sobel(light, axis=0) * -0.03, 0, 1)
    k = np.clip((patch - .46) * 5, 0, 1) * np.clip(.35 + up, 0, .9)
    k = k[..., None] * (a[..., 3:] > 40)
    a[..., :3] = a[..., :3] * (1 - k) + (lum * .9 + 22) * np.array((.66, 1.02, .36), np.float32) * k
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    vine = Image.open("assets/tiles/stranglethorn/props/stv_moss_curtain.png").convert("RGBA")
    vine = vine.crop(vine.getbbox())
    for x, y, vw in ((86, 18, 92), (232, 10, 104), (10, 60, 60), (338, 64, 62)):
        v = vine.resize((vw, vine.height * vw // vine.width), Image.LANCZOS)
        out.alpha_composite(v, (x, y))
    out.save("assets/tiles/cave_entrances/ent_th_rain_hall.png")


if __name__ == "__main__":
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # Ragnfrid: she's in her own colors, and the rain gets up behind her
    pile([(made("sun_drowning_hand", SKY, .30, 1.05), 256, 500, 470, False), (made("th_seer", WET, .85, 1.0), 256, 508, 450, True)], (512, 512)).save(A + "th_boss_ragnfrid.png")
    # everything that anybody ever threw away, going round
    P_, B_ = "assets/props/", "assets/buildings/"
    wind = made("sc_heap_dust_devil", SKY, .10, 1.10)
    wind = wind.crop(wind.getbbox()).resize((500, 500), Image.LANCZOS)
    out = Image.new("RGBA", (512, 512))
    out.alpha_composite(wind, (6, 8))
    import glob
    for name, x, y, h, tilt in THROWN:
        im = Image.open((glob.glob(f"assets/**/{name}.png", recursive=True))[0]).convert("RGBA")
        im = im.crop(im.getbbox())
        im = im.resize((max(1, im.width * h // im.height), h), Image.LANCZOS).rotate(tilt, expand=True, resample=Image.BICUBIC)
        out.alpha_composite(im, (max(0, min(511 - im.width, x - im.width // 2)), max(0, min(511 - im.height, y - im.height // 2))))
    front = np.asarray(wind).copy()
    front[..., 3] = (front[..., 3] * .30).astype(np.uint8)
    out.alpha_composite(Image.fromarray(front), (6, 8))
    out.save(A + "th_boss_thrown.png")
    door()
