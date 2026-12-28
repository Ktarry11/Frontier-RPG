"""Haugland's creatures, and the door that goes in the side of a mound, made out of pictures we've already got (docs/haugland_brief.md, 27 Dec 2026).

    PYTHONPATH=. python3 tools/haugland_art.py
"""
import numpy as np
from PIL import Image, ImageDraw

from tools.petrified_art import turn

A = "assets/creatures/"
#: shadow, middle, light
BONE, MOSS, BRONZE, GRAVE, EARTH, PEWTER, FLEECE, GOLD = (((48, 38, 28), (178, 158, 120), (250, 242, 214)), ((20, 32, 20), (100, 120, 82), (222, 232, 180)), ((38, 26, 14), (146, 112, 60), (246, 220, 150)), ((22, 54, 52), (120, 178, 160), (236, 255, 240)),
                                                          ((28, 18, 12), (112, 80, 54), (230, 204, 164)), ((22, 24, 30), (104, 106, 114), (226, 228, 232)), ((70, 58, 44), (196, 180, 150), (255, 250, 234)), ((66, 40, 8), (206, 152, 44), (255, 240, 170)))
ROWS = {
    "th_down_ram": ("tf_cloudwool_ram", FLEECE, .20, 1.0, True), "th_barrow_badger": ("kw_crust_badger", PEWTER, .10, 1.05, True), "th_mound_owl": ("ud_burrow_owl", BONE, .30, 1.05, True), "th_grass_adder": ("serpent_1", BRONZE, .15, 1.05, True), "th_thane": ("sf_frostbound_kharad", MOSS, .10, 1.0, True),
    "th_grave_candle": ("ps_mere_wisp", GOLD, .20, 1.10, True), "th_kerbstone": ("golem_stone_2", MOSS, .20, 1.05, True), "th_rare_warhorse": ("pl_skeletal_warhorse", BONE, .25, 1.05, True), "th_rare_unshorn": ("tf_rime_ram", FLEECE, .05, 1.05, False), "th_rare_bearer": ("sf_rare_kneeling_king", PEWTER, .15, 1.0, True),
    "th_hired_vote": ("skeleton_warrior_1", BONE, .25, 1.08, True), "th_old_guard": ("kh_stonewarden", BRONZE, .15, .95, True), "th_loose_hand": ("sr_boss_stone_hand", BONE, .12, 1.08, True), "th_dead_harper": ("th_skald", GRAVE, .15, 1.10, True),
    "th_boss_doorkeeper": ("kh_waking_guardian", MOSS, .20, 1.0, True), "th_boss_goldworm": ("wd_hoardkeeper_rimescale", GOLD, .25, 1.0, True), "th_boss_teller": ("kw_candle_king", GRAVE, .15, 1.05, True), "th_boss_ropes": ("rd_link_bat", EARTH, .20, 1.05, True), "th_coffin_bat": ("th_blue_bat", EARTH, .20, 1.05, False),
}


def made(src, stone, keep, gain, flip=False):
    im = turn(Image.open(A + src + ".png").convert("RGBA"), stone, keep, gain)
    im = im if isinstance(im, Image.Image) else Image.fromarray(im)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


def pile(parts, size):
    """[(picture, x, foot, height, mirrored)], back to front"""
    out = Image.new("RGBA", size)
    for im, x, foot, h, flip in parts:
        im = im.crop(im.getbbox())
        im = im.resize((max(1, im.width * h // im.height), h), Image.LANCZOS)
        im = im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
        out.alpha_composite(im, (max(0, x - im.width // 2), max(0, foot - h)))
    return out


if __name__ == "__main__":
    for out, (src, stone, keep, gain, flip) in ROWS.items():
        made(src, stone, keep, gain, flip).save(A + out + ".png")
    # two kings, and there's only the one bed
    a, b = made("kh_ancestral_spirit", GRAVE, .10, 1.05), made("kh_ancestral_spirit", GOLD, .10, 1.0)
    pile([(b, 330, 500, 470, True), (a, 170, 508, 480, False)], (512, 512)).save(A + "th_boss_twokings.png")
    # a show of hands
    h1, h2, h3 = made("sr_boss_stone_hand", BONE, .12, 1.05), made("sr_boss_stone_hand", MOSS, .12, 1.0), made("un_boss_hand", EARTH, .12, 1.05)
    up = [im.rotate(180, expand=True) for im in (h1, h2, h3)]
    pile([(up[1], 256, 270, 230, False), (up[2], 120, 330, 220, True), (up[0], 392, 330, 220, False), (up[0], 200, 400, 210, True), (up[1], 318, 410, 210, True), (h1, 110, 505, 190, False), (h2, 402, 505, 190, True), (h3, 256, 510, 210, False)], (512, 512)).save(A + "th_boss_hands.png")
    # the badger with the crown on
    bad = made("kw_crust_badger", PEWTER, .12, .92, True)
    w, h = bad.size
    d = Image.new("RGBA", (256, 160))
    p = ImageDraw.Draw(d)
    crown = [(20, 140), (8, 40), (62, 88), (88, 16), (128, 78), (168, 16), (194, 88), (248, 40), (236, 140)]
    p.polygon(crown, fill=(214, 160, 48, 255), outline=(52, 30, 10, 255), width=9)
    p.rectangle((20, 118, 236, 146), fill=(178, 122, 30, 255), outline=(52, 30, 10, 255), width=7)
    for x, c in ((58, (110, 170, 255)), (128, (220, 60, 60)), (198, (110, 170, 255))):
        p.ellipse((x - 11, 120, x + 11, 142), fill=c + (255,), outline=(52, 30, 10, 255), width=4)
    box = bad.getbbox()
    cw = int(w * .24)
    d = d.resize((cw, cw * 160 // 256), Image.LANCZOS).rotate(-12, expand=True, resample=Image.BICUBIC)
    out = Image.new("RGBA", (w, h + d.height // 2))
    out.alpha_composite(bad, (0, d.height // 2))
    out.alpha_composite(d, (int(w * .665), box[1] + int(h * .19)))
    out.save(A + "th_boss_crownbadger.png")
    # the door in the side of a mound: the same green as the hill it's in
    door = np.asarray(Image.open("assets/tiles/plaguelands_secrets/props/ps_barrow_mound.png").convert("RGBA"), np.float32).copy()
    grass = (door[..., 0] > door[..., 2] + 26)[..., None]
    lum = door[..., :3].mean(axis=2, keepdims=True)
    door[..., :3] = np.where(grass, lum * np.array((1.02, 1.22, .62), np.float32), door[..., :3])
    Image.fromarray(np.clip(door, 0, 255).astype(np.uint8)).save("assets/props/th_mound_door.png")
    big = np.asarray(Image.open("assets/tiles/cave_entrances/ent_burial_barrow.png").convert("RGBA"), np.float32).copy()
    grass = (big[..., 0] > big[..., 2] + 40)[..., None]
    lum = big[..., :3].mean(axis=2, keepdims=True)
    big[..., :3] = np.where(grass, lum * np.array((1.02, 1.20, .60), np.float32), big[..., :3])
    Image.fromarray(np.clip(big, 0, 255).astype(np.uint8)).save("assets/tiles/cave_entrances/ent_th_long_barrow.png")
