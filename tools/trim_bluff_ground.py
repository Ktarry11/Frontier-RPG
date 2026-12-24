#!/usr/bin/env python3
"""The Fallen Bluff's ground: six of Mulgore's tiles whose sheets left a dark line along the top and bottom, which draws a rule across
the floor every tile. Trimmed, and blended so they meet themselves -> assets/tiles/fallen_bluff/ground/. Mulgore's own are left alone,
since its maps are baked with them.

    PYTHONPATH=. python3 tools/trim_bluff_ground.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
NAMES = ("mu_crimson_coral", "mu_granite", "mu_mottled_crust", "mu_pod_fungus", "mu_red_sandstone", "mu_scab_crust", "mu_thread_mesh", "na_pit_grate",
         "na_pit_membrane")
CUT, LAP = 7, 22


def meet(a, axis):
    """Shorten one way by LAP, and fade the end that's left over into the start."""
    a = np.moveaxis(a, axis, 0)
    n = len(a) - LAP
    out = a[:n].copy()
    w = np.linspace(0, 1, LAP).reshape(-1, 1, 1)
    out[:LAP] = a[n:] * (1 - w) + a[:LAP] * w
    return np.moveaxis(out, 0, axis)


def main():
    out = ROOT / "assets/tiles/fallen_bluff/ground"
    out.mkdir(parents=True, exist_ok=True)
    for n in NAMES:
        a = np.asarray(Image.open(ROOT / f"assets/tiles/mulgore/ground/{n}.png").convert("RGB")).astype(np.float32)[CUT:-CUT, CUT:-CUT]
        a = meet(meet(a, 0), 1)
        Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((256, 256), Image.LANCZOS).save(out / f"{n}.png")
    print(f"{len(NAMES)} trimmed")


if __name__ == "__main__":
    main()
