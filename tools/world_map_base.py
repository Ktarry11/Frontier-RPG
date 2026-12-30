#!/usr/bin/env python3
"""The underpaintings for the continent paintings: every zone's own map laid in its place, joined up into one land with a coast, so that a painter can go over the top of it and everything stays where it is.

    PYTHONPATH=. python3 tools/world_map_base.py [kalimdor|eastern_kingdoms|caelora|caverns|far_shores|thunvald]

Kyle, 27 Dec 2026: "Now that the maps are all in....I think we should get the real continental maps. As art". The old guides (tools/world_map_guides.py) laid the zones down as blocks with their cliff frames on, and a painter copies the blocks. Here:
  - the frame round each map's cut off and what's inside is spread to its edges, and neighbors run into one another
  - the gaps between zones on the same land are filled with the country on either side, and the coast's ragged
  - a sea that runs off the edge of a map is the same sea as outside
  - what's underground isn't on it (the game lays those over the top in frames of their own: ui/world_map_view.py)
Writes assets/ui/world_map/guides/<continent>_base.png, in the exact shape of the game's own map, and _named.png with the names on for reading the prompt by. Hidden zones aren't in the data, so they're never here.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/ui/world_map/guides"
LONG = 2048
#: land that stands by itself in the sea, and isn't joined to anything
ALONE = {"Echo Isles", "Duskfall Woods", "Amberleaf Glade", "Zeppelin Tower", "Malachar", "Wendway", "The Old Herd", "Madderfell", "Ossara", "The Ashen Reach", "Tempest Shallows", "Rootwater Isle", "The Lower Boughs", "The Middle Boughs", "The Upper Boughs", "The Cloudbreak", "The Crossing", "The Bloodsail Anchorage",
         "Under the Wave", "The Standing Sea", "Grom'gol Zeppelin Tower", "Undercity Zeppelin Tower", "Vespermere", "The Quiet Kingdom", "The Winter Ground", "Fenris Isle"}
#: the ones that are all of one piece, water and all
WHOLE = {"Kvernfoss", "Barskog", "Nordglim", "Hjarteslag", "Holmgang", "Tordenvik", "Dypnatt", "Isbrodd", "Malachar", "The Standing Sea", "Vespermere", "The Winter Ground", "The Wandering Wood"}
#: country that nobody's built yet, so that a continent's one piece: (x, y) on the map's own canvas
#: Thunvald's is its whole outline: one island, with no holes in it (Kyle, 30 Dec 2026: "So why is the entire T2 island not one complete map and it has gaps bro?")
UNBUILT = {"thunvald": [[(1050, 55), (1230, 45), (1398, 62), (1410, 360), (1360, 490), (1285, 590), (1275, 700), (1322, 820), (1480, 920), (1578, 995), (1582, 1265), (1490, 1340), (1350, 1410), (1300, 1540), (1296, 1775), (1160, 1805), (1025, 1830), (1012, 1942), (712, 1942), (698, 1775), (560, 1754), (400, 1748), (405, 1630), (390, 1510), (415, 1400), (310, 1340), (132, 1296), (130, 1020), (148, 760), (132, 480), (300, 435), (440, 380), (620, 360), (728, 252), (890, 242), (1020, 240)]],
"eastern_kingdoms": [[(1010, 1350), (1140, 1470), (1350, 1500), (1350, 2270), (1190, 2340), (1050, 2270), (950, 2040), (815, 1870), (720, 1680), (750, 1560), (900, 1470)]]}
JOIN = {"kalimdor": 62, "eastern_kingdoms": 64, "thunvald": 70}
#: the sea floor: Pearlwatch is the only dry land there is, and it goes down from there. (x, y, how dark) on the map's own canvas
DEPTHS = ((90, 70, 1.12), (240, 200, 1.04), (430, 210, .92), (540, 340, .80), (560, 480, .70), (590, 620, .62), (750, 610, .60), (580, 760, .50), (850, 800, .34), (874, 960, .22), (1080, 1050, .16), (0, 1050, .34), (1080, 0, .62), (0, 400, .74))
SEA = {"thunvald": ((196, 208, 226), (236, 236, 232)), "kalimdor": ((24, 58, 92), (52, 116, 142)), "eastern_kingdoms": ((24, 54, 88), (50, 108, 136)), "caelora": ((206, 214, 228), (238, 232, 218)), "caverns": ((14, 14, 34), (50, 44, 92)), "far_shores": ((16, 78, 104), (44, 140, 152))}


def wobble(h, w, seed, size, power):
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32)
    for k, s in enumerate((size, size / 2.2, size / 5)):
        n = rng.standard_normal((int(h / s) + 3, int(w / s) + 3)).astype(np.float32)
        out += cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC) * power / (1.7 ** k)
    return out


def spread(img, wt):
    """Fill where there's nothing with what's round it, from the nearest outward."""
    levels = [(img * wt[..., None], wt)]
    while min(levels[-1][1].shape) > 4:
        a, b = levels[-1]
        levels.append((cv2.pyrDown(a), cv2.pyrDown(b)))
    a, b = levels[-1]
    cur = a / np.maximum(b, 1e-5)[..., None]
    for a, b in reversed(levels[:-1]):
        cur = cv2.pyrUp(cur, dstsize=(b.shape[1], b.shape[0]))
        k = np.clip(b, 0, 1)[..., None]
        cur = cur * (1 - k) + a / np.maximum(b, 1e-5)[..., None] * k
    return cur


def seabed(c, baked):
    """The Farshore's sea: one floor under water, every map run into the next, and it gets darker the further down that you go."""
    W, H = c["size"]
    s = LONG / max(W, H)
    w, h = round(W * s), round(H * s)
    img, wt, names = np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32), []
    for name, (x, y) in c["zones"].items():
        b = baked["zones"][name]
        t = np.asarray(Image.open(ROOT / "assets/ui/zone_maps" / (Path(b["thumb"]).stem + ".webp")).convert("RGB")).astype(np.float32)
        m = round(min(t.shape[:2]) * .05)
        x0, y0, x1, y1 = (round(v * s) for v in (x, y, x + b["w"], y + b["h"]))
        ww, hh = x1 - x0, y1 - y0
        t = cv2.resize(t[m:-m, m:-m], (ww, hh), interpolation=cv2.INTER_AREA)
        yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        near = np.minimum(np.minimum(xx, ww - 1 - xx), np.minimum(yy, hh - 1 - yy)) + wobble(hh, ww, len(names), 40, 7.0)
        k = np.clip(near / (min(ww, hh) * .14), .02, 1)
        k = k * k * (3 - 2 * k)
        img[y0:y1, x0:x1] += (t * 1.1 + 8) * k[..., None]
        wt[y0:y1, x0:x1] += k
        names.append((name, (x0 + x1) // 2, (y0 + y1) // 2))
    col = spread(img / np.maximum(wt, 1e-5)[..., None], np.clip(wt, 0, 1))
    far = cv2.distanceTransform((wt < .5).astype(np.uint8), cv2.DIST_L2, 5) + wobble(h, w, 9, 90, 14)
    q = np.clip((far - 8) / 78, 0, 1)[..., None]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    num, den = 0, 0
    for x, y, v in DEPTHS:
        k = 1 / (((xx - x * s) ** 2 + (yy - y * s) ** 2) + 900) ** 1.3
        num, den = num + k * v, den + k
    dark = (num / den)[..., None]
    d, sh = (np.array(v, np.float32) for v in SEA["far_shores"])
    water = (sh * dark + d * (1 - dark)) * np.clip(dark * 1.25, .16, 1.2)
    pic = np.where(wt[..., None] > .5, col, col * (1 - q) + water * q)
    pic = pic * np.clip(.52 + .62 * dark, .5, 1.05) + water * .08
    return Image.fromarray(np.clip(pic, 0, 255).astype(np.uint8)), names


def paint(cid, c, baked):
    if cid == "far_shores":
        return seabed(c, baked)
    W, H = c["size"]
    s = LONG / max(W, H)
    w, h = round(W * s), round(H * s)
    sky = cid in ("caelora", "caverns")
    img, wt = np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32)
    main, isles, wet, names = np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8), np.zeros((h, w), np.uint8), []
    for name, (x, y) in c["zones"].items():
        b = baked["zones"].get(name)
        f = b and ROOT / "assets/ui/zone_maps" / (Path(b["thumb"]).stem + ".webp")
        if not b or not f.exists():
            continue
        x0, y0, x1, y1 = (round(v * s) for v in (x, y, x + b["w"], y + b["h"]))
        t = np.asarray(Image.open(f).convert("RGB")).astype(np.float32)
        th, tw = t.shape[:2]
        if sky:
            bg = np.median(np.concatenate([t[0], t[-1], t[:, 0], t[:, -1]]), 0)
            land = (np.abs(t - bg).max(2) > 26).astype(np.uint8)
            land = cv2.morphologyEx(land, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        else:
            m = round(min(th, tw) * .065)
            t = t[m:th - m, m:tw - m]
            blue = ((t[..., 2] > t[..., 0] + 14) & (t[..., 1] > t[..., 0] + 6) & (t.sum(2) > 90)).astype(np.uint8)
            blue *= name not in WHOLE
            blue = cv2.morphologyEx(blue, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
            pad = cv2.copyMakeBorder(blue, 1, 1, 1, 1, cv2.BORDER_REPLICATE)
            n, lab, st, _ = cv2.connectedComponentsWithStats(pad)
            edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
            out = np.isin(lab, [k for k in edge if st[k, cv2.CC_STAT_AREA] > pad.size * .03 and pad[lab == k][0]]).astype(np.uint8)[1:-1, 1:-1]
            land = 1 - out
        ww, hh = x1 - x0, y1 - y0
        t = cv2.resize(t, (ww, hh), interpolation=cv2.INTER_AREA)
        land = cv2.resize(land.astype(np.float32), (ww, hh), interpolation=cv2.INTER_AREA) > .5
        yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
        near = np.minimum(np.minimum(xx, ww - 1 - xx), np.minimum(yy, hh - 1 - yy)) + wobble(hh, ww, len(names), 26, 3.0)
        k = np.clip(near / (min(ww, hh) * (.02 if sky else .10)), .02, 1) * land
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
        cut = np.s_[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        img[Y0:Y1, X0:X1] += t[cut] * k[cut][..., None]
        wt[Y0:Y1, X0:X1] += k[cut]
        (isles if name in ALONE or sky else main)[Y0:Y1, X0:X1] |= land[cut].astype(np.uint8)
        wet[Y0:Y1, X0:X1] |= (~land[cut]).astype(np.uint8)
        names.append((name, (x0 + x1) // 2, (y0 + y1) // 2))
    for poly in UNBUILT.get(cid, ()):
        cv2.fillPoly(main, [np.int32([(x * s, y * s) for x, y in poly])], 1)
    land = main.astype(np.float32)
    if not sky:
        r = JOIN[cid]
        ball = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        big = cv2.copyMakeBorder(main, 2 * r, 2 * r, 2 * r, 2 * r, cv2.BORDER_CONSTANT)
        joined = cv2.morphologyEx(big, cv2.MORPH_CLOSE, ball)[2 * r:-2 * r, 2 * r:-2 * r]
        joined[(wet > 0) & (main == 0)] = 0
        n, lab, st, _ = cv2.connectedComponentsWithStats(1 - joined)          # no puddles left between the maps
        for i in range(1, n):
            x, y, ww, hh = st[i, :4]
            if x and y and x + ww < w and y + hh < h and st[i, cv2.CC_STAT_AREA] < 60000 and not (wet[lab == i] > 0).mean() > .3:
                joined[lab == i] = 1
        land = joined.astype(np.float32)
        gone = cv2.dilate(isles, np.ones((13, 13), np.uint8)) > 0
        land[gone & (main == 0)] = 0                                        # a strait round what stands by itself
    land = np.maximum(land, isles)
    soft = cv2.GaussianBlur(land, (0, 0), 3 if sky else 7)
    land = (soft + (0 if sky else wobble(h, w, 5, 34, .085)) > .5).astype(np.float32)
    col = spread(img / np.maximum(wt, 1e-5)[..., None], np.clip(wt, 0, 1))
    if not sky:                                                              # the frames are gone, and so's the dark between
        col = col * 1.12 + 6
    far = cv2.distanceTransform((1 - land).astype(np.uint8), cv2.DIST_L2, 5)
    d, sh = (np.array(v, np.float32) for v in SEA[cid])
    q = np.exp(-(far + wobble(h, w, 9, 60, 5)) / (46 if not sky else 90)).clip(0, 1)[..., None]
    sea = d * (1 - q) + sh * q + wobble(h, w, 11, 120, 5 if sky else 3)[..., None]
    a = cv2.GaussianBlur(land, (0, 0), 1.1)[..., None]
    shade = 1 - .35 * np.clip(cv2.GaussianBlur(np.roll(land, (5, 4), (0, 1)), (0, 0), 4) - land, 0, 1)[..., None]
    pic = np.clip(sea * shade * (1 - a) + col * a, 0, 255).astype(np.uint8)
    return Image.fromarray(pic), names


def main():
    places = json.loads((ROOT / "data/world/world_maps.json").read_text(encoding="utf-8"))["continents"]
    baked = json.loads((ROOT / "data/world/world_map_baked.json").read_text(encoding="utf-8"))["continents"]
    OUT.mkdir(parents=True, exist_ok=True)
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 19)
    for cid in sys.argv[1:] or places:
        im, names = paint(cid, places[cid], baked[cid])
        im.save(OUT / f"{cid}_base.png")
        d = ImageDraw.Draw(im)
        for name, x, y in names:
            if "Zeppelin" in name:
                continue
            words, lines = name.split(), [""]
            for wd in words:
                if len(lines[-1]) + len(wd) > 12 and lines[-1]:
                    lines.append("")
                lines[-1] = (lines[-1] + " " + wd).strip()
            d.multiline_text((x, y), "\n".join(lines), font=font, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0), anchor="mm", align="center")
        im.save(OUT / f"{cid}_named.png")
        print(cid, im.size, len(names), "zones")


if __name__ == "__main__":
    main()
