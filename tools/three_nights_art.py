"""The Three Nights' creatures, the things that a fight puts up, and the raid's landmarks, made out of pictures we've already got (29 Dec 2026).

    PYTHONPATH=.:tools python3 tools/three_nights_art.py

The eight bosses are Kyle's own sheets (assets/creatures/t2_boss_*), and it never writes over one. What it makes from them is what a fight turns them into: the champions two and three at a time, Vigmar without his shield and then
without his axe, and Himmelhval as she gets worse.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from tools.haugland_art import A, made, pile
from tools.himmelhval_art import OUT, _fit, _glow, _outline, _prop

SOOT, COAL = ((26, 14, 12), (120, 78, 58), (255, 210, 150)), ((30, 10, 6), (190, 78, 26), (255, 226, 140))
ROYAL, GILT = ((16, 20, 52), (66, 84, 156), (236, 226, 190)), ((40, 24, 10), (170, 124, 52), (255, 238, 176))
GLOOM, PALE = ((8, 6, 18), (54, 44, 86), (190, 176, 226)), ((30, 30, 40), (130, 130, 146), (232, 232, 240))
DUST, STORM = ((34, 28, 26), (128, 114, 102), (232, 220, 202)), ((20, 18, 60), (110, 110, 226), (250, 246, 255))
ROWS = {
    "tn_prentice": ("th_smith", COAL, .55, 1.04, False), "tn_hauler": ("th_shift_hauler", SOOT, .55, 1.0, True), "tn_guest": ("th_feast_guest", ROYAL, .35, 1.0, False), "tn_second": ("th_shieldmaiden", GILT, .40, 1.02, True),
    "tn_kingsguard": ("th_gate_guard", ROYAL, .55, 1.02, False), "tn_hound": ("th_unlit_hound", GLOOM, .10, .92, True), "tn_neighbor": ("th_hired_second", PALE, .10, .92, False), "tn_stairs": ("th_mutter", GLOOM, .10, .90, False),
    "tn_nowhere": ("th_thane", DUST, .15, 1.0, True), "tn_lightning": ("th_arcling", STORM, .35, 1.05, True), "tn_harpooner": ("th_jarl", DUST, .30, .96, True), "tn_echo": ("th_lost_word", STORM, .30, 1.06, True),
    "tn_rubble": ("th_sand_statue", DUST, .10, .92, True), "tn_whelp": ("t2_boss_house_eater", GLOOM, .55, 1.12, True),
}


def _arr(im):
    return np.asarray(im.convert("RGBA")).astype(np.float32).copy()


def _img(a):
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def champions():
    pic = {n: Image.open(A + f"t2_boss_champion_{f}.png").convert("RGBA") for n, f in (("Ingvild", "harpoon"), ("Torgeir", "flail"), ("Eldrun", "storm"))}
    for a, b, out in (("Eldrun", "Ingvild", "tn_champs_ei"), ("Eldrun", "Torgeir", "tn_champs_et"), ("Ingvild", "Torgeir", "tn_champs_it")):
        pile([(pic[a], 190, 400, 372, False), (pic[b], 410, 418, 384, False)], (620, 424)).save(A + out + ".png")
    pile([(pic["Eldrun"], 330, 372, 366, False), (pic["Ingvild"], 176, 426, 376, False), (pic["Torgeir"], 478, 430, 380, False)], (680, 436)).save(A + "tn_champs_all.png")


def shapes():
    """The three that aren't him, and the one that is, all look the same: the fight tells them apart."""
    im = made("t2_boss_night_lord", GLOOM, .35, 1.1)
    a = _arr(im)
    h = a.shape[0]
    a[..., 3] *= np.clip(1.15 - np.linspace(0, 1, h)[:, None] * .75, 0, 1)
    _glow(_img(a), (120, 80, 220), 10, 110).save(A + "tn_shape.png")


def her():
    """What's on Kyle's picture, going whiter."""
    src = _arr(Image.open(A + "t2_boss_himmelhval_raging.png"))
    lum = src[..., :3].mean(axis=2, keepdims=True)
    for out, k, tint, halo in (("tn_her_second", .16, (188, 200, 255), (110, 140, 255)), ("tn_her_third", .42, (244, 246, 255), (235, 240, 255))):
        a = src.copy()
        a[..., :3] = a[..., :3] * (1 - k) + (lum / 255) ** .72 * np.array(tint, np.float32) * k * 1.25
        _glow(_img(a), halo, 14, 80).save(A + out + ".png")


def vigmar():
    """He's lost the shield, and then he's lost the axe. The arm that was behind the shield is his other one, turned round."""
    im = Image.open(A + "t2_boss_last_giant.png").convert("RGBA")
    k = 4                                                              # drawn big, for a clean edge
    W, H = im.size

    def mask(draw):
        m = Image.new("L", (W * k, H * k))
        draw(ImageDraw.Draw(m), k / 3)
        return m.resize((W, H), Image.LANCZOS)
    P = lambda pts, f: [(x * f, y * f) for x, y in pts]
    arm_m = mask(lambda d, f: d.polygon(P([(318, 268), (400, 268), (412, 350), (392, 420), (330, 478), (334, 545), (300, 590), (236, 556), (240, 470), (276, 400), (290, 340)], f), fill=255))
    arm = im.copy()
    arm.putalpha(Image.fromarray(np.minimum(np.asarray(arm_m), np.asarray(im.getchannel("A")))))
    arm = arm.crop(arm.getbbox()).transpose(Image.FLIP_LEFT_RIGHT)
    gone = mask(lambda d, f: (d.ellipse([v * f for v in (588, 296, 890, 690)], fill=255), d.polygon(P([(750, 400), (840, 230), (960, 230), (970, 410), (800, 470)], f), fill=255)))
    keep = mask(lambda d, f: d.polygon(P([(530, 80), (690, 70), (780, 290), (740, 300), (700, 296), (640, 318), (606, 356), (560, 300)], f), fill=255))       # the shoulder's in front
    gone = Image.fromarray(np.where(np.asarray(keep) > 128, 0, np.asarray(gone)).astype(np.uint8))
    body = im.copy()
    body.putalpha(Image.fromarray((np.asarray(im.getchannel("A")).astype(int) * (255 - np.asarray(gone).astype(int)) // 255).astype(np.uint8)))
    out = Image.new("RGBA", im.size)
    cape = im.crop((250, 222, 306, 290)).resize((78, 150), Image.LANCZOS)                                   # his cloak, hanging straight
    hang = mask(lambda d, f: d.polygon(P([(600, 330), (700, 330), (780, 520), (810, 700), (640, 700), (590, 520)], f), fill=255))
    sheet = Image.new("RGBA", im.size)
    sheet.alpha_composite(cape, (194, 104))
    sheet.putalpha(Image.fromarray(np.minimum(np.asarray(sheet.getchannel("A")), np.asarray(hang))))
    out.alpha_composite(sheet)
    leg = im.crop((106, 176, 146, 226)).transpose(Image.FLIP_LEFT_RIGHT)                                    # and his hip
    lm = Image.new("L", leg.size)
    ImageDraw.Draw(lm).rounded_rectangle((0, 0, 39, 49), 12, fill=255)
    leg.putalpha(Image.fromarray(np.minimum(np.asarray(lm), np.asarray(leg.getchannel("A")))))
    out.alpha_composite(leg, (180, 172))
    out.alpha_composite(body)
    out.alpha_composite(arm, (204, 92))
    # the shoulder goes back over the top of the arm
    sh = im.copy()
    sh.putalpha(Image.fromarray(np.minimum(np.asarray(keep), np.asarray(im.getchannel("A")))))
    out.alpha_composite(sh)
    out.save(A + "tn_vigmar_two.png")
    axe = mask(lambda d, f: (d.polygon(P([(-9, 540), (180, 560), (236, 548), (262, 566), (290, 596), (278, 740), (200, 990), (120, 990), (-9, 800)], f), fill=255), d.polygon(P([(322, 512), (372, 440), (410, 452), (392, 490), (338, 540)], f), fill=0)))
    axe_px = np.asarray(axe).astype(int)
    a = np.asarray(out).copy()
    a[..., 3] = (a[..., 3].astype(int) * (255 - axe_px) // 255).astype(np.uint8)
    out = Image.fromarray(a)
    out.crop(out.getbbox()).save(A + "tn_vigmar_three.png")


def adds():
    _fit(_prop("di_bellows")).save(A + "tn_bellows.png")
    house = made_prop("th_cottage", GLOOM, .30, .95)
    _glow(_fit(house, 226), (110, 60, 170), 12, 100).save(A + "tn_house.png")
    _glow(_fit(_prop("kh_lantern"), 226, 256, 244), (255, 214, 120), 14, 120).save(A + "tn_lamp.png")


def made_prop(name, ramp, keep, gain):
    return _prop(name, ramp, keep, gain)


def lamp_sitter():
    """All you can see is its back, and the light going out round the edges of it."""
    s = 460
    bat = Image.open(A + "th_dark_got_out.png").convert("RGBA")
    a = _arr(bat)
    lum = a[..., :3].mean(axis=2, keepdims=True)
    a[..., :3] = lum * np.array((.62, .50, .95), np.float32)
    im = Image.new("RGBA", (s, s))
    lamp = _fit(_prop("kh_lantern"), 300, 320, 310)
    im.alpha_composite(_glow(lamp, (255, 190, 90), 18, 150), (70, 130))
    b = _img(a)
    b = b.crop(b.getbbox()).resize((330, 400), Image.LANCZOS)
    im.alpha_composite(b, (90, 40))
    im.crop(im.getbbox()).save(A + "tn_sitter.png")


# ------------------------------------------------------------------------------------------------- landmarks
def first_link():
    """One link of the chain, still hot, hung up over the anvil it was made on."""
    link = _prop("th_chain_link").resize((330, 440), Image.LANCZOS)
    a = _arr(link)
    lum = a[..., :3].mean(axis=2, keepdims=True) / 255
    heat = np.linspace(.25, 1, a.shape[0])[:, None, None]
    a[..., :3] = a[..., :3] * (1 - .8 * heat) + (np.array((255, 110, 30), np.float32) * (.45 + lum * 1.5) + np.array((60, 110, 60), np.float32) * lum) * .8 * heat
    im = Image.new("RGBA", (900, 900))
    im.alpha_composite(_fit(_prop("sn_scaffold", SOOT, .45, .95), 820, 860, 850), (20, 30))
    im.alpha_composite(_glow(_pad(_img(a), 60), (255, 120, 40), 26, 150), (225, 120))
    im.alpha_composite(_fit(_prop("dh_anvil"), 330, 340, 334), (280, 555))
    im.crop(im.getbbox()).save(OUT + "tn_first_link.png")


def _pad(im, n):
    out = Image.new("RGBA", (im.width + 2 * n, im.height + 2 * n))
    out.alpha_composite(im, (n, n))
    return out


def causeway_gate():
    """Three seats on the wall, and three banners."""
    im = Image.new("RGBA", (980, 640))
    im.alpha_composite(_fit(_prop("kh_monument_arch"), 600, 620, 610), (180, 20))
    ban = _prop("th_war_banner")
    for x, ramp in ((60, GILT), (420, ((10, 30, 16), (60, 112, 66), (226, 214, 130))), (760, ((26, 10, 50), (112, 70, 176), (226, 206, 255)))):
        b = _prop("th_war_banner", ramp, .20, 1.05)
        im.alpha_composite(_fit(b, 340 if x != 420 else 250, 360, 350), (x - 60, 280 if x != 420 else 190))
    im.crop(im.getbbox()).save(OUT + "tn_champions_gate.png")


def high_table():
    im = Image.new("RGBA", (900, 760))
    im.alpha_composite(_fit(_prop("kh_throne"), 560, 580, 570), (160, 0))
    t = _prop("th_feast_table")
    im.alpha_composite(_fit(t, 400, 420, 410), (0, 330))
    im.alpha_composite(_fit(t.transpose(Image.FLIP_LEFT_RIGHT), 400, 420, 410), (480, 330))
    im.alpha_composite(_fit(_prop("cs_chain_pile"), 190, 200, 196), (350, 540))
    im.crop(im.getbbox()).save(OUT + "tn_high_table.png")


def missing_house():
    """The hole where a house was. The doorstep's still there."""
    im = Image.new("RGBA", (820, 560))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(4)
    pts = [(410 + (330 + rng.integers(-26, 26)) * math.cos(t), 330 + (150 + rng.integers(-14, 14)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 34, endpoint=False)]
    d.polygon(pts, fill=(58, 50, 56, 255), outline=(20, 16, 22, 255), width=8)
    for k, c in ((.86, (34, 28, 36)), (.70, (18, 14, 22)), (.50, (6, 4, 10))):
        d.polygon([(410 + (x - 410) * k, 338 + (y - 330) * k) for x, y in pts], fill=c + (255,))
    ruin = _prop("be_ruined_house", GLOOM, .55, .8)
    im.alpha_composite(_fit(ruin, 360, 380, 370), (0, 0))
    im.alpha_composite(_fit(_prop("dn_chimney_stone"), 250, 260, 256), (520, 40))
    im.crop(im.getbbox()).save(OUT + "tn_missing_house.png")


def dark_houses():
    """The same houses that have lamps in the windows on the first night."""
    for out, src in (("a", "th_cottage"), ("b", "th_longhouse"), ("c", "th_stilt_house")):
        a = _arr(_prop(src, GLOOM, .55, .62))
        blue = ((a[..., 2] > a[..., 0] * 1.35) & (a[..., 2] > 60))[..., None]
        lum = a[..., :3].mean(axis=2, keepdims=True)
        a[..., :3] = np.where(blue, lum * np.array((.34, .30, .40), np.float32), a[..., :3])
        _img(a).save(OUT + f"tn_house_{out}.png")


def dead_lamp():
    im = _prop("sot_great_lamp", GLOOM, .35, .9)
    im.crop(im.getbbox()).save(OUT + "tn_dead_lamp.png")


def night_tree():
    """A tree on the moor with the moon caught in it."""
    im = Image.new("RGBA", (900, 940))
    moon = Image.new("RGBA", im.size)
    d = ImageDraw.Draw(moon)
    d.ellipse((250, 60, 650, 460), fill=(214, 208, 238, 255))
    d.ellipse((330, 30, 730, 430), fill=(0, 0, 0, 0))
    im.alpha_composite(_glow(moon, (150, 130, 230), 34, 150))
    im.alpha_composite(_fit(_prop("dw_dead_tree", GLOOM, .20, .95), 860, 900, 890), (0, 40))
    im.crop(im.getbbox()).save(OUT + "tn_night_tree.png")


def last_step():
    """A flight of steps up to where there was a front door."""
    im = Image.new("RGBA", (900, 760))
    im.alpha_composite(_fit(_prop("kh_giant_steps", DUST, .45, .95), 560, 580, 570), (150, 150))
    im.alpha_composite(_fit(_prop("kh_monument_arch", DUST, .35, .92), 420, 440, 430), (240, 0))
    im.alpha_composite(_fit(_prop("di_rubble", DUST, .30, .95), 300, 320, 310), (0, 430))
    im.alpha_composite(_fit(_prop("th_war_banner"), 260, 280, 270).rotate(-24, resample=Image.BICUBIC), (610, 420))
    im.crop(im.getbbox()).save(OUT + "tn_last_step.png")


def torn_chain():
    """What's left of it: as thick as a house, and snapped."""
    link = _prop("th_chain_link").resize((230, 306), Image.LANCZOS)
    im = Image.new("RGBA", (1120, 900))
    for i, (x, y, r) in enumerate(((330, 20, 12), (390, 200, -18), (450, 380, 20), (560, 520, 62), (740, 570, 84))):
        k = link.rotate(r, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(k, (x, y))
    im.alpha_composite(_fit(_prop("kh_chain_anchor", DUST, .5, .95), 380, 400, 390), (20, 490))
    im = _glow(im, (120, 140, 255), 18, 60)
    im.crop(im.getbbox()).save(OUT + "tn_torn_chain.png")


def doors():
    """The way in from the Long Lodge is three cracks, one inside the other."""
    d_ = "assets/tiles/cave_entrances/"
    parts = [Image.open(d_ + f"ent_cv_crack_{c}.png").convert("RGBA") for c in ("violet", "red", "gold")]
    w = max(p.width for p in parts)
    h = max(p.height for p in parts)
    im = Image.new("RGBA", (int(w * 1.5), h))
    for p, x in zip(parts, (0, .5, .25)):
        q = p.resize((int(p.width * .92), int(p.height * (.80 if x != .25 else 1))), Image.LANCZOS)
        im.alpha_composite(q, (int(w * x), h - q.height))
    im.crop(im.getbbox()).save(d_ + "ent_tn_three_cracks.png")


def icons():
    from tools.haugland_art import turn
    for src, ramp, keep, glow, out in (("cv_burn_lamp", GILT, .55, (255, 200, 110), "assets/icons/quest_items/raid_key_three_nights.png"), ("cs_chain_pile", COAL, .35, (255, 150, 70), "assets/icons/materials/unforged_link.png")):
        im = _glow(_fit(_prop(src, ramp, keep, 1.1), 220, 256, 238), glow, 10, 100)
        im.crop(im.getbbox()).resize((96, 96), Image.LANCZOS).save(out)
    for d in ("up", "down", "left", "right"):                              # the elk that went round with the lamplighter: he's white, and his lamps are lit
        src = Image.open(f"assets/mounts/long_road_elk_{d}.png").convert("RGBA")
        a = _arr(src)
        lit = np.clip((a[..., 0] - a[..., 2] - 120) / 50, 0, 1)[..., None] * (a[..., :1] > 190)
        lum = a[..., :3].mean(axis=2, keepdims=True)
        cold = np.clip(lum * np.array((.86, .94, 1.14), np.float32) * 1.10 + 6, 0, 255)
        a[..., :3] = a[..., :3] * lit + (cold * .82 + a[..., :3] * .18) * (1 - lit)
        _img(a).save(f"assets/mounts/elk_of_every_window_{d}.png")
        if d == "left":
            im = _fit(_img(a).crop(src.getbbox()), 90, 96, 93)
            im.save("assets/icons/collection/col_reins_elk_of_every_window.png")
    Image.open("assets/icons/materials/unforged_link.png").save("assets/gathering_nodes/mob_reagents/unforged_link.png")


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    for f in (champions, vigmar, shapes, her, adds, lamp_sitter, first_link, causeway_gate, high_table, missing_house, dark_houses, dead_lamp, night_tree, last_step, torn_chain, doors, icons):
        f()


if __name__ == "__main__":
    main()
