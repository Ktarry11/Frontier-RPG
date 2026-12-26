#!/usr/bin/env python3
"""HOW FAST THE GAME RUNS, on every map: the time each frame takes while somebody walks about, and the wait at the door.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/frame_test.py [--only "part of a name"] [--frames 240] [--out FILE]
    ... tools/frame_test.py --profile "Zone Name"        where one map's time goes

Kyle, 23 Dec 2026: "with all the new changes we need to test lag and fps". It drives the real OverworldScreen: real keys
held, real steps, real drawing at 1280x720, with fights switched off. A frame has 16.7 ms to hit 60 a second. For each map:

    load     seconds from stepping on the door to standing in the zone, plus the first frame drawn there
    typical  the middle frame, in ms
    slow     one frame in twenty is slower than this
    worst    the longest single frame: a hitch if it's far over the others
    memory   what the whole game's holding by then, in MB

The machine it runs on matters, so compare maps with each other, or one map before and after a change.
"""
import argparse
import json
import os
import random
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

BUDGET = 1000 / 60


def memory_mb():
    try:
        with open("/proc/self/statm", encoding="ascii") as f:
            return int(f.read().split()[1]) * os.sysconf("SC_PAGE_SIZE") // (1 << 20)
    except OSError:
        return 0


def spots(zone, n):
    """`n` places to start walking from, spread over the ground that can be walked on."""
    rnd = random.Random(zone.name)
    out = []
    for _ in range(4000):
        x, y = rnd.randrange(zone.width), rnd.randrange(zone.height)
        if zone.is_walkable(x, y) and all(abs(x - a) + abs(y - b) > (zone.width + zone.height) // (3 * n) for a, b in out):
            out.append((x, y))
            if len(out) == n:
                break
    return out or [(zone.width // 2, zone.height // 2)]


class Runner:
    def __init__(self):
        import pygame
        pygame.init()
        self.surface = pygame.display.set_mode((1280, 720))
        import shot_world
        from core.game_state import GameState
        self.OVERWORLD = GameState.OVERWORLD
        self.sm = shot_world._state(self.surface, level=60)
        self.screen = self.sm.states[GameState.OVERWORLD]
        self.zm = self.screen.zone_manager
        self.screen.encounters_enabled = False

    def frame(self):
        t = time.perf_counter()
        self.sm.current_state = self.OVERWORLD
        self.screen.update(1 / 60)
        self.surface.fill((8, 10, 20))
        self.screen.render(self.surface)
        return (time.perf_counter() - t) * 1000

    def visit(self, name, frames=240, places=3, at=()):
        t = time.perf_counter()
        self.zm.transition_to_zone(name, via_portal=False)
        zone = self.zm.current_zone
        if zone is None or zone.name != name:
            return None
        self.frame()
        load = time.perf_counter() - t
        times = []
        keys = self.screen.keys_pressed
        rnd = random.Random(name)
        for x, y in (list(at) or spots(zone, places)):
            self.zm.player_x, self.zm.player_y = x, y
            self.frame()                                   # arriving by magic isn't a frame anybody sees
            way, stuck, was = rnd.choice("WASD"), 0, (x, y)
            for _ in range(frames // (len(at) or places)):
                for k in "WASD":
                    keys[k] = k == way
                times.append(self.frame())
                if self.zm.current_zone is not zone:       # walked out of a door
                    self.zm.current_zone = zone
                    self.zm.player_x, self.zm.player_y = x, y
                now = (self.zm.player_x, self.zm.player_y)
                stuck = stuck + 1 if now == was else 0
                was = now
                if stuck > 8:
                    way, stuck = rnd.choice([d for d in "WASD" if d != way]), 0
        for k in "WASD":
            keys[k] = False
        times.sort()
        return {"load": round(load, 2), "typical": round(statistics.median(times), 1),
                "slow": round(times[int(len(times) * .95)], 1), "worst": round(times[-1], 1), "memory": memory_mb()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--frames", type=int, default=240)
    ap.add_argument("--out", default="")
    ap.add_argument("--profile")
    ap.add_argument("--towns", action="store_true", help="every city and every town, walking about in front of its inn (Kyle, 26 Dec 2026: \"Ensure frame rates. In major cities, each town\")")
    a = ap.parse_args()
    t = time.perf_counter()
    r = Runner()
    print(f"started in {time.perf_counter() - t:.1f}s, {memory_mb()} MB, {len(r.zm.zones)} maps")
    if a.profile:
        import cProfile
        import pstats
        r.visit(a.profile, 60)
        p = cProfile.Profile()
        p.enable()
        print(r.visit(a.profile, a.frames))
        p.disable()
        pstats.Stats(p).sort_stats("tottime").print_stats(28)
        pstats.Stats(p).sort_stats("cumtime").print_stats(45)
        return 0
    inns = {}
    if a.towns:
        from world.fast_travel import destinations
        for d in destinations(r.zm):
            inns.setdefault(d["zone"], []).append((d["x"], d["y"]))
        for c in ("Orgrimmar", "Undercity", "Aurelion"):
            inns.setdefault(c, [])
    names = [z if isinstance(z, str) else z.name for z in r.zm.zones]
    rows = {}
    for n in names:
        if a.only.lower() not in n.lower() or (a.towns and n not in inns):
            continue
        try:
            row = r.visit(n, a.frames, at=[(x, y) for x, y in inns.get(n, []) for _ in range(2)])
        except Exception as e:                             # noqa: BLE001 - one broken map mustn't stop the rest
            row = None
            print(f"  {n}: {type(e).__name__}: {e}", flush=True)
        if row:
            rows[n] = row
            if a.out:
                Path(a.out).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    if not rows:
        return 1
    print(f"\n{'':44s}{'load':>7}{'typical':>9}{'slow':>7}{'worst':>8}{'MB':>7}")
    for n, v in sorted(rows.items(), key=lambda kv: -kv[1]["slow"])[:40]:
        print(f"{n[:43]:44s}{v['load']:7.2f}{v['typical']:9.1f}{v['slow']:7.1f}{v['worst']:8.1f}{v['memory']:7d}")
    over = [n for n, v in rows.items() if v["slow"] > BUDGET]
    print(f"\n{len(rows)} maps. typical {statistics.median(v['typical'] for v in rows.values()):.1f} ms, "
          f"load {statistics.median(v['load'] for v in rows.values()):.2f}s. {len(over)} can't hold 60 a second on this machine.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
