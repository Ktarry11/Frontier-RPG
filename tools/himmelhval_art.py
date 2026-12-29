"""Himmelhval's creatures, the things that a fight puts up, and the raid's landmarks, made out of pictures we've already got (docs/himmelhval_raid.md, 29 Dec 2026).

    PYTHONPATH=.:tools python3 tools/himmelhval_art.py

The bosses are Kyle's own sheets, all but Hrafnir and Ulfgrim: theirs are stand-ins until his pictures of them come, and it never writes over a picture of his (th_boss_hrafnir, th_boss_ulfgrim).
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from tools.haugland_art import A, made, pile
from tools.sotviken_art import _open

OUT = "assets/tiles/thunvald/props/"
#: shadow, middle, light
PEARL, IRON, BLOOD = ((52, 56, 84), (170, 178, 208), (255, 255, 255)), ((18, 20, 28), (92, 100, 118), (226, 232, 242)), ((44, 6, 14), (164, 36, 48), (255, 190, 170))
RUST, TAR, EMBER, ICE = ((34, 16, 10), (142, 74, 40), (246, 190, 130)), ((8, 8, 12), (48, 46, 54), (150, 150, 164)), ((50, 10, 4), (214, 84, 20), (255, 232, 150)), ((10, 30, 70), (80, 150, 222), (236, 250, 255))
NIGHT, WOOD = ((12, 16, 30), (62, 78, 112), (214, 224, 240)), ((30, 18, 12), (118, 78, 46), (232, 190, 132))
ROWS = {
    "hv_harpooner": ("th_jarl", NIGHT, .30, 1.0, False), "hv_hook": ("th_flown_hook", IRON, .50, 1.0, False), "hv_winchman": ("th_boss_recruiter", NIGHT, .40, 1.0, False), "hv_gull": ("th_storm_gull", TAR, .25, 1.06, True),
    "hv_flenser": ("th_flenser", BLOOD, .55, 1.0, True), "hv_foreman": ("th_boss_works", BLOOD, .55, 1.0, False), "hv_runner": ("th_barrel_roller", TAR, .45, 1.04, False), "hv_chainguard": ("th_chainguard", BLOOD, .60, .96, True),
    "hv_lamprey": ("th_gill_lamprey", BLOOD, .35, 1.0, True), "hv_young": ("th_boss_ringworm", BLOOD, .20, 1.10, True), "hv_droplet": ("th_loose_water", BLOOD, .05, 1.0, False), "hv_current": ("th_boss_red_flood", BLOOD, .60, .84, True), "hv_link": ("th_chain_link_beast", IRON, .5, 1.0, False),
    "hv_sentinel": ("th_hollow_sentry", PEARL, .12, 1.04, True), "hv_ray": ("th_pearl_ray", PEARL, .55, 1.04, True), "hv_crawler": ("th_slag_drop", IRON, .55, 1.0, True), "hv_drumsworn": ("th_drum_monk", EMBER, .45, .96, True), "hv_smith": ("th_shift_smith", IRON, .50, 1.0, True),
    "hv_hot_half": ("th_boss_red_flood", EMBER, .05, 1.04, False), "hv_cold_half": ("th_boss_red_flood", ICE, .05, 1.04, True),
}


def _prop(name, ramp=None, keep=.5, gain=1.0):
    """A prop of ours, cut close, in another metal."""
    from tools.haugland_art import turn
    im = _open(name)
    if ramp is None:
        return im
    im = turn(im, ramp, keep, gain)
    return im if isinstance(im, Image.Image) else Image.fromarray(im)


def _fit(im, box=236, size=256, foot=250):
    k = min(box / im.width, box / im.height)
    im = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    out = Image.new("RGBA", (size, size))
    out.alpha_composite(im, ((size - im.width) // 2, foot - im.height))
    return out


def _glow(im, color, r=26, strength=150):
    out = Image.new("RGBA", im.size)
    a = im.getchannel("A").filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, int(v * strength / 160)))
    halo = Image.new("RGBA", im.size, color + (0,))
    halo.putalpha(a)
    out.alpha_composite(halo)
    out.alpha_composite(im)
    return out


def _outline(im, px=3, color=(16, 12, 16)):
    m = im.getchannel("A").filter(ImageFilter.MaxFilter(px * 2 + 1))
    out = Image.new("RGBA", im.size, color + (0,))
    out.putalpha(m)
    out.alpha_composite(im)
    return out


def _board(size, box, tex, shade=(.55, 1.12), along="x"):
    """A round timber or a rolled sail: a real texture, lit down its length."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    t = Image.open(f"assets/tiles/{tex}.png").convert("RGB").resize((160, 160), Image.LANCZOS)
    sheet = Image.new("RGB", (w, h))
    for x in range(0, w, 160):
        for y in range(0, h, 160):
            sheet.paste(t, (x, y))
    a = np.asarray(sheet).astype(np.float32)
    n = h if along == "x" else w
    k = np.sin(np.linspace(.35, 2.75, n)) * (shade[1] - shade[0]) + shade[0]
    a *= (k[:, None, None] if along == "x" else k[None, :, None])
    out = Image.new("RGBA", size)
    out.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (x0, y0))
    return out


def mast():
    """The mainmast, with its yards across it and the sails rolled up tight."""
    s = (760, 1000)
    im = Image.new("RGBA", s)
    d = ImageDraw.Draw(im)
    for (x0, y0, x1, y1) in ((380, 60, 40, 960), (380, 60, 720, 960), (380, 300, 110, 960), (380, 300, 650, 960)):
        d.line((x0, y0, x1, y1), fill=(24, 18, 16, 255), width=10)
        d.line((x0, y0, x1, y1), fill=(126, 100, 72, 255), width=5)
    wood, sail = "thunvald/th_tarred_planks", "thunvald/th_marble_sand"
    im.alpha_composite(_outline(_board(s, (352, 24, 408, 966), wood, (.42, 1.25), "y"), 5))
    for y, half, r in ((150, 210, 40), (330, 300, 54), (540, 340, 60)):
        im.alpha_composite(_outline(_board(s, (380 - half - 26, y - 12, 380 + half + 26, y + 14), wood, (.5, 1.3)), 5))
        roll = _board(s, (380 - half, y + 8, 380 + half, y + 8 + r), sail, (.46, 1.02))
        m = Image.new("L", s)
        md = ImageDraw.Draw(m)
        n = 7
        for i in range(n):                                                 # tied down every few feet, so it bulges between
            a, b = 380 - half + 2 * half * i / n, 380 - half + 2 * half * (i + 1) / n
            md.ellipse((a - 4, y - 6, b + 4, y + 8 + r), fill=255)
        roll.putalpha(Image.fromarray(np.minimum(np.asarray(m), np.asarray(roll.getchannel("A")))))
        im.alpha_composite(_outline(roll, 5))
        rd = ImageDraw.Draw(im)
        for i in range(1, n):
            x = 380 - half + 2 * half * i / n
            rd.line((x, y - 14, x, y + r), fill=(70, 50, 36, 255), width=7)
    nest = _board(s, (318, 226, 442, 286), wood, (.6, 1.3))
    im.alpha_composite(_outline(nest, 5))
    coil = _prop("na_anchor_rope")
    coil = coil.resize((200, coil.height * 200 // coil.width), Image.LANCZOS)
    im.alpha_composite(coil, (290, 990 - coil.height))
    im.crop(im.getbbox()).save(OUT + "hv_mainmast.png")


def harpoon_gun():
    """A harpoon as long as a boat, on a winch, pointing out over the rail."""
    base = _prop("na_cable_winch", IRON, .55, 1.0)
    base = base.resize((400, base.height * 400 // base.width), Image.LANCZOS)
    im = Image.new("RGBA", (640, 560))
    im.alpha_composite(base, (60, 540 - base.height))
    h = Image.new("RGBA", (900, 200))
    h.alpha_composite(_outline(_board((900, 200), (40, 86, 720, 114), "thunvald/th_tarred_planks", (.5, 1.4)), 5))
    d = ImageDraw.Draw(h)
    for poly, col in ((((700, 60), (880, 100), (700, 140), (740, 100)), (150, 160, 178, 255)), (((700, 60), (880, 100), (740, 100)), (214, 222, 234, 255))):
        d.polygon(poly, fill=col)
    d.line(((700, 60), (880, 100), (700, 140), (740, 100), (700, 60)), fill=(20, 18, 24, 255), width=6)
    for x in (120, 420, 640):
        d.rectangle((x, 80, x + 22, 120), fill=(96, 104, 122, 255), outline=(20, 18, 24, 255), width=4)
    h = h.rotate(32, resample=Image.BICUBIC, expand=True)
    h = h.crop(h.getbbox())
    h = h.resize((560, h.height * 560 // h.width), Image.LANCZOS)
    im.alpha_composite(h, (70, 20))
    im.crop(im.getbbox()).save(OUT + "hv_harpoon_gun.png")


def barrel_winch():
    tower = _prop("na_scaffold_tower", WOOD, .15, 1.05)
    kegs = _prop("bs_powder_barrels")
    im = pile([(tower, 300, 780, 780, False), (kegs, 470, 790, 230, False), (_prop("bs_barrel_cluster"), 140, 795, 150, False), (_prop("cs_chain_pile"), 330, 798, 110, False)], (640, 800))
    im.crop(im.getbbox()).save(OUT + "hv_barrel_winch.png")


def tooth_ring():
    """Where Sligra feeds: a mouth in the wall, ring inside ring."""
    s = 720
    pod = _prop("na_burst_pod", BLOOD, .55, .9).resize((s, int(s * .86)), Image.LANCZOS)
    im = Image.new("RGBA", (s, s))
    im.alpha_composite(pod, (0, s - pod.height))
    d = ImageDraw.Draw(im)
    cx, cy = s // 2, int(s * .46)
    d.ellipse((cx - 262, cy - 262, cx + 262, cy + 262), fill=(150, 44, 54, 255), outline=(24, 8, 12, 255), width=9)
    for i, (r, n, long, w) in enumerate(((240, 30, 64, 20), (172, 24, 50, 18), (112, 18, 40, 15))):
        k = 1 - i * .30
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(int(112 * k), int(22 * k), int(32 * k), 255))
        for j in range(n):
            a = 2 * math.pi * (j + i * .5) / n
            ux, uy = math.cos(a), math.sin(a)
            tip = (cx + ux * (r - long), cy + uy * (r - long))
            l, m = (cx + ux * r - uy * w, cy + uy * r + ux * w), (cx + ux * r + uy * w, cy + uy * r - ux * w)
            lit = (.72 + .28 * -uy) * (1 - .16 * i)
            d.polygon((l, tip, m), fill=(int(238 * lit), int(224 * lit), int(196 * lit), 255), outline=(50, 18, 20, 255))
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=(16, 2, 6, 255))
    im.crop(im.getbbox()).save(OUT + "hv_tooth_ring.png")


def wall_chain():
    """The chain that runs through the wall of the Iron Hall. It's red hot at the top, where they've been working on it."""
    link = _prop("th_chain_link").resize((190, 250), Image.LANCZOS)
    im = Image.new("RGBA", (420, 960))
    for i in range(6):
        k = link if i % 2 == 0 else link.transpose(Image.FLIP_LEFT_RIGHT)
        im.alpha_composite(k, (115, 10 + i * 140))
    a = np.asarray(im).astype(np.float32)
    hot = np.clip(1 - np.arange(960) / 420, 0, 1)[:, None]
    for c, v in enumerate((255, 110, 30)):
        a[..., c] = a[..., c] * (1 - .62 * hot) + v * .62 * hot * (.35 + a[..., :3].mean(axis=2) / 150)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    im = _glow(im, (255, 90, 30), 22, 70)
    im.alpha_composite(_fit(_prop("ab_slag_heap"), 300, 300, 296), (0, 660))
    im.alpha_composite(_fit(_prop("ab_slag_heap"), 260, 260, 256), (160, 700))
    im.crop(im.getbbox()).save(OUT + "hv_wall_chain.png")


def red_fall():
    im = _prop("sk_edge_falls")
    a = np.asarray(im).astype(np.float32)
    lum = a[..., :3].mean(axis=2)
    rock = (a[..., 2] < a[..., 0] + 18)[..., None]
    red = np.stack([60 + lum * .90, 4 + lum * .36, 16 + lum * .34], axis=2)
    stone = np.stack([34 + lum * .62, 12 + lum * .26, 20 + lum * .30], axis=2)
    a[..., :3] = np.where(rock, stone, red).clip(0, 255)
    Image.fromarray(a.astype(np.uint8)).save(OUT + "hv_red_fall.png")


def gates():
    pearl = _prop("dc_throne_door", PEARL, .12, 1.10)
    clam = _prop("pt_clam")
    im = Image.new("RGBA", (pearl.width, pearl.height + clam.height // 3))
    im.alpha_composite(pearl, (0, im.height - pearl.height))
    clam = clam.resize((pearl.width * 40 // 100, clam.height * (pearl.width * 40 // 100) // clam.width), Image.LANCZOS)
    im.alpha_composite(clam, ((im.width - clam.width) // 2, 0))
    im.crop(im.getbbox()).save(OUT + "hv_pearl_gate.png")
    iron = _prop("ab_vault_door", IRON, .18, .92)
    a = np.asarray(iron).astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    warm = np.exp(-(((xx - w / 2) / (w * .16)) ** 2 + ((yy - h * .62) / (h * .16)) ** 2))[..., None]
    a[..., :3] = a[..., :3] * (1 - .5 * warm) + np.array((255, 120, 40), np.float32) * warm * .8
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT + "hv_iron_gate.png")


def drum():
    """The night shift's own, rigged up out of a powder keg."""
    keg = _prop("na_wired_drum")
    a = np.asarray(keg).astype(np.float32)
    lum = a[..., :3].mean(axis=2, keepdims=True)
    red = ((a[..., 0] > a[..., 1] * 1.7) & (lum[..., 0] > 40))[..., None]
    a[..., :3] = np.where(red, lum * np.array((1.28, 1.02, .76), np.float32) + 26, a[..., :3] * np.array((.96, .92, .92), np.float32)).clip(0, 255)
    keg = Image.fromarray(a.astype(np.uint8))
    im = pile([(_prop("sn_scaffold", IRON, .3, .9), 110, 690, 560, False), (_prop("sn_scaffold", IRON, .3, .9), 590, 690, 560, True), (keg, 350, 690, 620, False), (_prop("cs_chain_pile"), 160, 698, 130, False), (_prop("cs_chain_pile"), 540, 698, 130, True)], (700, 700))
    im.crop(im.getbbox()).save(OUT + "hv_great_drum.png")


def doors():
    """The ways through: a rope ladder up to the ship, a way in that's been cut, and one that she's grown."""
    d_ = "assets/tiles/cave_entrances/"
    im = Image.new("RGBA", (520, 760))
    d = ImageDraw.Draw(im)
    d.ellipse((70, 560, 450, 745), fill=(24, 4, 8, 255))
    d.ellipse((110, 585, 410, 725), fill=(96, 14, 20, 255))
    d.ellipse((170, 612, 350, 700), fill=(196, 52, 44, 255))
    im = _glow(im, (255, 60, 40), 24, 120)
    for box in ((40, 700, 480, 752), (40, 556, 110, 740), (410, 556, 480, 740)):                      # boards round the edge of it
        im.alpha_composite(_outline(_board(im.size, box, "thunvald/th_tarred_planks", (.6, 1.35), "x" if box[2] - box[0] > 200 else "y"), 4))
    d = ImageDraw.Draw(im)
    for y in range(24, 640, 58):
        d.rounded_rectangle((196, y, 324, y + 16), 6, fill=(150, 106, 66, 255), outline=(30, 20, 16, 255), width=4)
    for x in (204, 316):
        d.line((x, 0, x, 650), fill=(30, 22, 18, 255), width=15)
        d.line((x, 0, x, 650), fill=(196, 160, 112, 255), width=8)
    im.save(d_ + "ent_hv_ladder.png")
    w = _prop("ent_exit_root_hollow", BLOOD, .22, 1.0)                                     # and what's inside it isn't a wood
    a = np.asarray(w).astype(np.float32)
    h, k = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:k]
    lum = a[..., :3].mean(axis=2)
    pale = (((xx - k * .5) / (k * .235)) ** 2 + ((yy - h * .64) / (h * .36)) ** 2 < 1) & (lum > 62)
    deep = np.stack([34 + lum * .78, 4 + lum * .20, 10 + lum * .20], axis=2) * (.45 + .75 * (yy / h))[..., None]
    a[..., :3] = np.where(pale[..., None], deep, a[..., :3]).clip(0, 255)
    Image.fromarray(a.astype(np.uint8)).save(d_ + "ent_hv_wound.png")
    _prop("ent_exit_coral_arch", PEARL, .20, 1.10).save(d_ + "ent_hv_pearl.png")


def icons():
    """The raid's key, its material, and the mount: one of the pearl rays that live in the lee of her."""
    from tools.haugland_art import turn
    for src, ramp, keep, glow, out in (("ab_chain_coil", TAR, .15, (255, 150, 60), "assets/icons/quest_items/raid_key_himmelhval.png"), ("ab_slag_heap", IRON, .55, (255, 110, 50), "assets/icons/materials/cooled_iron_band.png")):
        im = _glow(_fit(_prop(src, ramp, keep, 1.15), 220, 256, 226), glow, 10, 90)
        im.crop(im.getbbox()).resize((96, 96), Image.LANCZOS).save(out)
    Image.open("assets/icons/materials/cooled_iron_band.png").save("assets/gathering_nodes/mob_reagents/cooled_iron_band.png")
    for d in ("up", "down", "left", "right"):
        im = turn(Image.open(f"assets/mounts/oaren_glowing_manta_{d}.png").convert("RGBA"), ((70, 60, 96), (206, 196, 222), (255, 255, 255)), .22, 1.06)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        im.save(f"assets/mounts/pearl_ray_of_the_lee_{d}.png")
        if d == "left":
            _fit(im.crop(im.getbbox()), 236).resize((256, 256), Image.LANCZOS).save("/tmp/ray.png")


def _barrel(ramp, keep):
    """One barrel, off the top of the heap."""
    im = _prop("bs_powder_barrels")
    w, h = im.size
    im = im.crop((int(w * .28), 0, int(w * .74), int(h * .50)))
    m = Image.new("L", im.size)
    ImageDraw.Draw(m).rounded_rectangle((int(im.width * .05), 2, int(im.width * .95), im.height - 2), radius=im.width // 4, fill=255)
    im.putalpha(Image.fromarray(np.minimum(np.asarray(m), np.asarray(im.getchannel("A")))))
    im = im.crop(im.getbbox())
    from tools.haugland_art import turn
    out = turn(im, ramp, keep, 1.05)
    return out if isinstance(out, Image.Image) else Image.fromarray(out)


def adds():
    _fit(_prop("bs_rope_coil")).save(A + "hv_line.png")
    _fit(_prop("na_cable_winch", IRON, .55, 1.0)).save(A + "hv_cable.png")
    for n, ramp, keep, glow in (("hv_barrel_powder", RUST, .75, (255, 150, 40)), ("hv_barrel_tar", TAR, .25, (40, 40, 60)), ("hv_barrel_blood", BLOOD, .45, (255, 50, 50))):
        _glow(_fit(_barrel(ramp, keep), 200, 256, 236), glow, 14, 120).save(A + n + ".png")
    _fit(_prop("ab_rivet_bin", IRON, .25, 1.0)).save(A + "hv_rivet.png")
    _glow(_fit(_prop("uf_storm_cage", IRON, .45, 1.0), 220), (255, 120, 40), 12, 80).save(A + "hv_clamp.png")
    _glow(_fit(_prop("ab_chain_coil", TAR, .15, 1.15), 220, 256, 220), (255, 110, 50), 14, 110).save(A + "hv_band.png")
    # a serpent made of chain: links all down the back of an eel
    link = _prop("th_chain_link")
    im = Image.new("RGBA", (560, 520))
    n = 15
    for i in range(n, 0, -1):
        t = i / n
        x, y = 280 + 190 * math.sin(t * 6.1 + .5) * (0.35 + .65 * t), 110 + 340 * t
        k = 150 - 66 * t
        p = link.resize((int(k * .72), int(k)), Image.LANCZOS).rotate(40 * math.cos(t * 6.1 + .5) + (90 if i % 2 else 0), resample=Image.BICUBIC, expand=True)
        im.alpha_composite(p, (int(x - p.width / 2), int(y - p.height / 2)))
    hook = _open("th_flown_hook")
    head = hook.crop((int(hook.width * .52), int(hook.height * .52), hook.width, hook.height)).resize((190, 190), Image.LANCZOS)
    im.alpha_composite(head, (int(280 + 190 * math.sin(.9) * .39 - 60), 10))
    _fit(_glow(im.crop(im.getbbox()), (200, 40, 40), 10, 60), 440, 460, 452).save(A + "hv_serpent.png")
    # a link that's got up by itself
    two = pile([(link, 170, 330, 300, False), (link, 300, 380, 230, True), (_prop("cs_chain_pile"), 230, 440, 170, False)], (460, 450))
    two.crop(two.getbbox()).save(A + "th_chain_link_beast.png")


def stand_ins():
    """Hrafnir and Ulfgrim, until Kyle's pictures of them are here."""
    if not os.path.exists(A + "th_boss_hrafnir.png"):
        im = made("th_fisherman", NIGHT, .45, 1.02)
        im = im.crop(im.getbbox()).resize((300, 300 * im.crop(im.getbbox()).height // im.crop(im.getbbox()).width), Image.LANCZOS)
        out = Image.new("RGBA", (560, max(620, im.height + 60)))
        pole = Image.new("RGBA", out.size)
        d = ImageDraw.Draw(pole)
        d.line((120, out.height - 30, 160, 60), fill=(20, 16, 18, 255), width=20)
        d.line((120, out.height - 30, 160, 60), fill=(120, 84, 54, 255), width=11)
        d.polygon(((166, 0), (196, 96), (164, 74), (128, 90)), fill=(190, 200, 216, 255), outline=(20, 18, 24, 255))
        out.alpha_composite(im, (150, out.height - im.height - 6))
        out.alpha_composite(pole)
        out.crop(out.getbbox()).save(A + "hv_boss_hrafnir.png")
    if not os.path.exists(A + "th_boss_ulfgrim.png"):
        big = made("th_berserker", BLOOD, .55, 1.0)
        out = pile([(_barrel(RUST, .75), 100, 500, 190, False), (big, 270, 506, 490, False), (_barrel(BLOOD, .45), 430, 508, 170, False)], (520, 512))
        out.crop(out.getbbox()).save(A + "hv_boss_ulfgrim.png")


def main():
    os.makedirs(OUT, exist_ok=True)
    adds()
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    stand_ins()
    for f in (mast, harpoon_gun, barrel_winch, tooth_ring, wall_chain, red_fall, gates, drum, doors, icons):
        f()


if __name__ == "__main__":
    main()
