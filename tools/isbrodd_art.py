"""Isbrodd's creatures, and the door of the Last Hut, made out of pictures we've already got (docs/isbrodd_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/isbrodd_art.py
"""
import numpy as np
from PIL import Image

from tools.haugland_art import A, made

#: shadow, middle, light
SNOW, SLATE, GOLD, ICE, CLOVER, BROWN, SKY, IRON = ((44, 60, 90), (176, 194, 218), (252, 254, 255)), ((22, 28, 40), (92, 106, 128), (220, 228, 240)), ((58, 34, 10), (206, 158, 66), (255, 242, 196)), ((16, 60, 92), (110, 190, 224), (240, 252, 255)), ((40, 34, 18), (152, 130, 84), (246, 236, 206)), ((36, 22, 14), (130, 92, 62), (240, 214, 180)), ((20, 50, 110), (110, 170, 236), (250, 252, 255)), ((16, 16, 20), (76, 76, 86), (206, 206, 216))
ROWS = {
    "th_ledge_goat": ("tf_cloudwool_ram", CLOVER, .25, 1.06, True), "th_cornice_cat": ("sf_snowdrift_lynx", SLATE, .25, 1.10, True), "th_alp_badger": ("th_barrow_badger", GOLD, .30, 1.05, True), "th_rope_crow": ("th_ragged_raven", IRON, .30, 1.10, True), "th_small_avalanche": ("st_pumice_golem", SNOW, .10, 1.08, True), "th_view_keeper": ("th_gate_guard", SLATE, .45, 1.02, True), "th_alp_bee": ("kw_wax_bee", GOLD, .35, 1.08, True),
    "th_rare_ledgegoat": ("er_ringgoat", SNOW, .20, 1.10, True), "th_rare_snowman": ("wd_matriarch_icemaw", SNOW, .10, 1.10, True), "th_rare_beloweagle": ("th_sea_eagle", GOLD, .20, 1.10, True),
    # the Last Hut
    "th_hut_warden": ("th_gate_guard", BROWN, .45, 1.0, False), "th_twice_guest": ("kh_ancestral_spirit", SNOW, .15, 1.06, True), "th_stove_smoke": ("th_boss_smoke", SLATE, .15, 1.05, True), "th_loose_rope": ("th_wall_root", CLOVER, .10, 1.10, True),
    "th_boss_otherend": ("th_wall_root", BROWN, .15, 1.05, False), "th_boss_stove": ("th_boss_forge_mother", IRON, .30, 1.0, True), "th_boss_lastguest": ("wd_high_chieftain_snowmaw", BROWN, .25, 1.05, True), "th_boss_avalanche": ("mountain_giant_granite", SNOW, .10, 1.08, True), "th_boss_warden": ("th_high_keeper", SLATE, .50, 1.05, True), "th_boss_view": ("hb_firstborn_ember", SKY, .05, 1.12, True),
    # the caves
    "th_icicle": ("th_rare_icicle", ICE, .25, 1.05, True), "th_boss_echo": ("th_boss_north_light", ICE, .20, 1.08, True), "th_nestling": ("cs_stormcrest_gull", SNOW, .25, 1.08, True), "th_boss_bighen": ("cs_storm_roc", SNOW, .20, 1.08, False),
}


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # the Last Hut: the longhouse, up to its windows in snow
    im = Image.open("assets/buildings/th_longhouse.png").convert("RGBA")
    a = np.asarray(im.crop(im.getbbox())).astype(np.float32)
    h, w = a.shape[:2]
    lum = a[..., :3].mean(2, keepdims=True)
    up = np.zeros((h, w), bool)
    solid = a[..., 3] > 40
    for d in range(1, 15):        # whatever's got nothing over it gets snow on it
        up[d:] |= solid[d:] & ~solid[:-d]
    rows = np.arange(h)[:, None] / h
    turf = np.clip((a[..., 1] - a[..., 2] - 26) / 30, 0, 1) * (a[..., 1] > a[..., 0] * .86) * (rows < .62) * .88
    k = np.clip(np.maximum(np.where(up, .92, 0), turf) + np.clip((rows - .86) * 9, 0, .95) * solid, 0, .95)[..., None]
    a[..., :3] = a[..., :3] * (1 - k) + (np.clip(lum * .35 + 170, 0, 255) * np.array([.96, .99, 1.04])) * k
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save("assets/tiles/cave_entrances/ent_isb_last_hut.png")


if __name__ == "__main__":
    main()
