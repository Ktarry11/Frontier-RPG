#!/usr/bin/env python3
"""Paint the hidden open-world maps (tools/handbuilt_skull_zones.py).

    PYTHONPATH=. python3 tools/bake_skull_zones.py [slug ...] [--preview DIR]

Same recipe as tools/bake_echo_isles.py: the landforms come from the zone module's fields(), the
same functions the tile grid is built from, so painting and collision can't drift. Each map names
its own materials (borrowed from its parent region, so it looks like it belongs to that part of
the world) and a tint and a darkening, because these are places that feel wrong.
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

from tools import handbuilt_skull_zones as Z               # noqa: E402
from tools.terrain_painter import Painter, smoothstep, TILE_PX  # noqa: E402

TEX = ROOT / "assets/tiles"


def build_scores(P, spec):
    S = {}
    wp = P.warp("regions", amp_tiles=2.2, scale=11.0)
    n_big = P.noise(10.0, "big", octaves=3)
    n_mid = P.noise(4.5, "mid", octaves=3)
    F = Z.fields(spec, P.gx, P.gy)
    land = F["land"].astype(np.float32)
    wet = F["wet"].astype(np.float32)
    deep = F["deep"].astype(np.float32)
    rock = F["rock"].astype(np.float32)
    road = F["road"].astype(np.float32)
    rock_f = np.clip(rock * 0.5, -0.4, 0.6).astype(np.float32)
    d_wo = np.maximum(-wet, 0)
    d_wi = np.maximum(wet, 0)
    d_co = ndi.gaussian_filter(np.maximum(-rock, 0), 1.2)
    d_ci = ndi.gaussian_filter(np.maximum(rock, 0), 1.2)
    P.fields = dict(d_wo=d_wo, d_wi=d_wi, d_co=d_co, d_ci=d_ci, cf=rock_f,
                    drop=np.clip(deep, -4, 4).astype(np.float32))

    mats = spec["materials"]
    S["land"] = (0.55 + 0.35 * (n_big - 0.5)).astype(np.float32)
    for k, ells in spec.get("regions", {}).items():
        if k not in mats:
            continue
        r = np.zeros_like(n_big)
        for (cx, cy, rx, ry) in ells:
            r = np.maximum(r, P.blob(cx, cy, rx, ry, 0.6, wp))
        S[k] = (0.1 + 1.1 * r * (0.65 + 0.35 * smoothstep(0.3, 0.6, n_mid))).astype(np.float32)
    # a sky map's pools: painted as ground (the "water" there is the cloud), with a deeper middle
    if "pool_s" in mats:
        pf = F["pool"].astype(np.float32)
        S["pool_s"] = (1.6 + 10 * np.clip(pf, -4, 6)).astype(np.float32)
        if "pool_d" in mats:
            S["pool_d"] = (S["pool_s"] + 3.0 * np.clip(pf - spec.get("pool_shore", 1.3), -6, 6)).astype(np.float32)
    for k in mats:
        if k not in S and k not in ("water_s", "water_d", "rock", "road"):
            S[k] = np.full_like(n_big, -2.0)
    if "road" in mats:
        core = smoothstep(-0.6, 0.4, road)
        S["road"] = (-2.0 + 3.2 * core).astype(np.float32)
    land_keys = [k for k in S if k not in ("water_s", "water_d", "rock")]
    w_s = np.clip(wet, -4, 6)
    w_d = np.clip(deep, -6, 6)
    S["water_s"] = (1.6 + 10 * w_s).astype(np.float32)
    S["water_d"] = (1.6 + 10 * w_s + 3.0 * w_d).astype(np.float32)
    knock = smoothstep(0.0, 0.7, wet)
    for k in land_keys:
        S[k] = (S[k] - 14.0 * knock).astype(np.float32)
    depth_dark = smoothstep(2.0, 6.0, d_ci)
    S["rock"] = (1.6 + 12 * rock_f - 1.0 * depth_dark).astype(np.float32)
    cl_k = smoothstep(0.0, 0.30, rock_f)
    wk = smoothstep(0.0, 1.2, rock)
    for k in list(S):
        if k != "rock":
            S[k] = (S[k] - 14.0 * cl_k - (120.0 * wk if k.startswith("water_") else 0.0)).astype(np.float32)
    return S


#: the rings round a hot spring, from the water's edge outward: (colour, how far out, in tiles at a
#: middling pool's size). The mats that grow in hot water are coloured by how hot it is, so the
#: colours go from the hottest at the edge to the coolest furthest out, then pale sinter.
RINGS = [((228, 196, 62), 0.9), ((222, 128, 42), 1.9), ((152, 82, 40), 3.0), ((226, 222, 208), 4.4)]


def _prismatic(spec, rgb, X, Y, P, cf):
    """Rings of colour round each spring (Kyle's Stonetalon hidden basin). Lakes only: a river is
    cold and gets none."""
    gx, gy = X / TILE_PX, Y / TILE_PX
    out = rgb
    not_rock = (1 - smoothstep(-0.02, 0.10, cf))[..., None]
    steam_n = P.sample_field(P.noise(3.0, "steam", octaves=3), X, Y)
    for n, (cx, cy, rx, ry, rot) in enumerate(spec["lakes"]):
        if abs(gx.mean() - cx) > 40 or abs(gy.mean() - cy) > 40:
            continue
        e = Z.ell(gx, gy, cx, cy, rx, ry, rot) + 0.7 * Z.wob(gx, gy, n * 2.1)
        k = float(np.clip(min(rx, ry) / 2.6, 0.7, 1.7))
        # the mats don't grow in circles: they spill where the runoff goes and stop where it doesn't
        wob_n = P.sample_field(P.noise(2.2, f"ring{n}", octaves=3), X, Y)
        spill = P.sample_field(P.noise(5.0, f"spill{n}", octaves=2), X, Y)
        t = -e / k + 1.6 * (wob_n - 0.5) - 1.4 * smoothstep(0.55, 0.85, spill)
        # inside, at the shallow edge: a thin living film over the teal
        film = smoothstep(0.0, 0.25, e) * (1 - smoothstep(0.4, 1.1, e / k))
        out = out * (1 - 0.30 * film[..., None]) + np.array([150, 176, 70], np.float32) * (0.30 * film[..., None])
        lo = 0.0
        for col, hi in RINGS:
            band = smoothstep(lo - 0.25, lo + 0.15, t) * (1 - smoothstep(hi - 0.15, hi + 0.35, t))
            a = (0.62 if hi < 4 else 0.26) * band[..., None] * not_rock
            out = out * (1 - a) + np.array(col, np.float32) * a
            lo = hi
        # steam lifting off the water and the hot ground beside it
        near = smoothstep(-3.5 * k, 0.5, e) * smoothstep(0.52, 0.80, steam_n)
        out = out * (1 - 0.22 * near[..., None]) + 236.0 * (0.22 * near[..., None])
    return out


def _sky_depth(spec, rgb, X, Y, P):
    """THE DROP READS AS A DROP (Kyle, 29 Nov 2026: "I want an obvious distance from the walkable ground to the gorge.
    You do it perfectly in gilded Canopy"). Under every southern edge the island's rock underside hangs down into the
    drop, banded and fading away, and beside the east and west edges a shadow falls into it, so the cloud below is
    plainly far below. The land's own lip catches the light. spec["sky_depth"] is the underside's depth in tiles."""
    depth = float(spec["sky_depth"])
    drop = P.fields["drop"]
    s = P.sample_field(drop, X, Y)                       # > 0 in the drop
    in_drop = smoothstep(-0.1, 0.4, s)
    T = TILE_PX
    under = np.zeros_like(s)
    for d in np.linspace(0.3, depth, 10):
        above = 1 - smoothstep(-0.2, 0.3, P.sample_field(drop, X, Y - d * T))
        under = np.maximum(under, above * (1 - d / depth) ** 0.8)
    under = under * in_drop
    side = np.zeros_like(s)
    for d in np.linspace(0.3, 3.0, 6):
        for sx in (-1, 1):
            beside = 1 - smoothstep(-0.2, 0.3, P.sample_field(drop, X + sx * d * T, Y))
            side = np.maximum(side, beside * (1 - d / 3.0))
    side = side * in_drop
    tex = P.tex(spec.get("underside", "sky/ground/sk_island_underside"))
    th, tw = tex.shape[:2]
    rock = tex[((Y * 0.45) % th).astype(np.int32), (X % tw).astype(np.int32)].astype(np.float32)
    band = 0.80 + 0.20 * np.sin(Y / T * 2.3 + P.sample_field(P.noise(5.0, "strata"), X, Y) * 3.0)
    rock = rock * (band * (0.36 + 0.55 * under))[..., None]
    a = np.clip(under * 1.15, 0, 1)[..., None]
    out = rgb * (1 - a) + rock * a
    out = out * (1 - 0.55 * side * (1 - under))[..., None]
    # the far cloud sits in shadow under the land and brightens away from it
    far = smoothstep(0.4, 4.0, s)
    out = out * (1 - 0.18 * in_drop * (1 - far))[..., None]
    lip = smoothstep(-0.9, -0.15, s) * (1 - smoothstep(-0.15, 0.1, s))
    return out * (1 + 0.16 * lip)[..., None]


def _stars(X, Y, cell, chance, size, salt):
    """A field of stars, the same on every chunk: one to a cell at most, placed by a hash of the cell."""
    cx, cy = np.floor(X / cell), np.floor(Y / cell)

    def h(k):
        v = np.sin(cx * 127.1 + cy * 311.7 + (k + salt) * 74.7) * 43758.5453
        return v - np.floor(v)
    px, py = (cx + 0.2 + 0.6 * h(1)) * cell, (cy + 0.2 + 0.6 * h(2)) * cell
    r2 = ((X - px) ** 2 + (Y - py) ** 2) / (size * (0.6 + 0.9 * h(4))) ** 2
    return np.exp(-r2) * (h(3) < chance) * (0.45 + 0.55 * h(5)), h(6)


def _night(spec, rgb, X, Y, P, d_ci, d_wi):
    """MOONLIGHT (The Old Sky, 22 Dec 2026). The sand goes silver and blue, and past the dunes' dark shoulders there's no more
    ground, only a night sky with its long river of stars. The lake holds the same sky."""
    lum = rgb.mean(axis=-1, keepdims=True)
    grain = np.clip((lum - 105.0) * 1.35 + 122.0, 0, 255)
    out = (0.18 * rgb + 0.82 * grain) * np.array([0.74, 0.88, 1.20], np.float32)
    gx, gy = X / TILE_PX, Y / TILE_PX
    far = smoothstep(2.0, 5.5, d_ci)
    wet = smoothstep(0.1, 1.4, d_wi)
    n = P.sample_field(P.noise(9.0, "river", octaves=3), X, Y)
    river = np.exp(-((gy - 0.42 * gx - 18 - 16 * (n - 0.5)) / 17.0) ** 2) * (0.45 + 0.9 * n)
    sky = (np.array([9, 13, 36], np.float32) + river[..., None] * np.array([52, 50, 92], np.float32))
    light = np.zeros_like(sky)
    for cell, chance, size, salt, power in ((22, 0.34, 1.0, 1, 150), (47, 0.42, 1.6, 9, 215), (150, 0.40, 2.8, 21, 255)):
        a, hue = _stars(X, Y, float(cell), chance + 0.25 * river, size, salt)
        col = np.stack([0.80 + 0.20 * hue, np.full_like(hue, 0.90), 1.0 - 0.25 * hue], axis=-1)
        light += a[..., None] * col * power
    out = out * (1 - 0.62 * smoothstep(0.0, 2.2, d_ci))[..., None]
    out = out * (1 - far[..., None]) + (sky + light) * far[..., None]
    pool = sky * 1.35 + np.array([6, 16, 30], np.float32) + light * 0.85
    return out * (1 - 0.88 * wet[..., None]) + pool * (0.88 * wet[..., None])


def make_post(spec):
    tint = np.array(spec.get("tint", (1, 1, 1)), np.float32)
    dark = float(spec.get("dark", 0.0))

    def post(rgb, X, Y, P):
        f = P.fields
        sf = lambda a: P.sample_field(a.astype(np.float32), X, Y)  # noqa: E731
        d_co, d_ci = sf(f["d_co"]), sf(f["d_ci"])
        d_wo, d_wi = sf(f["d_wo"]), sf(f["d_wi"])
        cf = sf(f["cf"])
        lum_n = P.sample_field(P.noise(16.0, "lumlow", octaves=2), X, Y)
        shade = 0.95 + 0.10 * lum_n
        shade *= 1 - 0.25 * (1 - smoothstep(0.0, 1.5, d_co))
        shade *= 1 - 0.28 * smoothstep(1.2, 7.0, d_ci)
        lip = smoothstep(0.0, 0.03, cf) * (1 - smoothstep(0.03, 0.14, cf))
        rgb = rgb * shade[..., None] + 18 * lip[..., None]
        foam = (1 - smoothstep(0.0, 0.34, d_wi)) * smoothstep(-0.05, 0.05, d_wi) * 0.30
        foam = foam * (1 - smoothstep(-0.05, 0.12, cf))
        rgb = rgb * (1 - foam[..., None]) + np.array([210, 220, 220], np.float32) * foam[..., None]
        if spec.get("deep_tint"):
            dk = smoothstep(0.2, 1.6, d_wi) * smoothstep(0.0, 0.3, d_wi)
            tint_d = np.array(spec["deep_tint"], np.float32)
            rgb = rgb * (1 - dk[..., None]) + rgb * tint_d[None, None, :] * dk[..., None]
        if spec.get("prismatic"):
            rgb = _prismatic(spec, rgb, X, Y, P, cf)
        if spec.get("sky_depth"):
            rgb = _sky_depth(spec, rgb, X, Y, P)
        if spec.get("night"):
            rgb = _night(spec, rgb, X, Y, P, d_ci, d_wi)
        # the mood: a cast over everything and a drift of murk, low and patchy, like weather
        murk = P.sample_field(P.noise(12.0, "murk", octaves=2), X, Y)
        rgb = rgb * tint[None, None, :] * (1 - dark * (0.6 + 0.8 * murk))[..., None]
        return rgb
    return post


def bake(name, preview=None):
    spec = Z.SPECS[name]
    P = Painter(spec["W"], spec["H"], TEX, seed=spec["seed"])
    scores = build_scores(P, spec)
    mats = {k: (a, b, 1.0) for k, (a, b) in spec["materials"].items() if k in scores}
    out = ROOT / Z.BAKED.format(spec["slug"])
    written = P.bake(mats, scores, out, chunk_tiles=20, post=make_post(spec))
    print(f"{name}: baked {len(written)} chunks -> {out}")
    if preview:
        full = Image.new("RGB", (spec["W"] * TILE_PX, spec["H"] * TILE_PX))
        for fn, cx, cy, w, h in written:
            full.paste(Image.open(fn), (cx * TILE_PX, cy * TILE_PX))
        Path(preview).mkdir(parents=True, exist_ok=True)
        full.resize((spec["W"] * 8, spec["H"] * 8), Image.LANCZOS).save(Path(preview) / f"{spec['slug']}_full.png")


def main():
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    slugs = {s["slug"]: n for n, s in Z.SPECS.items()}
    keys = [slugs[a] for a in sys.argv[1:] if a in slugs] or list(Z.SPECS)
    for k in keys:
        bake(k, pv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
