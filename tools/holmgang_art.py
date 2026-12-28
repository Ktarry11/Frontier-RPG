"""Holmgang's creatures, made out of pictures we've already got (docs/holmgang_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/holmgang_art.py
"""
import glob
import math

from PIL import Image

from tools.haugland_art import A, BRONZE, PEWTER, made, pile

#: shadow, middle, light
LAKE, STEEL, BLOOD, OAK, SNOW, WEED, INK = ((18, 44, 70), (104, 160, 190), (240, 252, 255)), ((26, 32, 44), (122, 136, 156), (238, 244, 252)), ((36, 8, 10), (148, 50, 44), (250, 206, 186)), ((34, 22, 12), (138, 98, 58), (244, 214, 164)), ((62, 72, 92), (196, 206, 220), (255, 255, 255)), ((18, 30, 24), (84, 116, 92), (212, 232, 200)), ((14, 16, 34), (66, 76, 122), (206, 216, 250))
ROWS = {
    # outside: Kyle's own otter and eagle are used as he drew them
    "th_ring_crab": ("cs_glasswater_crab", SNOW, .35, 1.0, True), "th_lake_mist": ("cs_mist_prowler", LAKE, .15, 1.05, True), "th_duel_sworn": ("th_shieldmaiden", BRONZE, .60, 1.0, True), "th_hired_second": ("th_gate_guard", OAK, .50, 1.0, True), "th_reflection": ("cv_glass_man", LAKE, .25, 1.05, True), "th_ring_goat": ("er_ringgoat", OAK, .35, 1.05, True),
    "th_rare_umpire": ("um_heron_of_seven_necks", SNOW, .30, 1.0, True), "th_rare_goat": ("sk_sky_goat", BLOOD, .45, .98, True), "th_rare_shoal": ("sun_glassfin_shoal", STEEL, .25, 1.10, True),
    # under the lake
    "th_loser": ("th_berserker", STEEL, .45, .98, True), "th_old_second": ("sf_rimebound_shieldbearer", BRONZE, .15, 1.0, True), "th_lakebed_crab": ("kelp_kelp_crab", WEED, .40, 1.05, True),
    "th_boss_brynja": ("th_shieldmaiden", BLOOD, .55, 1.05, False), "th_boss_hrolf": ("th_boss_high_king", PEWTER, .55, 1.0, True), "th_boss_lake": ("db_the_standing_wave", LAKE, .35, 1.08, True),
    # the caves
    "th_said_thing": ("cs_mirror_shade", INK, .30, 1.05, True), "th_boss_oath": ("th_boss_nobody", INK, .20, 1.15, True), "th_loose_buckler": ("si_shieldhead", OAK, .25, 1.10, True), "th_boss_shield": ("si_shieldhead", BRONZE, .15, 1.20, False),
}


def blade(stone, tilt, h, keep=.4):
    im = Image.open(glob.glob("assets/**/sk_giant_sword.png", recursive=True)[0]).convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.resize((max(1, im.width * h // im.height), h), Image.LANCZOS)
    return im.rotate(tilt, expand=True, resample=Image.BICUBIC)


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # one sword, and nobody's holding it
    im = Image.new("RGBA", (300, 420))
    s = blade(STEEL, 14, 380)
    im.alpha_composite(s, ((300 - s.width) // 2, max(0, (420 - s.height) // 2)))
    im.save(A + "th_loose_sword.png")
    # and all of them
    out = Image.new("RGBA", (512, 512))
    core = made("cs_mirror_shade", STEEL, .35, 1.05)
    core = core.crop(core.getbbox())
    core = core.resize((300, core.height * 300 // core.width), Image.LANCZOS)
    ring = [(k, k * math.tau / 11) for k in range(11)]
    for k, a in ring[::2] + ring[1::2]:
        b = blade(STEEL, math.degrees(-a) - 90, 200 + 26 * (k % 3))
        x, y = 256 + math.cos(a) * 150, 250 + math.sin(a) * 140
        out.alpha_composite(b, (max(0, min(511 - b.width, int(x - b.width / 2))), max(0, min(511 - b.height, int(y - b.height / 2)))))
    out.alpha_composite(core, (106, 250 - core.height // 2))
    out.save(A + "th_boss_swords.png")
    # two brothers-in-arms, back to back, and they've been at it for a hundred and ten years
    pile([(made("th_gate_guard", LAKE, .45, 1.0), 160, 508, 480, True), (made("th_berserker", BLOOD, .50, 1.0), 350, 508, 480, False)], (512, 512)).save(A + "th_boss_ivar.png")


if __name__ == "__main__":
    main()
