"""
Bake the six Durotar cave paintings.

    python3 tools/bake_durotar_caves.py [slug ...] [--preview DIR]

slugs: dustwind tiragarde skull_rock drygulch thunder_ridge grotto   (default: all)

Same pipeline as tools/bake_vot_caves.py (seamless materials -> one continuous
painting, registered as ground+water+obstacle chunks).  Each cave is a SPEC:

  floors: {material: [(cx, cy, rx, ry), ...]}   regions where a floor wins
  walls : {material: [(cx, cy, rx, ry), ...]}   regions where a wall type wins
  floor_weight: {material: w}   optional; how strongly a floor wins inside its regions (default 0.95)
  The first floor / wall material is the base everywhere else.
  pools / lava are read from the built zone (analytic pools + lava tiles).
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

from tools import handbuilt_durotar_caves as C                    # noqa: E402
from tools.bake_vot_caves import (wall_fields, finish_scores,       # noqa: E402
                                  pool_water_scores, make_post)
from tools.terrain_painter import Painter, smoothstep, MASK_PX, TILE_PX  # noqa: E402

TEX = ROOT / "assets/tiles"
CS = "caves/seamless/"
VC = "vot_cluster/"


def M(a, b=None, s=1.0):
    return (a, b, s)


MAT_DIR = ROOT / "assets/tiles/durotar_caves/materials"


def dim(name, f):
    """Darkened copy of a seamless material (generated once, committed)."""
    out = f"durotar_caves/materials/{Path(name).name}_dim{int(f * 100)}"
    fn = TEX / (out + ".png")
    if not fn.exists():
        MAT_DIR.mkdir(parents=True, exist_ok=True)
        im = np.asarray(Image.open(TEX / (name + ".png")).convert("RGB"), np.float32)
        Image.fromarray(np.clip(im * f, 0, 255).astype(np.uint8)).save(fn)
    return out


def tint(name, rgb, tag):
    """A coloured copy of a seamless material (generated once, committed)."""
    out = f"durotar_caves/materials/{Path(name).name}_{tag}"
    fn = TEX / (out + ".png")
    if not fn.exists():
        im = np.asarray(Image.open(TEX / (name + ".png")).convert("RGB"), np.float32)
        im = im.mean(2, keepdims=True) * 0.65 + im * 0.35
        Image.fromarray(np.clip(im * np.array(rgb, np.float32), 0, 255).astype(np.uint8)).save(fn)
    return out


# ---------------------------------------------------------------- the specs
SPECS = {}


SPECS["grotto"] = dict(
    build="build_grotto", seed=97, slug="grotto",
    materials={
        "floor":   M(CS + "gro_cave_floor_a"),
        "sand":    M(dim(CS + "gro_sand_a", 0.62)),
        "temple":  M(CS + "gro_temple_floor_a"),
        "pearl":   M(dim(CS + "gro_pearl_floor_a", 0.60)),
        "deck":    M(dim(CS + "gro_deck_a", 0.9)),
        "kelp":    M(CS + "gro_kelp_floor_a"),
        "deep":    M(CS + "gro_deep_floor_a"),
        "water_s": M(CS + "gro_tidepool_a"),
        "water_d": M(CS + "gro_deep_floor_a"),
        "wall":    M(CS + "gro_cave_wall_a"),
        "coral":   M(CS + "gro_coral_wall_a"),
        "twall":   M(CS + "gro_temple_wall_a"),
        "vent":    M(CS + "gro_vent_wall_a"),
    },
    floor_keys=["floor", "sand", "temple", "pearl", "deck", "kelp", "deep"],
    wall_keys=["wall", "coral", "twall", "vent"],
    floors={
        "sand": [(55, 89, 10, 4), (88, 50, 12, 9), (55, 76, 6, 3)],
        "temple": [(55, 25, 18, 8), (55, 8, 19, 6), (55, 17, 5, 5)],
        "pearl": [(19, 79, 8, 5)],
        "deck": [(25, 50, 13, 8)],
        "kelp": [(92, 76, 9, 5)],
        "deep": [(55, 68, 14, 5)],
    },
    walls={"coral": [(19, 79, 14, 10), (92, 76, 14, 10), (88, 50, 16, 12)],
           "twall": [(55, 25, 24, 12), (55, 8, 24, 10)],
           "vent": [(55, 5, 10, 4), (25, 50, 18, 12)]},
    pools=[C.SG_POOLS],
    cfg=dict(ao=0.42, depth=0.86, lip=20, lip_col=(0.6, 0.9, 1.0), deep_dark=0.5,
             foam_col=(200, 240, 245), glows=[]),
)


# --------------------------------------------------------------- the baker
def region(P, wp, ellipses, noise=None):
    out = np.zeros((P.mh, P.mw), np.float32)
    for (cx, cy, rx, ry) in ellipses:
        out = np.maximum(out, P.blob(cx, cy, rx, ry, 0.8, wp))
    if noise is not None:
        out = out * noise
    return out


def bake_spec(key, preview=None):
    spec = SPECS[key]
    zone, L = getattr(C, spec["build"])()
    # The painting is made of the SMOOTHED floor, and the game smooths the same caves the same way
    # (world/cave_smoothing.py) - listed here, so a cave nobody has rebaked is never changed under
    # its old painting.
    if getattr(zone, "is_cave", False) and not spec.get("no_smoothing"):
        from world.cave_smoothing import smooth, secret_guard, record
        opened = smooth(zone, secret_guard(zone.name))
        record(zone.name, opened)
        print(f"{zone.name}: {len(opened)} snag tiles opened")
        if os.environ.get("SMOOTH_ONLY"):
            return
    P = Painter(zone.width, zone.height, TEX, seed=spec["seed"])
    wall_f, wall, d_in, d_out = wall_fields(P, zone, spec.get("wall_tile", "rock"))
    n_big = P.noise(9.0, key + "_big", octaves=3)
    n_mid = P.noise(4.0, key + "_mid", octaves=3)
    n_fine = P.noise(2.0, key + "_fine", octaves=2)
    wp = P.warp(key + "_regions", amp_tiles=1.5, scale=8.0)
    S = {}
    fk, wk = spec["floor_keys"], spec["wall_keys"]
    S[fk[0]] = np.full_like(n_big, 0.50)
    for k in fk[1:]:
        ell = spec["floors"].get(k, [])
        if not ell:
            S[k] = np.full_like(n_big, -1.0)
            continue
        mod = 0.65 + 0.35 * smoothstep(0.30, 0.60, n_mid)
        # floor_weight: a floor that must win where its regions overlap another's (a cobble path across a
        # lawn) is weighted up; every other floor keeps the 0.95 every spec was baked with.
        w = spec.get("floor_weight", {}).get(k, 0.95)
        S[k] = (0.10 + w * region(P, wp, ell) * mod).astype(np.float32)
    S[wk[0]] = np.full_like(n_big, 0.0)
    for k in wk[1:]:
        ell = spec["walls"].get(k, [])
        if not ell:
            S[k] = np.full_like(n_big, -1.0)
            continue
        S[k] = (-0.8 + 2.6 * region(P, wp, ell) * smoothstep(0.30, 0.58, n_mid + 0.15 * n_fine)).astype(np.float32)
    # EXACT REGIONS (Dire Maul, 21 Dec 2026): floor_masks and wall_masks are {key: tile grid of bools}, for a built place
    # whose floor changes at a doorway rather than fading out in a blob. Later keys win where two overlap.
    masks = {**spec.get("floor_masks", {}), **spec.get("glow_masks", {})}
    for group, base, keys in (("floor_masks", 0.0, fk), ("wall_masks", 0.0, wk)):
        for i, (k, grid) in enumerate(spec.get(group, {}).items()):
            soft = P.tile_mask(grid, 0.5, spec.get("mask_noise", 0.05), key + "_" + k, sigma=0.55, soft=True)
            S[k] = np.where(soft > 0, 1.2 + 0.02 * i + 6 * np.clip(soft, 0, 0.3), -1.0).astype(np.float32)
    # FLOOR SHAPES (23 Dec 2026): {key: a tools/zone_shapes.py shape}, for a drawing on the floor too fine for a tile grid.
    shapes = spec.get("floor_shapes", {})
    for i, (k, sh) in enumerate(shapes.items()):
        v = sh(P.gx, P.gy)
        S[k] = np.where(v > 0, 1.6 + 0.5 * i + 6 * np.clip(v, 0, 0.3), -1.0).astype(np.float32)
    S = finish_scores(S, fk, wk, wall_f, d_in, n_big)

    fields = dict(wall_f=wall_f.astype(np.float32), d_in=d_in.astype(np.float32),
                  d_out=d_out.astype(np.float32))
    # GLOWING FLOORS. A general version of the lava field below, because the Glittervein dungeon's
    # only light source is its crystal and there was no way to say so: glows[] needs a distance
    # field and the only ones that existed were d_lava and the water pools. Any floor key named in
    # glow_floors gets a d_<key> field built from the same rects that paint it, so a spec can light
    # its rooms from whatever material is actually in them.
    for gk in spec.get("glow_floors", ()):
        ell = spec["floors"].get(gk, [])
        if gk in shapes:
            m = (shapes[gk](P.gx, P.gy) > 0) & (wall_f <= 0.1)
            fields[f"d_{gk}"] = ndi.gaussian_filter(P.edt(~m) / MASK_PX, 1.0).astype(np.float32)
            continue
        if gk in masks:                                             # an exact region (glow_masks), measured the same way
            m = (P.tile_mask(masks[gk], 0.5, 0.05, key + "_glow_" + gk, sigma=0.8)) & (wall_f <= 0.1)
            fields[f"d_{gk}"] = ndi.gaussian_filter(P.edt(~m) / MASK_PX, 1.0).astype(np.float32)
            continue
        if not ell:
            continue
        # MASKED TO ACTUAL FLOOR. A floors rect is a box, and the parts of it that fall inside
        # solid rock still make a glow source - which put big soft discs of light on stone several
        # galleries away from any crystal, reading as a lighting bug rather than a lit room.
        m = (region(P, wp, ell) > 0.25) & (wall_f <= 0.1)
        fields[f"d_{gk}"] = ndi.gaussian_filter(P.edt(~m) / MASK_PX, 1.0).astype(np.float32)

    # lava tiles
    if spec.get("lava"):
        lava_b = np.array([[b == "lava" for b in row] for row in zone.base_layer])
        lava_f = P.tile_mask(lava_b, 0.5, 0.18, key + "_lavam", sigma=0.9, soft=True)
        d_lava = ndi.gaussian_filter(P.edt(~(lava_f > 0)) / MASK_PX, 1.0)
        S["lava"] = (1.4 + 10 * np.clip(lava_f, -0.4, 0.6)).astype(np.float32)
        for k in fk:
            S[k] = np.where(lava_f > 0.05, -2.0, S[k]).astype(np.float32)
        S["lava"] = np.where(wall_f > 0.1, -2.0, S["lava"]).astype(np.float32)
        fields["d_lava"] = d_lava.astype(np.float32)
    # analytic water pools
    if spec["pools"]:
        pools = [pl for grp in spec["pools"] for pl in grp]
        s, d = pool_water_scores(P, S, pools)
        inw = s > 0.45
        for k in fk:
            S[k] = np.where(inw, -2.0, S[k]).astype(np.float32)
        fields["pool_s"] = s.astype(np.float32)
        fields["pool_d"] = d.astype(np.float32)
    # water read from the built zone's shallow/deep water TILES (old-Builder dungeons, e.g. Blackfathom Deeps)
    if spec.get("tile_water"):
        sh_b = np.array([[b in ("shallow_water", "deep_water") for b in row] for row in zone.base_layer])
        dp_b = np.array([[b == "deep_water" for b in row] for row in zone.base_layer])
        s = np.clip(4 * P.tile_mask(sh_b, 0.5, 0.15, key + "_ws", sigma=0.9, soft=True), -4, 6)
        d = np.clip(4 * P.tile_mask(dp_b, 0.5, 0.15, key + "_wd", sigma=0.9, soft=True), -6, 6) if dp_b.any() \
            else np.full_like(s, -4.0)
        S["water_s"] = (1.6 + 10 * s).astype(np.float32)
        S["water_d"] = (1.6 + 10 * s + 10 * d).astype(np.float32)
        inw = s > 0.45
        for k in fk:
            S[k] = np.where(inw, -2.0, S[k]).astype(np.float32)
        for k in wk:
            S[k] = np.where(inw, -2.0, S[k]).astype(np.float32)
        fields["pool_s"] = s.astype(np.float32)
        fields["pool_d"] = d.astype(np.float32)
    mats = dict(spec["materials"])
    # drop materials with no score (e.g. water when no pools)
    for k in list(mats):
        if k not in S:
            del mats[k]
    cfg = dict(spec["cfg"])
    cfg["foam_col"] = np.array(cfg["foam_col"], np.float32)
    P.fields = fields
    out = ROOT / C.BAKED.format(spec["slug"])
    written = P.bake(mats, S, out, chunk_tiles=20, post=make_post(cfg), hscale=0.20)
    print(f"{zone.name}: baked {len(written)} chunks -> {out}")
    if preview:
        full = Image.new("RGB", (zone.width * TILE_PX, zone.height * TILE_PX))
        for fn, cx, cy, w, h in written:
            full.paste(Image.open(fn), (cx * TILE_PX, cy * TILE_PX))
        Path(preview).mkdir(parents=True, exist_ok=True)
        pth = Path(preview) / f"{spec['slug']}_full.png"
        full.resize((zone.width * 12, zone.height * 12), Image.LANCZOS).save(pth)
        print("preview", pth)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    if pv and pv in args:
        args.remove(pv)
    for k in (args or list(SPECS)):
        bake_spec(k, pv)
