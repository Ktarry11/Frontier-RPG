#!/usr/bin/env python3
"""The creatures that walk the open world (world/roaming.py) can all walk, be met, be got away from, and be fought.

    PYTHONPATH=. python3 tools/qa_roaming.py

For each one on each of its maps: it's a real creature with a picture; its loop can be walked the whole way round; it
doesn't come within sight of where you arrive on foot, or walk through anybody who stands there; it's never in the random
rolls; and in chases on the real map a hero who stands still is caught, and one who heads for the trees mostly isn't.
"""
import collections
import contextlib
import io
import math
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def _flee(tm, h, g):
    best = None
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        q = (h[0] + d[0], h[1] + d[1])
        if tm.is_walkable(*q):
            s = math.dist(q, (g.x, g.y)) + (6 if q not in g.ground else 0) + random.random() * 0.3
            if best is None or s > best[0]:
                best = (s, q)
    return best[1] if best else h


def _chases(R, name, zone, tm, ground, loop, speed, n=30):
    c = collections.Counter()
    random.seed(3)
    for _ in range(n):
        r = R.Roamer(name, zone, tm, ground, loop, (0, 0))
        r.i = random.randrange(len(loop))
        r.x, r.y = map(float, loop[r.i])
        r.grace = 0
        near = [p for p in ground if 4.5 < math.dist(p, (r.x, r.y)) < 6.5]
        h, gone, seen, out = random.choice(near), 0.0, False, "unseen"
        for _f in range(30 * 25):
            said = r.tick(1 / 30, h)
            if said == "seen":
                seen = True
            elif said in ("lost", "caught"):
                out = said
                break
            if seen:
                gone += speed / 30
                while gone >= 1:
                    gone -= 1
                    h = _flee(tm, h, r)
        c[out] += 1
    return c


def findings():
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        from world import roaming as R
        from world.ambient_npc_manager import get_ambient_npc_manager
        from world.zone_manager import ZoneManager
        zm = ZoneManager()
    import creature_sprites as CS
    cm = zm.creature_manager
    for name, d in R.data().items():
        c = cm.creatures.get(name)
        if not c or not c.get("is_boss"):
            bad.append(f"{name} walks the world and isn't a boss in creatures.json")
            continue
        if not CS.sprite_path(CS.sprite_for(name, c["template"])).exists():
            bad.append(f"{name} has no picture")
        if float(d["sight"]) > 7.5:
            bad.append(f"{name} sees {d['sight']} tiles, farther than the screen shows, so it'd see you first")
        for z, pts in d["maps"].items():
            e = zm.zones.get(z)
            if not e:
                bad.append(f"{name} walks {z}, which isn't a map")
                continue
            tm = e["tilemap"] if isinstance(e, dict) else e
            ground = R.wide_ground(tm, R.safe_rects(tm, cm, z))
            lp = R.loop(ground, pts)
            if not lp:
                bad.append(f"{name} can't walk its loop round {z}")
                continue
            people = [(n.x, n.y, n.name) for n in list(get_ambient_npc_manager().get_npcs_in_zone(z)) +
                      list(zm.vendor_manager.get_vendors_in_zone(z)) if getattr(n, "x", None) is not None]
            for x, y, who in people:
                if min(math.dist((x, y), p) for p in lp) < 3:
                    bad.append(f"{name} walks over {who} in {z}")
            for (src, _x, _y), (to, tx, ty) in zm.portal_manager._lookup.items():
                if to == z and min(math.dist((tx, ty), p) for p in lp) < 7:
                    bad.append(f"{name} walks through where you arrive from {src} in {z}")
            for _ in range(400):
                got = cm.get_random_creature(z, quest_targets={name})
                if got is not None and got.name == name:
                    bad.append(f"{name} turned up as an ordinary roll in {z}")
                    break
            still, trees = _chases(R, name, z, tm, ground, lp, 0), _chases(R, name, z, tm, ground, lp, 10)
            if still["caught"] < 24:
                bad.append(f"{name} in {z}: somebody standing still is only caught {still['caught']} times in 30")
            if trees["caught"] > 21:
                bad.append(f"{name} in {z}: a runner who makes for the trees is caught {trees['caught']} times in 30")
    return bad


def main():
    bad = findings()
    for b in bad:
        print("FAIL", b)
    print("roaming OK" if not bad else f"roaming: {len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
