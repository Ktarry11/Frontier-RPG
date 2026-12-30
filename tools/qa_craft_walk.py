#!/usr/bin/env python3
"""Every crafting profession walked from 1 to 325, one point of skill at a time (Kyle, 24 Dec 2026: "Did we audit the full
1-325 to be robust?").

    PYTHONPATH=. python3 tools/qa_craft_walk.py [--list]

At each point there has to be something to make that still teaches you (not grey), that a trainer or a vendor sells (never a
lucky drop), from materials that can be had, and none of them from places much too high for somebody at that skill.
Green-only stretches are listed, and none may be longer than TEN points. And then the same again with Thunvald open, from 325 to 350.
"""
import contextlib
import io
import os
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
TEN = 10
#: how many levels past skill / 5 a material may come from
AHEAD = 12


def runs(points):
    out = []
    for x in points:
        if out and out[-1][1] == x - 1:
            out[-1][1] = x
        else:
            out.append([x, x])
    return out


def main(first=1, last=325):
    with contextlib.redirect_stdout(io.StringIO()):
        from world.market import catalog as C
        ok, mats = C.obtainable(), C.materials()
        by = defaultdict(list)
        for prof, rid, r in C.recipes():
            if r.get("source") in ("trainer", "vendor", None) and all(i in ok for i in (r.get("inputs") or {})):
                lv = max([C.material_level(i) for i in r["inputs"] if i in mats] or [1])
                req = int(r.get("skill_required") or 0)
                rng = r.get("skill_range") or (req + 5, req + 15, req + 25, req + 35)
                by[prof].append((req, rng, lv, r.get("name", rid)))
    bad = []
    for prof, rows in sorted(by.items()):
        stuck, green, far = [], [], []
        for s in range(first, last):
            can = [x for x in rows if x[0] <= s < x[1][3]]
            if not can:
                stuck.append(s)
                continue
            if not any(s < x[1][2] for x in can):
                green.append(s)
            if min(x[2] for x in can) > min(60, s / 5 + AHEAD):
                far.append(s)
        for what, pts, most in (("nothing to make that still teaches", stuck, 0), ("only green recipes", green, TEN),
                                ("only materials from places far too high", far, 0)):
            for a, b in runs(pts):
                if b - a + 1 > most:
                    bad.append(f"{prof} {a}-{b}: {what}")
        print(f"  {prof:<15}{len(rows):4d} recipes from trainers and vendors; green only at "
              f"{', '.join(f'{a}-{b}' for a, b in runs(green)) or 'nowhere'}")
    print("FAIL" if bad else f"PASS: every profession climbs from {first} to {last} with no gap")
    for b in bad:
        print("  - " + b)
    return 1 if bad else 0


def opened():
    """The last twenty-five points, with Thunvald's raid beaten."""
    with contextlib.redirect_stdout(io.StringIO()):
        from world import raid_tiers
        from world.market import catalog as C
    raid_tiers.beaten = lambda *a, **k: True
    for f in vars(C).values():
        if hasattr(f, "cache_clear"):
            f.cache_clear()
    return main(325, 350)


if __name__ == "__main__":
    a = main()
    sys.exit(opened() or a)
