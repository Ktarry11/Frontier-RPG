#!/usr/bin/env python3
"""The Drowned Cathedral's art (docs/drowned_cathedral_brief.md): roofs to walk about on, and the tops of buildings that we already had, coming up out of black water.

    python3 tools/drowned_art.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from tools.petrified_art import turn  # noqa: E402

OUT = ROOT / "assets/tiles/drowned"
C, T, B = ROOT / "assets/creatures", ROOT / "assets/tiles", ROOT / "assets/buildings"
#: a roof: its shadow, its middle and its light
SLATE, CLAY, COPPER, LEAD, THATCH, MOSS = ((20, 26, 38), (74, 88, 110), (164, 184, 206)), ((58, 18, 12), (158, 72, 44), (236, 158, 110)), ((8, 50, 48), (56, 146, 126), (176, 232, 206)), ((26, 28, 34), (98, 104, 114), (190, 198, 208)), ((56, 38, 14), (164, 124, 58), (240, 210, 136)), ((22, 34, 16), (84, 108, 52), (182, 198, 122))
DEEP = ((2, 8, 10), (18, 62, 66), (120, 186, 178))


def find(n):
    for d in (B, T / "dungeon_props"):
        if (d / f"{n}.png").exists():
            return d / f"{n}.png"
    for f in sorted(T.glob(f"*/props/{n}.png")) + sorted(T.glob(f"*/{n}.png")):
        return f
    raise SystemExit(f"no picture called {n}")


def roof(stone, rows, seed, round_=True, wear=.16):
    """Rows of tiles, each lying over the one below it, and no two quite the same. It joins up with itself."""
    n, rng = 256, np.random.default_rng(seed)
    h = n // rows
    w = int(round(n / max(1, round(n / (h * (1.0 if round_ else 1.35))))))
    cols = n // w
    y, x = np.mgrid[0:n, 0:n]
    r = y // h
    xx = (x + (r % 2) * (w // 2)) % n
    c = np.minimum(xx // w, cols - 1)
    fx, fy = (xx - c * w) / w, (y - r * h) / h
    tone = rng.normal(0, 1, (rows + 1, cols + 1))[r % rows, c]
    drop = 1 - .42 * (2 * np.abs(fx - .5)) ** 2.4 if round_ else np.ones_like(fx)           # the bottom of a round tile's an arc
    g = .40 + .26 * fy + .075 * tone
    g = np.where(fy > drop, .13, g)
    g = np.where((np.abs(fx) < .045) & (fy < drop), g * .55, g)
    g = np.where((fy > drop - .12) & (fy <= drop), g + .16, g)
    lost = rng.random((rows + 1, cols + 1))[r % rows, c] < wear * .25
    g = np.where(lost, .10 + .05 * fy, g)
    from scipy import ndimage as ndi
    g = g + ndi.gaussian_filter(rng.normal(0, 1, (n, n)), 1.1, mode="wrap") * .10 + ndi.gaussian_filter(rng.normal(0, 1, (n, n)), 18, mode="wrap") * 1.1
    out = np.dstack([np.interp(g, (.05, .45, .9), [s[k] for s in stone]) for k in range(3)])
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def top(name, keep, width=None):
    """The top of a building, and the black water that it's standing in."""
    im = Image.open(find(name)).convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.crop((0, 0, im.width, int(im.height * keep)))
    im = im.crop(im.getbbox())
    k = 200 / max(im.size)
    im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32).copy()
    y = np.linspace(0, 1, im.height)[:, None]
    wet = np.clip((y - .68) * 3.4, 0, 1)[..., None]
    a[..., :3] = a[..., :3] * (1 - wet * .72) + np.array((14, 58, 60), np.float32) * wet * .72
    a[..., 3] *= np.clip((1 - y) * 9, 0, 1)
    W = Image.new("RGBA", (im.width + 44, im.height + 26), (0, 0, 0, 0))
    cx, by = W.width / 2, im.height - 2
    for j, (rx, al) in enumerate(((im.width * .60 + 10, 60), (im.width * .52 + 6, 110), (im.width * .46, 235))):
        ImageDraw.Draw(W).ellipse((cx - rx, by - 14 + j, cx + rx, by + 18 - j * 2), fill=(10, 30, 34, al) if j == 2 else None, outline=(120, 176, 172, al), width=2)
    W.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA"), (22, 0))
    return W


def chimney(stone, pots, smoke, seed):
    """A chimney with its fire lit, whoever's down there."""
    W = Image.new("RGBA", (110, 190), (0, 0, 0, 0))
    d = ImageDraw.Draw(W)
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = 24, 86, 92, 176
    for row in range(8):
        yy = y0 + row * 11
        for k in range(-1, 5):
            xa = x0 + k * 16 + (row % 2) * 8
            a, b = max(x0, xa), min(x1, xa + 15)
            if b - a > 2:
                t = rng.uniform(.75, 1.1) * (1.12 if a < 50 else .78)
                d.rectangle((a, yy, b, yy + 9), fill=tuple(int(min(255, v * t)) for v in stone[1]) + (255,))
    d.rectangle((x0 - 5, y0 - 8, x1 + 5, y0 + 2), fill=stone[2] + (255,), outline=stone[0] + (255,))
    for i in range(pots):
        cx = x0 + 12 + i * (62 - 24) / max(1, pots - 1) if pots > 1 else (x0 + x1) / 2
        d.polygon([(cx - 8, y0 - 8), (cx - 6, y0 - 28), (cx + 6, y0 - 28), (cx + 8, y0 - 8)], fill=(170, 86, 52, 255), outline=(60, 24, 14, 255))
        d.ellipse((cx - 7, y0 - 32, cx + 7, y0 - 25), fill=(40, 20, 14, 255), outline=(214, 130, 90, 255))
    if smoke:
        s = Image.new("RGBA", W.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(s)
        for j in range(9):
            r = 6 + j * 1.9
            sx, sy = 40 + j * 4 + 5 * np.sin(j * 1.1), y0 - 32 - j * 7
            sd.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(214, 218, 224, max(20, 150 - j * 15)))
        W.alpha_composite(s.filter(ImageFilter.GaussianBlur(3)))
    return W


PROPS = {
    "steeple_red": lambda: top("sc_bell_tower", .78), "steeple_grey": lambda: top("pf_chapel", .62), "steeple_blue": lambda: top("lh_chapel", .66), "steeple_dark": lambda: top("forsaken_shadow_chapel", .62), "spire_violet": lambda: top("bud_spire", .7), "spires_violet": lambda: top("bud_grand_spire", .66),
    "tower_top": lambda: top("di_ruined_tower", .7), "tower_broken": lambda: top("bud_ruined_tower", .72), "cottage_top": lambda: top("ek_village_chapel", .58),
    "chimney_brick": lambda: chimney(CLAY, 2, True, 3), "chimney_stone": lambda: chimney(LEAD, 3, True, 5), "chimney_cold": lambda: chimney(SLATE, 1, False, 7), "angel": lambda: Image.open(find("dw_rotted_angel")).convert("RGBA"),
}
GROUND = {"slate": (SLATE, 16, 11, True), "clay": (CLAY, 14, 12, True), "copper": (COPPER, 10, 13, False), "lead": (LEAD, 8, 14, False), "thatch": (THATCH, 20, 15, False), "mossy": (MOSS, 14, 16, True)}
#: creature: (from, stone or None, how much of it's left, how bright)
CREATURES = {
    "dummy": ("tf_bolted_scarecrow", ((44, 36, 28), (170, 146, 116), (250, 236, 212)), .1, 1.0), "hat_boss": ("cv_court_lady", ((34, 10, 40), (134, 66, 140), (255, 222, 240)), .15, 1.05), "gargoyle": ("pl_gargoyle", LEAD, .2, 1.05), "crow": ("cv_fever_bird", SLATE, .2, 1.0), "gull": ("cs_stormcrest_gull", LEAD, .35, 1.05), "eel": ("abyss_gulper_eel", DEEP, .25, 1.1), "pike": ("coral_old_hammerhead", DEEP, .25, 1.0), "jelly": ("sea_lagoon_jelly", DEEP, .35, 1.2),
    "parishioner": ("ps_fen_drowned", DEEP, .35, 1.1), "chorister": ("md_drowned_novice", DEEP, .35, 1.1), "warden": ("cv_drowned_keeper", DEEP, .35, 1.05), "lamp": ("kw_lamp_miner", DEEP, .4, 1.1), "mason": ("cs_moss_golem", LEAD, .3, 1.0), "slate_golem": ("golem_stone_2", SLATE, .15, 1.05),
    "copper_golem": ("golem_stone_4", COPPER, .15, 1.05), "gutter_rat": ("rat_plague_1", SLATE, .25, 1.1), "bell_boss": ("cs_boss_anchor_warden", COPPER, .25, 1.05), "organ_boss": ("md_boss_tide_engine", COPPER, .3, 1.05), "sexton_boss": ("rl_stitched_captain", DEEP, .35, 1.05), "bishop_boss": ("pl_boss_lich_magistrate", ((14, 40, 46), (120, 168, 160), (255, 250, 226)), .3, 1.05),
    "stone_boss": ("golem_stone_4", LEAD, .15, 1.0), "stair_boss": ("cs_boss_anchor_warden", ((30, 24, 14), (168, 140, 92), (255, 240, 200)), .2, 1.05), "answer_boss": ("sea_rare_the_long_lantern", DEEP, .4, 1.15), "choir_boss": ("vh_boss_tomb_choir", DEEP, .35, 1.15), "rare_cock": ("cw_gilded_peafowl", COPPER, .25, 1.1), "rare_heron": ("sb_drowned_harpy", LEAD, .3, 1.1), "rare_kraken": ("coral_garden_octopus", DEEP, .25, 1.05),
}


def main():
    for d in ("props", "ground"):
        (OUT / d).mkdir(parents=True, exist_ok=True)
    for n, make in PROPS.items():
        make().save(OUT / "props" / f"dn_{n}.png")
    for n, (stone, rows, seed, rnd) in GROUND.items():
        roof(stone, rows, seed, rnd).save(OUT / "ground" / f"dn_{n}.png")
    made = 0
    for n, (src, stone, keep, gain) in CREATURES.items():
        f = C / f"{src}.png"
        if not f.exists():
            print("missing", src)
            continue
        if stone:
            turn(Image.open(f).convert("RGBA"), stone, keep, gain).save(C / f"dn_{n}.png")
            made += 1
    #: the floor of the cathedral, and the colors that fall on it through the windows
    flag = Image.open(T / "caelora/ground/cs_cellar_flags.png").convert("RGBA").resize((256, 256))
    for n, st in {"flag": ((8, 26, 30), (62, 112, 116), (190, 226, 218)), "flag_dark": ((4, 14, 18), (34, 66, 74), (130, 176, 174)), "light_red": ((70, 6, 14), (214, 54, 58), (255, 190, 170)), "light_gold": ((86, 48, 4), (240, 178, 56), (255, 246, 190)),
                  "light_blue": ((8, 20, 90), (62, 108, 236), (200, 222, 255)), "light_green": ((4, 60, 30), (56, 190, 110), (206, 255, 214)), "dry": ((44, 32, 20), (150, 126, 96), (236, 220, 190))}.items():
        turn(flag, st, .12).convert("RGB").save(OUT / "ground" / f"dn_{n}.png")
    E = T / "cave_entrances"
    top("sc_bell_tower", 1.0).save(E / "ent_dn_tower.png")
    Image.open(find("rowboat_wreck")).convert("RGBA").save(E / "ent_dn_boat.png")
    turn(Image.open(find("vz_flooded_stair")).convert("RGBA"), LEAD, .4).save(E / "ent_dn_font.png")
    turn(Image.open(find("fz_down_stair")).convert("RGBA"), THATCH, .4).save(E / "ent_dn_attic.png")
    print(len(PROPS), "props,", len(GROUND), "grounds,", made, "creatures")


if __name__ == "__main__":
    main()
