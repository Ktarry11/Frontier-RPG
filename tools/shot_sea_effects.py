#!/usr/bin/env python3
"""Screenshot the sea's four looks (world/underwater_effects.py) in the real renderer, before any sea map exists.

    PYTHONPATH=. python3 tools/shot_sea_effects.py [--zone "The Gilded Canopy"] [--at X Y] [--out-dir /tmp/sea]

Kyle, 9 Dec 2026: prove the underwater look on a test map first. The sea's maps are built like the sky maps, a walkable
shelf over a drop, so the quickest honest proof is a sky map with a baked drop and each tier's look put on it: the
depth through the drop, the caustics, the colour, the bubbles and fish are the shipped code path. Only the ground is
the canopy's (the reef's own ground comes with Pearlwatch). Shoots each tier a few frames apart so the bubbles and the
caustics have moved, and writes a strip of all four.
"""
import argparse
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame  # noqa: E402

from tools.shot_world import _state, _place  # noqa: E402
from world import underwater_effects as UW  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zone", default="The Gilded Canopy")
    ap.add_argument("--at", nargs=2, type=int, default=None)
    ap.add_argument("--out-dir", default="/tmp/sea")
    ap.add_argument("--frames", type=int, default=40)
    args = ap.parse_args()

    pygame.init()
    from config import SCREEN_WIDTH, SCREEN_HEIGHT
    surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    from ui.screens.overworld_screen import OverworldScreen
    sm = _state(surface)
    so = OverworldScreen(sm)
    sm.zone_manager = so.zone_manager
    zone = so.zone_manager.get_zone_by_name(args.zone)
    x, y = args.at or (zone.width // 2, zone.height // 2)
    zone = _place(so, args.zone, x, y)
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    shots = []
    for tier in UW.TIERS:
        UW.apply(zone, tier)
        for _ in range(args.frames):          # let bubbles rise, caustics drift and a fish come by
            so.update(0.016)
            surface.fill((0, 0, 0))
            so.render(surface)
            time.sleep(0.02)
        p = out / f"sea_{tier}.png"
        pygame.image.save(surface, str(p))
        shots.append(p)
        print("  wrote", p)
    from PIL import Image
    ims = [Image.open(p).convert("RGB") for p in shots]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 2, h * 2))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 2) * w, (i // 2) * h))
    sheet.save(out / "sea_all.png")
    print("  wrote", out / "sea_all.png")


if __name__ == "__main__":
    main()
