#!/usr/bin/env python3
"""Build the town's prop catalogue (data/town/catalog_props.json) from the game's own prop art.

    PYTHONPATH=. python3 tools/build_town_catalog.py

Kyle, 11 Dec 2026: "Most of these we already have" (props), and "Don't use low quality building art either". So a
prop is taken only if its picture is at least as tall as it'll be drawn (DRAW tiles x PX_PER_TILE), never stretched
past its own resolution, and only if it carries no faction, gore or corruption (BAD). Kyle's eye went over the rest
on 11 Dec 2026; EXCLUDE drops the ones that read wrong in a settler's town. The order is stable: same input, same
catalogue.

Each prop: {"id", "name", "sprite", "height" (tiles drawn), "solid", "tab", "style": None, "mirror": bool}.
Signs with lettering don't mirror (it would come out backwards).
"""
import glob
import json
import os
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

PX_PER_TILE = 34
#: keyword -> (tiles drawn, tab, solid share)
DRAW = {"lamp": (2.5, "street", 0.2), "lantern": (2, "street", 0.2), "bench": (1.2, "street", 0.6),
        "fence": (1.5, "street", 0.5), "well": (3, "street", 0.4), "cart": (2, "street", 0.5),
        "stall": (3, "street", 0.4), "sign": (2, "street", 0.2), "statue": (3.5, "street", 0.3),
        "crate": (1.2, "street", 0.6), "barrel": (1.3, "street", 0.6), "brazier": (2, "street", 0.3),
        "fountain": (3, "street", 0.5), "trough": (1.2, "street", 0.6), "haystack": (2, "street", 0.5),
        "woodpile": (1.5, "street", 0.5), "anvil": (1.2, "street", 0.6), "bridge": (2, "street", 0.0),
        "post": (2, "street", 0.2), "tree": (7, "nature", 0.15), "bush": (1.8, "nature", 0.4),
        "flower": (1, "nature", 0.0), "boulder": (2, "nature", 0.5), "rock": (2.2, "nature", 0.5),
        "fern": (1.5, "nature", 0.0), "hedge": (1.5, "nature", 0.6), "log": (1.5, "nature", 0.5),
        "stump": (1.5, "nature", 0.5), "mushroom": (1.5, "nature", 0.3), "shroom": (2, "nature", 0.3),
        "reed": (2, "nature", 0.0), "lil": (1, "nature", 0.0), "grass": (1, "nature", 0.0), "vine": (2, "nature", 0.0),
        "crystal": (2.5, "nature", 0.4)}
BAD = (r"orc|horde|scourge|fel|curse|blood|skull|ritual|mask|naga|satyr|codex|^mu_|bone|corrupt|charred|burn|"
       r"overturned|fallen_light|web|void|drowned|totem|gore|tendril|sinew|stain|chain|fibre|dead|plague|blight|"
       r"cult|kodo|grim|ogre|furbolg|troll|demon|banner")
NO_MIRROR = r"sign"
#: picked out by eye on 11 Dec 2026: faction colours, gore, menace or UI-looking glows that don't belong in a town
EXCLUDE_AT = {6, 7, 19, 44, 47, 57, 58, 59, 61, 92, 96, 98, 100, 101, 102, 106, 152, 167, 213, 214, 215, 248, 254,
              258, 259, 260, 262, 278, 279, 284, 286, 308, 322, 324, 325, 335, 336, 337, 338, 340, 356, 376, 377, 382}


def candidates():
    out = []
    for f in glob.glob("assets/tiles/*/props/*.png"):
        n = f.split("/")[-1].lower()
        if re.search(BAD, n):
            continue
        k = next((k for k in DRAW if k in n), None)
        if not k:
            continue
        try:
            with Image.open(f) as im:
                h = im.height
        except OSError:
            continue
        if h >= DRAW[k][0] * PX_PER_TILE:
            out.append((k, f, h))
    out.sort()
    return out


def nice(path):
    stem = Path(path).stem
    stem = re.sub(r"^[a-z]{1,4}_", "", stem)
    stem = re.sub(r"_(a|b|c|\d+)$", "", stem)
    return stem.replace("_", " ").title()


def build():
    props, seen = [], {}
    for i, (k, f, _h) in enumerate(candidates()):
        if i in EXCLUDE_AT:
            continue
        tiles, tab, solid = DRAW[k]
        name = nice(f)
        seen[name] = seen.get(name, 0) + 1
        if seen[name] > 1:
            name = f"{name} {seen[name]}"
        props.append({"id": "p_" + Path(f).stem, "name": name, "sprite": f, "height": tiles, "solid": solid,
                      "tab": tab, "style": None, "mirror": not re.search(NO_MIRROR, f.split("/")[-1])})
    out = ROOT / "data/town/catalog_props.json"
    out.write_text(json.dumps({"_about": "Built by tools/build_town_catalog.py; don't edit by hand.",
                               "props": props}, indent=1) + "\n", encoding="utf-8")
    return props


if __name__ == "__main__":
    p = build()
    from collections import Counter
    print(len(p), Counter(x["tab"] for x in p))
