#!/usr/bin/env python3
"""Rank every dungeon and cave from the one that needs rebuilding most to the best (Kyle, 22 Dec 2026: "revamping old
Dungeons and caves. Like all of them throughout the game").

    PYTHONPATH=. python3 tools/audit_interiors.py [--csv OUT] [--plans DIR] [--check]

--check fails if a map scores under 75 and isn't waiting its turn in docs/lists/interiors_waiting.json (docs/place_standard.md).

What it counts: how much floor there is, how much of it's dressed and with how many different things, whether the ground
is painted or laid in tiles, how much of the floor is corridor, whether there's more than one way round, how many bosses
have a fight of their own. The score is a place to start; the look on the screen decides. Hidden maps are left out.
"""
import csv
import os
import sys
from collections import Counter
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def loops(walk, np):
    """How many holes the floor has: each is a way round instead of a way back."""
    from scipy import ndimage
    pad = np.pad(~walk, 1, constant_values=True)
    lab, n = ndimage.label(pad)
    sizes = ndimage.sum(pad, lab, range(1, n + 1))
    return int((sizes >= 12).sum()) - 1


def measure(name, tm, scripted):
    import numpy as np
    from scipy import ndimage
    H, W = tm.height, tm.width
    walk = np.zeros((H, W), bool)
    for y in range(H):
        for x in range(W):
            walk[y, x] = bool(tm.is_walkable(x, y))
    floor = int(walk.sum())
    dist = ndimage.distance_transform_edt(walk)
    marks = getattr(tm, "landmarks", []) or []
    kinds = Counter((m.get("sprite_key") or "").rsplit("/", 1)[-1] for m in marks)
    bosses = [b[2] for b in (getattr(tm, "boss_positions", []) or []) if len(b) > 2]
    bosses += [b[2] for b in (getattr(tm, "heroic_boss_positions", []) or []) if len(b) > 2]
    painted = bool(getattr(tm, "baked_ground", None) or getattr(tm, "baked", None) or getattr(tm, "ground_chunks", None))
    # nothing but floor within five tiles
    bare = np.ones((H, W), bool)
    for m in marks:
        x, y = int(m.get("anchor_x", 0)), int(m.get("anchor_y", 0))
        w, h = int(m.get("width_tiles", 1) or 1), int(m.get("height_tiles", 1) or 1)
        bare[max(0, y - 5):y + h + 5, max(0, x - 5):x + w + 5] = False
    return dict(name=name, size=f"{W}x{H}", floor=floor, props=len(marks), kinds=len(kinds),
                per_1000=round(1000 * len(marks) / max(floor, 1), 1), bare=round(float((bare & walk).sum()) / max(floor, 1), 2),
                narrow=round(float((dist[walk] <= 1.5).sum()) / max(floor, 1), 2), widest=round(float(dist.max()) * 2, 1),
                loops=loops(walk, np), painted=painted, subzones=len(getattr(tm, "subzones", []) or []),
                bosses=len(bosses), scripted=sum(b in scripted for b in bosses)), walk


def builder(name, cache={}):
    """The tools/handbuilt_*.py that draws this map (not one that only has a door to it)."""
    import re
    if not cache:
        for f in sorted((ROOT / "tools").glob("handbuilt_*.py")):
            cache[f.stem] = "\n".join(ln for ln in f.read_text(encoding="utf-8").splitlines() if not re.search(r"\(\d+, \d+\): ", ln))
    hits = [(k, t.count(f'"{name}"')) for k, t in cache.items() if f'"{name}"' in t]
    hits.sort(key=lambda h: (not re.search("cave|deep|dungeon|keep|under", h[0]), -h[1]))
    return hits[0][0][10:] if hits else ""


def score(r):
    """0 to 100, high is good."""
    s = 25 * min(1, r["kinds"] / 14) + 20 * (1 - min(1, r["bare"] / 0.6)) + 15 * (1 if r["painted"] else 0)
    s += 10 * min(1, r["loops"] / 2) + 10 * (1 - min(1, r["narrow"] / 0.5)) + 10 * min(1, r["subzones"] / 4)
    s += 10 * (r["scripted"] / r["bosses"] if r["bosses"] else 1)
    return round(s)


def main():
    import pygame
    pygame.init()
    pygame.display.set_mode((10, 10))
    from tools.shot_world import _state
    from ui.screens.overworld_screen import OverworldScreen
    from world.hidden_zones import is_hidden
    from world.zone_classification import is_dungeon
    import combat.encounters as enc
    enc.scripted("x")
    scripted = set(enc.BOSSES)
    zm = OverworldScreen(_state(pygame.display.get_surface())).zone_manager
    rows = []
    out = sys.argv[sys.argv.index("--plans") + 1] if "--plans" in sys.argv else None
    for name in sorted(zm.zones):
        if is_hidden(name) or not (is_dungeon(name) or name in zm.cave_names):
            continue
        r, walk = measure(name, zm.get_zone_by_name(name), scripted)
        r["kind"] = "dungeon" if is_dungeon(name) else "cave"
        r["score"], r["builder"] = score(r), builder(name)
        rows.append(r)
        if out:
            from PIL import Image
            Path(out).mkdir(parents=True, exist_ok=True)
            Image.fromarray((walk * 190 + 25).astype("uint8")).save(Path(out) / (name.replace(":", "").replace(" ", "_") + ".png"))
    rows.sort(key=lambda r: r["score"])
    cols = ["score", "kind", "name", "size", "floor", "props", "kinds", "per_1000", "bare", "narrow", "widest", "loops",
            "painted", "subzones", "bosses", "scripted", "builder"]
    if "--csv" in sys.argv:
        with open(sys.argv[sys.argv.index("--csv") + 1], "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, cols)
            w.writeheader()
            w.writerows(rows)
    if "--check" in sys.argv:
        import json
        waiting = json.loads((ROOT / "docs/lists/interiors_waiting.json").read_text(encoding="utf-8"))["waiting"]
        low = [r for r in rows if r["score"] < 75 and r["name"] not in waiting]
        done = [r["name"] for r in rows if r["score"] >= 75 and r["name"] in waiting]
        for r in low:
            print(f"  - {r['name']}: {r['score']}, under the standard (docs/place_standard.md)")
        if done:
            print("  up to standard, take them off the waiting list:", ", ".join(done))
        print(f"interiors: {'OK' if not low else 'FAIL'} ({len(rows)} maps, {len(waiting)} waiting)")
        sys.exit(bool(low))
    for r in rows:
        print("ROW", " | ".join(str(r[c]) for c in cols))
    print(f"{len(rows)} interiors ({sum(r['kind'] == 'dungeon' for r in rows)} dungeon floors)")


if __name__ == "__main__":
    main()
