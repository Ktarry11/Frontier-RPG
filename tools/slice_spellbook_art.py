#!/usr/bin/env python3
"""Kyle's spellbook art of 24 Dec 2026 (SB1 the book, SB2 the desk, SB3 the pieces, SB4 a drawing for each class, and the Witch
Hunter's by itself), cut into assets/ui/spellbook.

    PYTHONPATH=.:tools python3 tools/slice_spellbook_art.py BOOK.png DESK.png PIECES.png DRAWINGS.png WITCH_HUNTER.png
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

from slice_silithus_sheets import key

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/ui/spellbook"
W, H = 1106, 546                                      # ui/screens/skills_screen.SkillsScreen.BOOK
CLASSES = ["mage", "warlock", "priest", "paladin", "druid", "shaman", "hunter", "rogue", "warrior", "necromancer", "pyromancer", "cultist",
           "starcaller", "sun_cleric", "tinker", "runemaster", "stormbringer", "bloodmage", "tideweaver", "venomancer", "reaper",
           "chronomancer", "primalist", "barbarian", "witch_doctor", "felsworn", "knight_of_xoroth", "templar", "ranger", "guardian"]
#: name -> its box on SB3, by eye
PIECES = {"tab_open": (20, 55, 300, 145), "tab": (335, 55, 612, 145), "tab_hover": (648, 55, 925, 145), "frame": (45, 370, 270, 590), "frame_open": (358, 370, 583, 590),
          "frame_later": (672, 370, 897, 590), "turn_back": (80, 640, 235, 785), "turn_on": (393, 640, 550, 785), "box": (715, 648, 850, 780), "box_ticked": (1030, 648, 1168, 780),
          "flourish": (15, 845, 372, 925), "corner": (795, 818, 960, 960), "slot": (18, 1008, 190, 1182), "slot_lit": (225, 1018, 381, 1174), "seal": (1050, 1000, 1240, 1190)}


def ink(im, size):
    """A drawing off white paper: its darkness is how much ink there is."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    al = np.clip((245 - a.mean(-1)) / 170, 0, 1)
    al[al < 0.04] = 0
    ys, xs = np.where(al > 0.3)
    al = al[max(0, ys.min() - 4):ys.max() + 5, max(0, xs.min() - 4):xs.max() + 5]
    out = np.zeros((*al.shape, 4), np.uint8)
    out[..., :3] = (74, 44, 24)
    out[..., 3] = (al * 255).astype(np.uint8)
    im = Image.fromarray(out)
    im.thumbnail((size, size), Image.LANCZOS)
    return im


def main():
    book, desk, pieces, drawings, hunter = sys.argv[1:6]
    OUT.mkdir(parents=True, exist_ok=True)
    im = Image.fromarray(key(Image.open(book)))
    im = im.crop(im.getbbox())
    im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    over, h0, soft = im.height - H, 210, 110            # the page is taller than ours: the middle's folded away where it's only paper
    t = np.clip((np.arange(H) - h0) / soft, 0, 1)
    t = (t * t * (3 - 2 * t))[:, None, None]
    top, low = a[:H], a[over:over + H]
    a = top * (1 - t) + low * t
    # the leather's the only grey thing on it: its own layer, so every class can have it in their colour
    rgb = a[..., :3]
    sat = rgb.max(-1) - rgb.min(-1)
    yy, xx = np.mgrid[0:H, 0:W]
    rim = (xx < 22) | (xx > W - 22) | (yy < 30) | (yy > H - 22)
    lea = np.clip((34 - sat) / 14, 0, 1) * rim * (rgb.mean(-1) < 170)
    grey = np.clip(rgb.mean(-1) * 2.1, 0, 255)
    Image.fromarray(np.dstack([grey] * 3 + [lea * a[..., 3]]).clip(0, 255).astype(np.uint8)).save(OUT / "leather.png")
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(OUT / "book.png")
    Image.open(desk).convert("RGB").resize((1280, 720), Image.LANCZOS).save(ROOT / "assets/ui/backgrounds/spell_desk.jpg", quality=93)
    sheet = Image.fromarray(key(Image.open(pieces)))
    for n, box in PIECES.items():
        p = sheet.crop(box)
        p.crop(p.getbbox()).save(OUT / f"{n}.png")
    d = Image.open(drawings)
    w = d.width
    # a cell is every stroke whose middle's nearest its row: the rows aren't even, and a spear pokes into the next one
    g = np.asarray(d.convert("L"))
    lab, n = ndi.label(ndi.binary_dilation(g < 215, iterations=5))
    mids = ndi.center_of_mass(lab > 0, lab, range(1, n + 1))
    rows = [130, 372, 605, 838, 1085]
    where = [(min(range(5), key=lambda r: abs(rows[r] * w / 1254 - y)), int(x * 6 / w)) for y, x in mids]
    for i, c in enumerate(CLASSES):
        mine = np.isin(lab, [k + 1 for k in range(n) if where[k] == divmod(i, 6)])
        ink(Image.fromarray(np.where(mine, g, 255).astype(np.uint8)), 300).save(OUT / f"class_{c}.png")
    ink(Image.open(hunter), 300).save(OUT / "class_witch_hunter.png")
    print(len(list(OUT.glob("*"))), "files")


if __name__ == "__main__":
    main()
