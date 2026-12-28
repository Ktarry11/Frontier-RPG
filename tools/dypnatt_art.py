"""Dypnatt's creatures, its hanging trees, its umbrellas and its coffins, made out of pictures we've already got (docs/dypnatt_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/dypnatt_art.py
"""
import glob

from PIL import Image

from tools.haugland_art import A, made, turn

#: shadow, middle, light
DUSK, ROOT, BONE, TEAL, CLOUD, STRAW, IRON, CHINA = ((16, 20, 46), (86, 96, 150), (214, 222, 250)), ((34, 24, 18), (122, 96, 72), (232, 212, 184)), ((70, 60, 54), (200, 188, 166), (255, 250, 238)), ((8, 40, 48), (64, 158, 160), (220, 252, 246)), ((70, 86, 120), (190, 204, 228), (255, 255, 255)), ((60, 44, 18), (206, 176, 104), (255, 246, 208)), ((20, 20, 24), (88, 90, 100), (214, 218, 228)), ((40, 60, 130), (206, 214, 236), (255, 255, 255))
ROWS = {
    "th_ceiling_bat": ("th_blue_bat", DUSK, .25, 1.12, True), "th_root_spider": ("wt_canopy_spider", ROOT, .30, 1.05, True), "th_net_moth": ("th_snow_moth", STRAW, .20, 1.05, True), "th_updraft": ("uf_gale_wisp", TEAL, .20, 1.12, True), "th_slag_drop": ("sg_slag_crawler", IRON, .55, 1.0, False), "th_sand_missed": ("th_chip_whirl", BONE, .30, 1.05, True), "th_upside_goat": ("ar_goat", ROOT, .20, 1.05, True),
    "th_rare_ornament": ("th_boss_horncup", CHINA, .15, 1.10, True), "th_rare_yourstone": ("golem_stone_2", DUSK, .20, 1.10, True), "th_rare_moonmoth": ("ud_rare_moth", CLOUD, .20, 1.10, True),
    # Under the Dropped Stitch
    "th_loose_thread": ("th_wall_root", STRAW, .10, 1.12, False), "th_unpicker_kin": ("cc_loom_spider", DUSK, .30, 1.08, True), "th_unclaimed": ("th_loose_buckler", IRON, .30, 1.05, True), "th_belowdraft": ("um_bottled_storm", DUSK, .20, 1.10, True),
    "th_boss_letgo": ("pt_boss_anchor", IRON, .30, 1.08, True), "th_boss_skycow": ("th_rare_ox", CLOUD, .30, 1.05, True), "th_boss_stillfalling": ("um_tolling_bell", STRAW, .30, 1.05, True), "th_boss_caughtcloud": ("sk_cloud_elemental", CLOUD, .35, 1.05, True), "th_boss_unpicker": ("spider_broodmother_2", DUSK, .35, 1.12, True), "th_boss_longdown": ("sk_hollow_storm", DUSK, .15, 1.12, True),
    # the caves
    "th_pallbearer": ("kh_ancestral_spirit", DUSK, .15, 1.05, True), "th_boss_kingbed": ("th_boss_nobody", STRAW, .30, 1.08, True), "th_root_grub": ("th_cabbage_grub", ROOT, .20, 1.10, True), "th_boss_updownbat": ("dw_fused_bat", ROOT, .20, 1.10, True),
}


def _open(name):
    im = Image.open(glob.glob(f"assets/**/{name}.png", recursive=True)[0]).convert("RGBA")
    return im.crop(im.getbbox())


def _tint(im, stone, keep, gain):
    out = turn(im, stone, keep, gain)
    return out if isinstance(out, Image.Image) else Image.fromarray(out)


def main():
    for out, row in ROWS.items():
        im = made(*row)
        if out == "th_upside_goat":        # it's quite happy
            im = im.transpose(Image.FLIP_TOP_BOTTOM)
        im.save(A + out + ".png")
    # a tree that's growing the other way, and its roots are in the ceiling
    _tint(_open("th_wind_pine"), TEAL, .35, 1.0).transpose(Image.FLIP_TOP_BOTTOM).save("assets/props/dyp_hanging_tree.png")
    _tint(_open("uc_coffin_stack"), BONE, .25, .95).save("assets/props/dyp_coffin.png")
    # an umbrella: it's the lid of a big mushroom, in quarter-inch plate
    _tint(_open("fe_giant_mushrooms"), IRON, .10, 1.05).save("assets/props/dyp_umbrella.png")


if __name__ == "__main__":
    main()
