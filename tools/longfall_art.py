"""Longfall's creatures, the things that a fight puts up, and the raid's landmarks, made out of pictures we've already got (30 Dec 2026).

    PYTHONPATH=.:tools python3 tools/longfall_art.py

The four bosses are Kyle's own (assets/creatures/t2_boss_*), and it never writes over one.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from tools.haugland_art import A, made, pile
from tools.himmelhval_art import OUT, _fit, _glow, _outline, _prop
from tools.three_nights_art import _arr, _img

TEAL, BRINE = ((8, 26, 36), (54, 122, 130), (206, 246, 236)), ((14, 18, 40), (74, 92, 146), (214, 228, 250))
RUSTY, PALE = ((30, 18, 18), (134, 92, 72), (240, 214, 180)), ((20, 34, 44), (124, 160, 168), (240, 252, 250))
DEEP, PLUM = ((6, 8, 22), (42, 50, 96), (170, 190, 240)), ((20, 8, 34), (110, 62, 146), (240, 210, 250))
ROWS = {
    "lf_hermit": ("cv_boat_hermit", BRINE, .55, .98, True), "lf_gunner": ("skeleton_marksman", TEAL, .30, 1.04, False), "lf_gulper": ("abyss_gulper_eel", PLUM, .45, 1.04, True), "lf_deckhand": ("drowned_sailor_3", TEAL, .45, 1.0, True),
    "lf_voice": ("md_drowned_novice", PALE, .20, 1.10, True), "lf_understudy": ("sun_siren_low", TEAL, .45, 1.0, True), "lf_undertow": ("th_loose_water", DEEP, .30, 1.0, True), "lf_huscarl": ("th_feast_guest", TEAL, .22, .98, True),
    "lf_stolen": ("th_lost_word", TEAL, .10, 1.10, False),
}


def kitchen_light():
    """A small one of Moragh's, with the same warm light that she's got."""
    im = made("lev_abyssal_angler", DEEP, .55, 1.0, True)
    a = _arr(im)
    lit = ((a[..., 2] > 170) & (a[..., :3].mean(axis=2) > 150))[..., None]
    lum = a[..., :3].mean(axis=2, keepdims=True)
    a[..., :3] = np.where(lit, lum * np.array((1.12, .86, .48), np.float32) + 10, a[..., :3])
    _glow(_img(a), (255, 190, 100), 8, 40).save(A + "lf_light.png")


def adds():
    tower = _prop("cs_toppled_tower", BRINE, .55, .92)
    im = pile([(_prop("sea_barnacle_rock"), 150, 300, 150, False), (tower, 200, 320, 280, False), (_prop("sea_barnacle_rock"), 300, 326, 130, True)], (400, 330))
    _fit(im.crop(im.getbbox())).save(A + "lf_shell.png")
    orb = Image.new("RGBA", (256, 256))
    d = ImageDraw.Draw(orb)
    d.arc((60, -70, 220, 150), 80, 175, fill=(44, 34, 62, 255), width=11)
    for r, c in ((46, (236, 146, 52, 255)), (36, (255, 196, 96, 255)), (22, (255, 240, 200, 255))):
        d.ellipse((132 - r, 142 - r, 132 + r, 142 + r), fill=c)
    _glow(orb, (255, 180, 80), 24, 200).save(A + "lf_lure.png")
    _glow(_fit(_prop("cv_court_harp", TEAL, .35, 1.05), 230), (120, 240, 220), 10, 80).save(A + "lf_harp.png")
    h = _prop("ek_grave_hand", TEAL, .20, 1.10)
    h = h.crop((int(h.width * .36), int(h.height * .26), int(h.width * .80), int(h.height * .92)))
    m = Image.new("L", h.size)
    ImageDraw.Draw(m).ellipse((0, -h.height // 2, h.width, h.height), fill=255)
    h.putalpha(Image.fromarray(np.minimum(np.asarray(m.filter(ImageFilter.GaussianBlur(2))), np.asarray(h.getchannel("A")))))
    _fit(h.resize((h.width * 2, h.height * 2), Image.LANCZOS), 230).save(A + "lf_hand.png")
    # his trident, up to the barbs in the keel
    s = Image.new("RGBA", (460, 460))
    d = ImageDraw.Draw(s)
    iron, lit_, dark = (92, 122, 132, 255), (190, 226, 226, 255), (14, 20, 30, 255)
    d.line((230, 30, 230, 330), fill=dark, width=26)
    d.line((230, 30, 230, 330), fill=iron, width=16)
    d.line((225, 30, 225, 330), fill=lit_, width=4)
    for y in (70, 120, 170):
        d.rounded_rectangle((214, y, 246, y + 12), 4, fill=(176, 138, 66, 255), outline=dark, width=3)
    d.rounded_rectangle((130, 318, 330, 344), 10, fill=iron, outline=dark, width=5)
    for x in (140, 230, 320):
        d.polygon(((x - 13, 340), (x + 13, 340), (x, 440)), fill=lit_, outline=dark, width=5)
    s = s.rotate(-20, resample=Image.BICUBIC)
    base = _fit(_prop("bs_crate_stack"), 210, 220, 215) if False else _fit(_prop("ab_trench_ledge"), 300, 320, 300)
    out = Image.new("RGBA", (460, 520))
    out.alpha_composite(s, (0, 0))
    out.alpha_composite(base, (60, 220))
    _fit(_glow(out.crop(out.getbbox()), (120, 230, 220), 10, 60)).save(A + "lf_trident.png")


# ------------------------------------------------------------------------------------------------- landmarks
def tower_hill():
    """What's left of the town that he got his tower from."""
    im = pile([(_prop("di_ruined_tower", BRINE, .50, .82), 380, 560, 520, False), (_prop("cs_toppled_tower", BRINE, .55, .86), 160, 610, 330, False), (_prop("th_longhouse", BRINE, .55, .70).rotate(24, expand=True, resample=Image.BICUBIC), 640, 620, 330, False),
               (_prop("sea_barnacle_rock"), 330, 640, 150, False), (_prop("ab_glow_anemones"), 500, 646, 110, False)], (820, 650))
    im.crop(im.getbbox()).save(OUT + "lf_tower_hill.png")


def fallen_house():
    """A cottage that came down on its roof. There's a light on in the kitchen."""
    h = _prop("th_cottage", DEEP, .50, .72).rotate(158, expand=True, resample=Image.BICUBIC)
    im = Image.new("RGBA", (820, 760))
    im.alpha_composite(_glow(_fit(h, 640, 700, 690), (255, 180, 90), 30, 90), (60, 20))
    im.alpha_composite(_fit(_prop("ab_dark_lightpost"), 360, 380, 370), (0, 380))
    im.alpha_composite(_fit(_prop("ab_dead_veil"), 220, 230, 225), (580, 60))
    im.alpha_composite(_fit(_prop("sea_barnacle_rock"), 240, 250, 245), (540, 510))
    im.crop(im.getbbox()).save(OUT + "lf_fallen_house.png")


def harp_stage():
    im = pile([(_prop("ab_glow_fan"), 130, 560, 380, False), (_prop("ab_glow_fan"), 650, 560, 380, True), (_prop("cv_court_harp", TEAL, .40, 1.0), 390, 600, 580, False), (_prop("dc_giant_clam"), 180, 640, 210, False), (_prop("dc_giant_clam"), 610, 640, 210, True),
               (_prop("ab_bones_helmet"), 400, 646, 130, False)], (780, 650))
    im.crop(im.getbbox()).save(OUT + "lf_harp_stage.png")


def keel():
    """The bow of her, on its side, with the mud up to the rail."""
    im = pile([(_prop("az_wreck_prow", TEAL, .40, .84), 420, 700, 680, False), (_prop("ab_figurehead"), 170, 730, 260, False), (_prop("ff_snapped_anchor", TEAL, .35, .92), 690, 730, 260, False), (_prop("ab_tube_worms"), 480, 736, 130, False)], (860, 740))
    im.crop(im.getbbox()).save(OUT + "lf_keel.png")


def fallen():
    """What else has come down over the years, the way that it landed."""
    for out, src, turn_, ramp in (("cart", "th_giant_cart", 168, BRINE), ("table", "th_feast_table", 196, BRINE), ("longship", "th_longship", 26, TEAL), ("bell", "th_gong", -34, TEAL), ("smithy", "th_smithy", 192, DEEP)):
        im = _prop(src, ramp, .50, .84).rotate(turn_, expand=True, resample=Image.BICUBIC)
        im = im.crop(im.getbbox())
        moss = _fit(_prop("sea_barnacle_rock"), im.width // 3, im.width // 3, im.width // 3)
        im.alpha_composite(moss, (max(0, im.width - moss.width), max(0, im.height - moss.height)))
        im.save(OUT + f"lf_fallen_{out}.png")
    bench = Image.new("RGBA", (520, 330))                                        # a rowing bench with its oars out
    d = ImageDraw.Draw(bench)
    for x in (70, 180, 290, 400):
        d.line((x, 120, x + 70, 316), fill=(12, 20, 28, 255), width=20)
        d.line((x, 120, x + 70, 316), fill=(78, 104, 104, 255), width=12)
        d.polygon(((x + 54, 268), (x + 92, 262), (x + 104, 326), (x + 66, 328)), fill=(96, 126, 122, 255), outline=(12, 20, 28, 255))
    b = _fit(_prop("th_feast_table", TEAL, .40, .80), 470, 480, 300)
    bench.alpha_composite(b.crop((0, 0, 480, 330)), (20, 0))
    bench.crop(bench.getbbox()).save(OUT + "lf_bench.png")


def icons():
    for src, ramp, keep, glow, out in (("bs_rope_coil", None, .5, (120, 220, 220), "assets/icons/quest_items/raid_key_longfall.png"), ("ab_chain_coil", TEAL, .10, (120, 240, 220), "assets/icons/materials/drowned_iron.png")):
        im = _glow(_fit(_prop(src, ramp, keep, 1.1), 220, 256, 238), glow, 10, 90)
        im.crop(im.getbbox()).resize((96, 96), Image.LANCZOS).save(out)
    Image.open("assets/icons/materials/drowned_iron.png").save("assets/gathering_nodes/mob_reagents/drowned_iron.png")
    from tools.haugland_art import turn
    for d in ("up", "down", "left", "right"):                                  # a tortoise with the tower's little brother on
        im = turn(Image.open(f"assets/mounts/tidecaller_sea_turtle_{d}.png").convert("RGBA"), BRINE, .35, 1.02)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        im.save(f"assets/mounts/anchor_backed_turtle_{d}.png")
        if d == "left":
            _fit(im.crop(im.getbbox()), 90, 96, 93).save("assets/icons/collection/col_reins_anchor_backed_turtle.png")


def door():
    """The edge of the trench, and a rope tied off to it."""
    im = Image.new("RGBA", (520, 560))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(2)
    pts = [(260 + (215 + rng.integers(-18, 18)) * math.cos(t), 400 + (118 + rng.integers(-10, 10)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 30, endpoint=False)]
    for k, c in ((1.06, (18, 22, 44)), (1, (58, 66, 108)), (.88, (24, 28, 58)), (.72, (8, 10, 28)), (.54, (2, 2, 10))):
        d.polygon([(260 + (x - 260) * k, 404 + (y - 400) * k) for x, y in pts], fill=c + (255,))
    d.line((258, 150, 262, 410), fill=(20, 16, 20, 255), width=17)
    d.line((258, 150, 262, 410), fill=(196, 164, 112, 255), width=10)
    for y in range(170, 410, 36):
        d.ellipse((248, y, 272, y + 16), fill=(222, 190, 136, 255), outline=(30, 22, 18, 255), width=3)
    im.alpha_composite(_fit(_prop("kf_mooring_post"), 250, 260, 255), (130, 0))
    im.alpha_composite(_fit(_prop("ab_glow_anemones"), 130, 140, 134), (20, 380))
    im.alpha_composite(_fit(_prop("ab_sea_pen"), 150, 160, 154), (370, 330))
    im.crop(im.getbbox()).save("assets/tiles/cave_entrances/ent_lf_rope.png")


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    for f in (kitchen_light, adds, tower_hill, fallen_house, harp_stage, keel, fallen, icons, door):
        f()


if __name__ == "__main__":
    main()
