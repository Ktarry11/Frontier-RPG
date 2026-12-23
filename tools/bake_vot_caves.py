"""
The cave light every cave baker shares: walls that fall to near-black a few tiles in, floors that darken against walls, and lava and fel that light what's
round them. (The Burning Blade Coven is baked by tools/bake_first_caves.py and The Den by tools/bake_last_caves.py.)
"""
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools import handbuilt_vot_caves as C                       # noqa: E402
from tools.terrain_painter import Painter, smoothstep, MASK_PX, TILE_PX  # noqa: E402

TEX = ROOT / "assets/tiles/vot_cluster"


# ------------------------------------------------------------------ helpers
def wall_fields(P, zone, wall_tile="rock"):
    """Distance fields for the zone's wall.

    wall_tile defaults to "rock" because every cave in this project uses it. THE RETURN VOYAGE
    DOES NOT: those zones are built with wall_id="tropical_water", because the sea is what stops
    you walking off the deck. Hardcoding "rock" here meant the baker saw a map with no walls in
    it at all, so the wall materials never scored anywhere and the ocean came out planked - the
    whole map, sea included, painted as deck. Nothing errored; it just looked like a floor.
    """
    wall_b = np.array([[c == wall_tile for c in row] for row in zone.collision_layer])
    wall_f = P.tile_mask(wall_b, 0.5, 0.22, "wallm", sigma=1.0, soft=True)    # >0 inside
    wall = wall_f > 0
    d_in = ndi.gaussian_filter(P.edt(wall) / MASK_PX, 1.0)
    d_out = ndi.gaussian_filter(P.edt(~wall) / MASK_PX, 1.0)
    return wall_f, wall, d_in, d_out


def finish_scores(S, floor_keys, wall_keys, wall_f, d_in, n_big):
    """Wall materials win inside rock; floor materials lose there. Continuous edge."""
    cs = 1.6 + 12 * np.clip(wall_f, -0.4, 0.6)
    for k in wall_keys:
        S[k] = (cs + S[k]).astype(np.float32)
    deep_in = wall_f > 0.12
    for k in floor_keys:
        S[k] = np.where(deep_in, -2.0, S[k]).astype(np.float32)
    return S


def pool_water_scores(P, S, pools, keys=("water_s", "water_d")):
    sh, dp = C.pool_fields(pools, P.gx, P.gy)
    wob = (P.noise(3.0, "poolwob" + str(len(pools)), octaves=3) - 0.5) * 0.7
    s = np.clip(sh + wob, -4, 6)
    d = np.clip(dp + wob, -6, 6)
    S[keys[0]] = (1.6 + 10 * s).astype(np.float32)
    S[keys[1]] = (1.6 + 10 * s + 10 * d).astype(np.float32)
    return s, d


def make_post(cfg):
    def post(rgb, X, Y, P):
        f = P.fields
        sf = lambda a: P.sample_field(a, X, Y)
        d_ci, d_co, cf = sf(f["d_in"]), sf(f["d_out"]), sf(f["wall_f"])
        n = sf(P.noise(14.0, "cavelum", octaves=2))
        shade = 0.88 + 0.22 * n
        # floor: occlusion against walls; wall: falls to dark inside the rock
        shade *= 1 - cfg["ao"] * (1 - smoothstep(0.0, 2.6, d_co)) * (d_co < 4)
        shade *= 1 - cfg["depth"] * smoothstep(0.25, 4.2, d_ci)
        rgb = rgb * shade[..., None]
        lip = smoothstep(0.0, 0.03, cf) * (1 - smoothstep(0.03, 0.16, cf))
        rgb = rgb + cfg["lip"] * lip[..., None] * np.array(cfg["lip_col"], np.float32)
        # water: darker toward the deep core, soft shoreline foam
        if "pool_s" in f:
            ps, pd = sf(f["pool_s"]), sf(f["pool_d"])
            rgb = rgb * (1 - cfg["deep_dark"] * smoothstep(0.0, 2.2, pd))[..., None] if pd.max() > 0 else rgb
            foam = ((ps > 0) * (1 - smoothstep(0.0, 0.30, ps))) + ((ps < 0) * (1 - smoothstep(0.0, 0.25, -ps)))
            rgb = rgb * (1 - 0.22 * foam)[..., None] + cfg["foam_col"] * (0.22 * foam)[..., None]
        for key, col, rad, amt in cfg.get("glows", []):
            g = sf(f[key])
            gl = np.exp(-np.maximum(g, 0) / rad) * (g >= 0) * amt
            rgb = rgb + gl[..., None] * np.array(col, np.float32)
        return rgb
    return post
