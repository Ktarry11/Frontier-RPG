"""Stenmel's creatures, made out of pictures we've already got (docs/stenmel_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/stenmel_art.py
"""
import glob
import math

from PIL import Image

from tools.haugland_art import A, made
from tools.petrified_art import turn

#: shadow, middle, light
MARBLE, BONE, CHALK, ROSE, SLATE, PLASTER = ((74, 78, 96), (206, 204, 206), (255, 255, 252)), ((70, 54, 40), (206, 186, 156), (255, 250, 236)), ((96, 96, 108), (220, 218, 214), (255, 255, 255)), ((78, 50, 56), (212, 176, 170), (255, 244, 238)), ((34, 38, 52), (138, 144, 160), (240, 244, 252)), ((88, 78, 70), (222, 212, 198), (255, 254, 248))
ROWS = {
    # outside
    "th_marble_scorpion": ("un_scorpion", MARBLE, .08, 1.05, True), "th_bleached_jackal": ("cs_rift_jackal", BONE, .12, 1.05, True), "th_chalk_vulture": ("ar_vulture", CHALK, .15, 1.0, True), "th_chip_whirl": ("sc_heap_dust_devil", PLASTER, .06, 1.08, True), "th_stray_camel": ("si_camel", BONE, .35, 1.10, True),
    "th_nameless": ("cw_founder_statue", MARBLE, .10, 1.0, True), "th_unfinished": ("hz_mar_boss_weeping_stone", CHALK, .06, 1.05, True), "th_rare_whitestag": ("th_pale_stag", CHALK, .35, 1.05, True), "th_rare_plinthworm": ("si_boss_dune_worm", MARBLE, .10, 1.0, True), "th_rare_feethound": ("cw_marble_hound", SLATE, .20, 1.05, True),
    # the head
    "th_plaster_cast": ("golem_stone_3", PLASTER, .06, 1.05, True), "th_kings_thought": ("kh_ancestral_spirit", ROSE, .15, 1.10, True), "th_loose_mason": ("th_miner", PLASTER, .35, 1.0, True), "th_boss_doorhand": ("un_boss_hand", MARBLE, .06, 1.05, True), "th_boss_wheel": ("ms_boss_grindstone", SLATE, .25, 1.05, True),
    "th_boss_foreman": ("dn_stone_boss", PLASTER, .10, 1.08, True), "th_boss_opinion": ("kh_waking_guardian", ROSE, .25, 1.05, True), "th_boss_flattered": ("th_boss_chain_master", MARBLE, .08, 1.05, False),
    # the caves
    "th_dune_husk": ("um_sand_held_knight", BONE, .20, 1.05, True), "th_boss_wind": ("um_sand_held_knight", CHALK, .10, 1.05, False), "th_reject_chip": ("sc_rare_falling_stone", MARBLE, .06, 1.05, True), "th_boss_block": ("golem_stone_4", MARBLE, .10, 1.10, False),
}


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    # the first of her, and everybody else's face
    out = Image.new("RGBA", (512, 512))
    mask = Image.open(glob.glob("assets/**/th_stone_face.png", recursive=True)[0]).convert("RGBA")
    mask = turn(mask.crop(mask.getbbox()), MARBLE, .06, 1.15)
    mask = mask if isinstance(mask, Image.Image) else Image.fromarray(mask)
    her = made("hz_mar_boss_weeping_stone", CHALK, .06, 1.10, False)
    her = her.crop(her.getbbox())
    for k in range(9):
        a = math.pi * (1.02 + .97 * k / 8)
        h = (92, 74, 84)[k % 3]
        m = mask.resize((mask.width * h // mask.height, h), Image.LANCZOS)
        m = m.transpose(Image.FLIP_LEFT_RIGHT) if k % 2 else m
        m = m.rotate(math.degrees(-a) - 90, expand=True, resample=Image.BICUBIC)
        x, y = 256 + math.cos(a) * 196, 236 + math.sin(a) * 176
        out.alpha_composite(m, (max(0, min(511 - m.width, int(x - m.width / 2))), max(0, min(511 - m.height, int(y - m.height / 2)))))
    her = her.resize((her.width * 440 // her.height, 440), Image.LANCZOS)
    out.alpha_composite(her, (256 - her.width // 2, 66))
    out.save(A + "th_boss_firsther.png")


if __name__ == "__main__":
    main()
