#!/usr/bin/env python3
"""The five's lock holds (world/five_lock.py). Part of the QA gate.

    PYTHONPATH=. python3 tools/qa_five_lock.py

  * the barrel is in Orgrimmar where Kyle put it (15, 15, the Valley of Wisdom's courtyard), on a walkable tile that
    can be reached from the middle of the city, hidden from the map, a prop, and the one thing on that tile;
  * the barrel isn't in data/npcs/ambient_npcs.json (builders rewrite that file);
  * a new character starts locked, and while locked none of the five's scenes, chats, guest chats or bench lines play,
    even forced at an inn;
  * pressing it flips the lock both ways, and the lock survives a save.
"""
import collections
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def findings():
    bad = []
    import pygame
    pygame.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((10, 10))
    from world import five_lock as FL
    from world.ambient_npc_manager import AmbientNPCManager

    b = FL.BARREL
    if (b["zone"], b["x"], b["y"]) != ("Orgrimmar", 15, 15):
        bad.append(f"barrel moved: {b['zone']} {b['x']},{b['y']} (Kyle chose Orgrimmar 15,15)")
    raw = json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))
    if any(n.get("toggles_five") or n.get("npc_id") == b["npc_id"] for n in raw.get("npcs", [])):
        bad.append("the barrel is in ambient_npcs.json; it belongs in world/five_lock.py only")

    with contextlib.redirect_stdout(io.StringIO()):
        am = AmbientNPCManager()
    here = am.get_npc_at_location("Orgrimmar", b["x"], b["y"])
    if here is None or not getattr(here, "toggles_five", False):
        bad.append(f"standing on {b['x']},{b['y']} in Orgrimmar doesn't find the barrel (found {getattr(here, 'npc_id', None)})")
    else:
        if not here.hidden:
            bad.append("the barrel isn't hidden from the map")
        if not here.prop or not (ROOT / here.prop).exists():
            bad.append(f"the barrel's picture is missing: {here.prop}")
    others = [n.npc_id for n in am.npcs.values() if n.zone.lower() == "orgrimmar" and (n.x, n.y) == (b["x"], b["y"])
              and n.npc_id != b["npc_id"]]
    if others:
        bad.append(f"something else stands on the barrel's tile: {others}")

    # the world is big: copy Orgrimmar's walkable tiles out and let the rest go before anything else runs
    import gc
    with contextlib.redirect_stdout(io.StringIO()):
        from world.zone_generator import create_all_zones
        zs = create_all_zones()
    org = zs.get("Orgrimmar") if isinstance(zs, dict) else next((z for z in zs if z.name == "Orgrimmar"), None)
    walk = None
    if org is not None:
        W, H = org.width, org.height
        walk = {(x, y) for x in range(W) for y in range(H) if org.is_walkable(x, y)}
    del zs, org
    gc.collect()
    if walk is None:
        bad.append("no Orgrimmar map")
    else:
        if (b["x"], b["y"]) not in walk:
            bad.append("the barrel's tile can't be walked on")
        start = min((p for p in walk if 80 <= p[0] < 120 and 80 <= p[1] < 120),
                    key=lambda p: (p[0] - 100) ** 2 + (p[1] - 100) ** 2)
        seen, q = {start}, collections.deque([start])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (x + dx, y + dy)
                if n in walk and n not in seen:
                    seen.add(n)
                    q.append(n)
        if (b["x"], b["y"]) not in seen:
            bad.append("the barrel can't be reached from the middle of Orgrimmar")

    # the lock itself, on a fresh character's group dynamics
    from world.bond_manager import get_bond_manager
    with contextlib.redirect_stdout(io.StringIO()):
        gd = get_bond_manager().rel.groups
    gd.load_state({})
    if gd.five_unlocked:
        bad.append("a new character starts unlocked")
    five = list(gd.five_cast())
    if len(five) != 4:
        bad.append(f"the five's cast isn't four recruits: {five}")
    with contextlib.redirect_stdout(io.StringIO()):
        played = gd._the_five(five, "rest", force=True) or gd._five_guest(five, "rest", force=True)
        bench = gd._bench_word(five)
    if played:
        bad.append("a five's scene played while locked")
    if bench:
        bad.append("a bench line toward the five played while locked")

    said = FL.toggle()
    if not gd.five_unlocked or said != FL.SAID_ON:
        bad.append("pressing the barrel didn't unlock")
    saved = gd.to_dict()
    gd.load_state({})
    gd.load_state(saved)
    if not gd.five_unlocked:
        bad.append("the unlock didn't survive a save")
    said = FL.toggle()
    if gd.five_unlocked or said != FL.SAID_OFF:
        bad.append("pressing the barrel again didn't lock")
    gd.load_state({})
    return bad


if __name__ == "__main__":
    out = findings()
    for line in out:
        print("FAIL", line)
    print("five lock: OK" if not out else f"five lock: {len(out)} problem(s)")
    sys.exit(1 if out else 0)
