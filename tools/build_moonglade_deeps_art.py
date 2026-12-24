#!/usr/bin/env python3
"""The Barrow Dens' beds and the Drowned Moon's chains, made out of pictures the game already had, and stand-in pictures for the three
dungeons' bosses until sheet MD1 (docs/caverns_art_prompts.md) is drawn. Anything already on disk is left alone, so the real ones stay.

    PYTHONPATH=. python3 tools/build_moonglade_deeps_art.py [--again]
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
PROPS, C = ROOT / "assets/tiles/moonglade/props", ROOT / "assets/creatures"


def op(p):
    return Image.open(ROOT / p).convert("RGBA")


def tint(im, col, k=.45, bright=1.0, sat=1.0):
    im = ImageEnhance.Color(im).enhance(sat)
    a = np.asarray(im).astype(float)
    g = a[..., :3].mean(axis=2, keepdims=True) / 255
    a[..., :3] = np.clip((a[..., :3] * (1 - k) + g * np.array(col) * k * 1.6) * bright, 0, 255)
    return Image.fromarray(a.astype("uint8"))


def fit(im, w):
    im = im.crop(im.getbbox())
    return im.resize((int(w), max(1, int(im.height * w / im.width))), Image.LANCZOS)


def cot(w, turn=0, flip=False):
    im = fit(op("assets/buildings/mg_dream_cot.png"), w)
    im = im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
    return im.rotate(turn, expand=True, resample=Image.BICUBIC)


def bed_pile():
    o, r = Image.new("RGBA", (420, 420)), random.Random(5)
    for x, y, t, f in ((20, 215, 0, 0), (190, 225, 6, 1), (105, 150, -9, 0), (30, 90, 12, 1), (175, 95, -14, 0), (105, 20, 5, 1)):
        o.alpha_composite(cot(200, t, f), (x, y))
    return o.crop(o.getbbox())


def bed_door(size=760):
    """The door: two posts and a lintel of beds, and moonlight where the way through would be."""
    o = Image.new("RGBA", (size, size))
    glow = Image.new("RGBA", o.size)
    ImageDraw.Draw(glow).rounded_rectangle((215, 170, 545, 735), 150, fill=(214, 232, 255, 235))
    o.alpha_composite(glow.filter(ImageFilter.GaussianBlur(16)))
    dark = Image.new("RGBA", o.size)
    ImageDraw.Draw(dark).rounded_rectangle((350, 190, 410, 735), 30, fill=(24, 30, 62, 235))
    o.alpha_composite(dark.filter(ImageFilter.GaussianBlur(7)))
    r = random.Random(9)
    for y in range(560, 60, -92):
        for x, f in ((8, 0), (512, 1)):
            o.alpha_composite(cot(228, r.uniform(-12, 12), f), (x + r.randint(-6, 8), y))
    for i, x in enumerate((40, 200, 350, 480)):
        o.alpha_composite(cot(226, r.uniform(-14, 14), i % 2), (x, 34 + (18 if i in (0, 3) else 0)))
    o.alpha_composite(cot(250, 3), (250, 0))
    return o.crop(o.getbbox())


def huddle():
    files = sorted((ROOT / "assets/npcs/night_elf").rglob("down.png")) + sorted((ROOT / "assets/npcs/human").rglob("down.png"))[:12] \
        + sorted((ROOT / "assets/npcs/tauren").rglob("down.png"))[:4]
    r = random.Random(19)
    r.shuffle(files)
    o, k = Image.new("RGBA", (620, 560)), 0
    for row, n in enumerate((4, 5, 5, 5)):
        for i in range(n):
            im = fit(Image.open(files[k % len(files)]).convert("RGBA"), 118)
            k += 1
            im = tint(im, (150, 170, 230), .42, .66 + .1 * row).rotate(r.uniform(-7, 7), expand=True, resample=Image.BICUBIC)
            o.alpha_composite(im, (int(48 + (i + (.5 if n == 4 else 0)) * 100 + r.randint(-9, 9)), 12 + row * 92 + r.randint(-8, 8)))
    return o.crop(o.getbbox())


def moon(face=True):
    n, r = 640, np.random.RandomState(4)
    yy, xx = np.mgrid[0:n, 0:n]
    d = np.hypot(xx - 320, yy - 320)
    base = sum(np.asarray(Image.fromarray((r.rand(k, k) * 255).astype("uint8")).resize((n, n), Image.BICUBIC)).astype(float) / 255 * a
               for k, a in ((5, .45), (13, .3), (40, .15), (110, .1)))
    lit = np.clip(1.12 - np.hypot(xx - 250, yy - 240) / 620, .3, 1.1)
    v = (150 + 105 * base) * lit
    img = np.dstack([v * .92, v * .97, np.clip(v * 1.10, 0, 255), np.clip((262 - d) * 40, 0, 255)]).clip(0, 255).astype("uint8")
    im = Image.fromarray(img, "RGBA")
    dr = ImageDraw.Draw(im)
    rr = random.Random(7)
    for _ in range(16):
        a, q, s = rr.uniform(0, 6.28), rr.uniform(120, 225), rr.randint(10, 30)
        x, y = 320 + q * math.cos(a), 320 + q * math.sin(a)
        dr.ellipse((x - s, y - s * .8, x + s, y + s * .8), fill=(118, 128, 152, 120), outline=(228, 236, 250, 160), width=2)
    for a in (0.4, 2.1, 3.6, 5.2):                                  # the cracks
        x, y = 320 + 250 * math.cos(a), 320 + 250 * math.sin(a)
        for _ in range(9):
            nx, ny = x + (320 - x) * .14 + rr.uniform(-16, 16), y + (320 - y) * .14 + rr.uniform(-16, 16)
            dr.line((x, y, nx, ny), fill=(30, 40, 76, 255), width=5)
            x, y = nx, ny
    if face:
        f = fit(tint(op("assets/creatures/ad_priestess.png"), (190, 205, 240), .9, 1.12, .1), 800)
        h = f.crop((int(f.width * .33), 0, int(f.width * .72), int(f.width * .42))).resize((250, 270), Image.LANCZOS)
        m = Image.new("L", h.size)
        ImageDraw.Draw(m).ellipse((30, 26, 220, 246), fill=185)
        h.putalpha(Image.fromarray(np.minimum(np.asarray(m.filter(ImageFilter.GaussianBlur(22))), np.asarray(h.split()[3]))))
        im.alpha_composite(h, (195, 175))
    for (x0, y0, x1, y1) in ((60, 210, 590, 430), (90, 470, 560, 180)):       # what's left of the chains
        n_ = 26
        for i in range(n_):
            if i in (11, 12, 13):
                continue
            x, y = x0 + (x1 - x0) * i / n_, y0 + (y1 - y0) * i / n_
            dr.ellipse((x - 13, y - 9, x + 13, y + 9), outline=(38, 44, 66, 255), width=8)
            dr.ellipse((x - 12, y - 8, x + 12, y + 8), outline=(206, 214, 232, 255), width=4)
    return im.crop(im.getbbox())


def _noise(n, seed, waves):
    """Seamless: every octave's small picture is wrapped before it's stretched."""
    r, out = np.random.RandomState(seed), np.zeros((n, n))
    for k, a in waves:
        g = r.rand(k, k)
        g = np.pad(g, 3, mode="wrap")
        m = n * (k + 6) // k
        big = np.asarray(Image.fromarray((g * 255).astype("uint8")).resize((m, m), Image.BICUBIC)).astype(float) / 255
        o = 3 * n // k
        out += a * big[o:o + n, o:o + n]
    return out


def _spots(img, seed, count, sizes, draw):
    """Round things that wrap at the edges, so they never get cut off."""
    n, r = img.width, random.Random(seed)
    for _ in range(count):
        x, y, s = r.uniform(0, n), r.uniform(0, n), r.uniform(*sizes)
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                draw(ImageDraw.Draw(img, "RGBA"), x + dx, y + dy, s, r.random() if dx == dy == -n else .5)
    return img


def night_sky():
    n = 512
    v = _noise(n, 21, ((3, .5), (6, .3), (14, .2)))
    im = Image.fromarray(np.dstack([14 + 46 * v ** 2, 16 + 34 * v ** 2, 52 + 92 * v ** 1.5]).clip(0, 255).astype("uint8"))

    def star(d, x, y, s, _q):
        d.ellipse((x - s * 2.4, y - s * 2.4, x + s * 2.4, y + s * 2.4), fill=(150, 170, 255, 40))
        d.ellipse((x - s, y - s, x + s, y + s), fill=(235, 240, 255, 255))
    return _spots(_spots(im, 3, 150, (.6, 1.5), star), 4, 14, (1.8, 3.0), star).convert("RGBA")


def moon_rock(dark=False):
    n = 512
    v = _noise(n, 31 + dark, ((4, .35), (9, .3), (24, .2), (90, .15)))
    b = (92, 98, 116) if dark else (176, 182, 196)
    im = Image.fromarray(np.dstack([b[0] + 70 * v, b[1] + 70 * v, b[2] + 66 * v]).clip(0, 255).astype("uint8"))

    def crater(d, x, y, s, _q):
        d.ellipse((x - s, y - s * .8, x + s, y + s * .8), fill=(70, 78, 104, 46), outline=(255, 255, 255, 60), width=2)
        d.arc((x - s, y - s * .8, x + s, y + s * .8), 180, 330, fill=(50, 56, 84, 120), width=max(2, int(s / 6)))
    return _spots(im, 8 + dark, 34, (5, 20), crater).convert("RGBA")


def floater():
    o = Image.new("RGBA", (420, 420))
    o.alpha_composite(tint(cot(400), (150, 230, 160), .25), (8, 110))
    man = fit(op(str(next(p for p in sorted((ROOT / "assets/npcs/human").rglob("down.png")) if "male" in str(p)).relative_to(ROOT))), 130)
    o.alpha_composite(tint(man, (170, 235, 180), .3).rotate(74, expand=True, resample=Image.BICUBIC), (95, 105))
    return o.crop(o.getbbox())


def cr(name, col=None, k=.45, bright=1.0, sat=1.0):
    im = op(f"assets/creatures/{name}.png")
    return tint(im, col, k, bright, sat) if col else im


GREEN, MOON, DEEP = (110, 215, 120), (190, 210, 250), (70, 110, 190)
BG = ROOT / "assets/backgrounds"


def mirrored():
    """Moonglade's own backdrop, back to front and a little too green."""
    im = op("assets/backgrounds/fantasy_forest/s1_02.png").transpose(Image.FLIP_LEFT_RIGHT)
    return tint(im, (150, 225, 170), .3, 1.12)


def drowned_hall():
    return tint(op("assets/backgrounds/cb_cistern_grotto/" + sorted(p.name for p in (BG / "cb_cistern_grotto").iterdir())[0]), (165, 195, 245), .82, .74, .5)


def the_full(w=1920, h=1080):
    """Standing on the moon at the bottom of a lake."""
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    edge = 400 + ((xx - w / 2) / (w / 2)) ** 2 * 46                     # the floor curves away from you
    n = _noise(1024, 77, ((3, .5), (7, .3), (15, .2)))
    sky = n[(yy * .8).astype(int) % 1024, (xx * .5 + yy * .15).astype(int) % 1024]
    beams = np.clip(np.sin(xx / 97 + sky * 5) * .5 + .5, 0, 1) ** 4 * np.clip(1 - yy / 460, 0, 1)
    out = np.dstack([10 + 26 * sky + 60 * beams, 22 + 52 * sky + 92 * beams, 58 + 92 * sky + 100 * beams])
    rock = np.asarray(moon_rock().convert("RGB")).astype(float)
    d = np.clip(yy - edge, 1, None)
    z = 260 / (d + 34)
    u, v = ((xx - w / 2) * z * .55).astype(int) % 512, (z * 900).astype(int) % 512
    lit = np.clip(.62 + d / 1100 + .22 * np.exp(-((xx - w / 2) / 620) ** 2), 0, 1.12)[..., None]
    out = np.where((yy > edge)[..., None], rock[v, u] * lit * np.array([.95, .98, 1.05]), out)
    glow = np.exp(-((yy - edge) / 46) ** 2)[..., None]
    out = out * (1 - glow * .5) + np.array([205, 224, 255]) * glow * .5
    im = Image.fromarray(out.clip(0, 255).astype("uint8")).convert("RGBA").filter(ImageFilter.GaussianBlur(1.1))
    anchor = tint(op("assets/buildings/kh_chain_anchor.png"), MOON, .7, .8, .2)
    for x, y, k, f in ((60, 210, 470, 0), (1430, 190, 500, 1), (430, 330, 190, 1), (1290, 335, 180, 0)):
        a = fit(anchor, k)
        im.alpha_composite(a.transpose(Image.FLIP_LEFT_RIGHT) if f else a, (x, y))
    return im


GROUND = ROOT / "assets/tiles/moonglade/ground"
MADE = {
    BG / "mg_empty_glade/0.png": mirrored, BG / "mg_drowned_moon/0.png": drowned_hall, BG / "mg_the_full/0.png": the_full,
    GROUND / "mg_night_sky.png": night_sky, GROUND / "mg_moon_rock.png": moon_rock, GROUND / "mg_moon_sea.png": lambda: moon_rock(True),
    PROPS / "md_bed_pile.png": bed_pile, PROPS / "md_bed_door.png": bed_door,
    PROPS / "md_bed_left.png": lambda: cot(300, 0, True), PROPS / "md_bed_askew.png": lambda: cot(300, 13),
    PROPS / "md_silver_chain.png": lambda: tint(op("assets/tiles/sky/props/sk_sky_chain.png"), MOON, .85, 1.1, .1),
    PROPS / "md_chain_anchor.png": lambda: tint(op("assets/buildings/kh_chain_anchor.png"), MOON, .7, 1.05, .2),
    # the bosses, until MD1
    C / "md_boss_thornwake.png": lambda: cr("dm_eventide_guard", GREEN, .35, .85),
    C / "md_boss_bristle.png": lambda: cr("fe_ironfur_bear", (130, 170, 90), .4, .9),
    C / "md_boss_nineteen.png": huddle,
    C / "md_boss_hollin.png": lambda: cr("dm_boss_tendris", (190, 150, 100), .35),
    C / "md_boss_nurse.png": lambda: cr("pl_darrowshire_ghost", (245, 245, 255), .8, 1.25, .2),
    C / "md_boss_duskmantle.png": lambda: cr("dm_boss_ilthalas", (170, 150, 230), .4),
    C / "md_boss_door.png": bed_door,
    C / "md_boss_lake.png": lambda: cr("cs_water_wisp", (90, 190, 180), .35),
    C / "md_boss_went_back.png": floater,
    C / "md_boss_long_way.png": lambda: cr("hb_dreamed_serpent", (190, 170, 110), .6),
    C / "md_boss_ysolde.png": lambda: cr("az_blue_dragonspawn", GREEN, .8),
    C / "md_boss_garden.png": lambda: cr("dm_whip_lasher", (230, 200, 120), .2),
    C / "md_boss_remulos.png": lambda: cr("hb_blackstone_sentinel", GREEN, .35, 1.25),
    C / "md_boss_moondream.png": lambda: cr("cs_station_keeper_shade" if (C / "cs_station_keeper_shade.png").exists() else "az_ghost_handmaiden",
                                            (225, 235, 255), .75, 1.2, .2),
    C / "md_boss_stair_keeper.png": lambda: cr("cw_founder_statue", DEEP, .75, .62, .2),
    C / "md_boss_fish.png": lambda: cr("abyss_trench_hagfish", (235, 235, 245), .7, 1.15, .2),
    C / "md_boss_ilsaveth.png": lambda: cr("az_ghost_noble", MOON, .5, 1.1),
    C / "md_boss_mirror.png": lambda: cr("cs_mirror_shade", MOON, .6, 1.05),
    C / "md_boss_tide_engine.png": lambda: cr("cs_lens_warden", MOON, .7, 1.0, .5),
    C / "md_boss_guest.png": lambda: cr("tentacle_horror_1", (70, 80, 160), .6, .8),
    C / "md_boss_other_moon.png": moon,
    # and who else is in there
    C / "md_sleepwalker.png": lambda: cr("nightelf_sentinel", (150, 165, 220), .45, .85),
    C / "md_sleepwalker_b.png": lambda: tint(op(str(sorted((ROOT / "assets/npcs/human").rglob("down.png"))[9].relative_to(ROOT))), (150, 170, 230), .45, .85),
    C / "md_dream_hound.png": lambda: cr("cs_mist_prowler", GREEN, .75, 1.05),
    C / "md_drowned_sentinel.png": lambda: cr("az_ghost_guard", (90, 150, 190), .5, .85),
    C / "md_low_bear.png": lambda: cr("bear_2", (110, 130, 200), .35, 1.1),
    C / "md_bedside_shade.png": lambda: cr("az_ghost_tormented", (120, 110, 190), .55, .8),
    C / "md_pillow_root.png": lambda: cr("hb_root_lasher", (150, 170, 120), .4),
    C / "md_dreamt_stag.png": lambda: cr("cs_sap_stag", GREEN, .45),
    C / "md_dreamt_treant.png": lambda: cr("cs_grove_treant", GREEN, .55),
    C / "md_drowsing_drake.png": lambda: cr("dragon_whelp", (90, 200, 110), .55, 1.1),
    C / "md_pollen_thought.png": lambda: cr("cs_pollen_wisp", (170, 235, 120), .5),
    C / "md_empty_robe.png": lambda: cr("az_ghost_arcanist", (150, 220, 160), .55),
    C / "md_lock_warden.png": lambda: cr("cs_sluice_construct", MOON, .6, .9, .4),
    C / "md_moonwater.png": lambda: cr("elemental_water", MOON, .55, 1.05),
    C / "md_blind_eel.png": lambda: cr("ps_bog_eel", (235, 235, 245), .75, 1.4, .2),
    C / "md_drowned_novice.png": lambda: cr("az_ghost_handmaiden", (100, 160, 200), .5, .9),
    C / "md_pale_crayfish.png": lambda: cr("cs_pool_crayfish", (240, 240, 250), .7, 1.1, .2),
}

from install_caverns_art import MD  # noqa: E402  (Kyle's sheet MD1, 24 Dec 2026: these are drawn now, so they're never made again)
MADE = {p: m for p, m in MADE.items() if p.stem not in MD}

if __name__ == "__main__":
    n = 0
    for path, make in MADE.items():
        if path.exists() and "--again" not in sys.argv:
            continue
        im = make()
        if BG in path.parents:
            path.parent.mkdir(exist_ok=True)
            im = im.convert("RGB")
        else:
            im.thumbnail((512, 512))
        im.save(path)
        n += 1
    print(n, "pictures made")
