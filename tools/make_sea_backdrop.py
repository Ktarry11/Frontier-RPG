#!/usr/bin/env python3
"""
The underwater zone's depth, as layers of sea floor below you (claude/underwater_zone_brief.md, "The look").

    PYTHONPATH=. python3 tools/make_sea_backdrop.py [--preview OUT_DIR] [--placeholders]

Writes the haze layers and the caustics. The far/mid/near layers are Kyle's art now (tools/slice_sea_backdrops.py);
this only writes those where none exist, or over them with --placeholders.

Kyle, 9 Dec 2026: "lets look how gilded canopy is done, i want that style of depth". The Gilded Canopy sells its drop
with layers of its own trees far below (tools/make_canopy_backdrop.py), each scrolled at its own parallax by
ui/tilemap_renderer._draw_sky so the near ones slide over the far ones. The sea does the same with the reef: you swim
over the top of the reef or the kelp, and below you the floor falls away in layers, each smaller, bluer and hazier.

Four moods, one per tier, each three layers and one haze:

    <tier>_far    opaque: the floor a long way down, packed solid, deepest colour
    <tier>_mid    see-through: clumps of coral or kelp with water between that shows the far layer
    <tier>_near   see-through: a few big pieces just under you, the least haze
    <tier>_haze   added (black is nothing): plankton, drifting motes and soft light, the water between the layers

The tiers: shallows (turquoise, sunlit coral and clams), kelp (green-gold kelp stalks), coral (deep blue reef), abyss
(near-black, everything lit by its own glow). Each layer is built from the game's own painterly sea props, packed in
rows so each row covers the one behind it, pushed away by depth, and tiled seamlessly. Placeholders until Kyle's own
backdrop art: real files dropped in assets/tiles/sky/backdrop/ under the same names win.
"""
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/sky/backdrop"
SIZE = 512

T = "assets/tiles/"
CORAL = [T + "azshara/props/az_coral_cluster.png", T + "stranglethorn/props/stv_brain_coral.png",
         T + "stranglethorn/props/stv_coral_outcrop.png", T + "coastal_props/coral_reef_outcrop.png"]
CLAMS = [T + "azshara/props/az_giant_clam.png", T + "dungeon_props/grotto_giant_clam.png"]
KELP = [T + "dungeon_props/grotto_kelp_stalks.png"]
GLOW = [T + "dungeon_props/grotto_glow_coral.png", T + "dungeon_props/glow_coral_cluster.png"]

#: tier -> (water colour the distance pulls toward, far-floor colour, sprites for far, sprites for mid and near,
#:          darken by layer (far, mid, near), haze by layer, glow 0-1 (the abyss lights itself))
TIERS = {
    "shallows": ((40, 214, 224), (150, 226, 210), CORAL + CLAMS, CORAL + CLAMS,
                 (0.86, 0.96, 1.04), (0.38, 0.22, 0.10), 0.0),
    "kelp":     ((30, 168, 120), (70, 140, 80), KELP + CORAL[:1], KELP,
                 (0.78, 0.92, 1.04), (0.42, 0.26, 0.12), 0.0),
    "coral":    ((24, 92, 210), (40, 70, 150), CORAL + CLAMS, CORAL + GLOW[:1],
                 (0.74, 0.88, 1.00), (0.46, 0.28, 0.14), 0.25),
    "abyss":    ((8, 14, 46), (10, 14, 36), GLOW + CORAL[:2], GLOW,
                 (0.40, 0.55, 0.70), (0.60, 0.40, 0.22), 1.0),
}
#: how much each tier's colour is pushed up after hazing (vibrant, Kyle 9 Dec 2026: "i want vibrant and gorgeous")
SATURATE = {"shallows": 1.45, "kelp": 1.35, "coral": 1.45, "abyss": 1.6}
#: layer -> (sprite px, row step, density, groves?, blur, seed offset)
LAYERS = {"far": (60, 15, 1.00, False, 1.4, 0), "mid": (104, 30, 0.55, True, 0.8, 1), "near": (170, 52, 0.28, True, 0.5, 2)}


def _load(paths, px):
    out = []
    for p in paths:
        im = Image.open(ROOT / p).convert("RGBA")
        im = im.crop(im.getbbox())
        s = px / max(im.size)
        out.append(im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS))
    return out


def _wrap_dist(xs, ys, cx, cy):
    dx = np.minimum(abs(xs - cx), SIZE - abs(xs - cx))
    dy = np.minimum(abs(ys - cy), SIZE - abs(ys - cy))
    return dx, dy


def _grove_field(rng, n):
    ys, xs = np.mgrid[0:SIZE, 0:SIZE].astype(np.float32)
    f = np.zeros((SIZE, SIZE), np.float32)
    for _ in range(n):
        cx, cy = rng.uniform(0, SIZE), rng.uniform(0, SIZE)
        r = rng.uniform(SIZE * 0.10, SIZE * 0.19)
        dx, dy = _wrap_dist(xs, ys, cx, cy)
        f = np.maximum(f, np.clip(1.0 - np.hypot(dx, dy * 1.15) / r, 0, 1))
    return f


def _tile_blur(im, r):
    big = Image.new(im.mode, (SIZE * 3, SIZE * 3))
    for i in range(3):
        for j in range(3):
            big.paste(im, (i * SIZE, j * SIZE))
    return big.filter(ImageFilter.GaussianBlur(r)).crop((SIZE, SIZE, SIZE * 2, SIZE * 2))


def make_layer(tier, layer):
    water, floor, far_set, near_set, darken, haze, glow = TIERS[tier]
    px, step, dens, groves, blur, so = LAYERS[layer]
    li = ("far", "mid", "near").index(layer)
    seed = 4100 + 10 * list(TIERS).index(tier) + so
    rng = random.Random(seed)
    sprites = _load(far_set if layer == "far" else near_set, px)
    opaque = layer == "far"
    canvas = Image.new("RGBA", (SIZE, SIZE), (floor + (255,)) if opaque else (0, 0, 0, 0))
    gf = _grove_field(np.random.default_rng(seed), 6 if layer == "mid" else 4) if groves else None
    y = -px
    while y < SIZE + px * 0.2:
        x = rng.uniform(0, step)
        while x < SIZE:
            jx, jy = x + rng.uniform(-step * 0.35, step * 0.35), y + rng.uniform(-step * 0.3, step * 0.3)
            keep = dens if gf is None else dens * 0.15 + 0.95 * gf[int(jy) % SIZE, int(jx) % SIZE]
            if rng.random() < keep:
                t = rng.choice(sprites)
                s = rng.uniform(0.8, 1.15)
                t2 = t.resize((max(1, int(t.width * s)), max(1, int(t.height * s))), Image.LANCZOS)
                if rng.random() < 0.5:
                    t2 = t2.transpose(Image.FLIP_LEFT_RIGHT)
                ox, oy = int(jx - t2.width / 2), int(jy - t2.height * 0.55)
                for dx in (-SIZE, 0, SIZE):
                    for dy in (-SIZE, 0, SIZE):
                        if -t2.width < ox + dx < SIZE and -t2.height < oy + dy < SIZE:
                            canvas.alpha_composite(t2, (ox + dx, oy + dy))
            x += step * rng.uniform(0.75, 1.1)
        y += step * 0.62
    a = np.asarray(canvas).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3:]
    lum = rgb.mean(-1, keepdims=True)
    # pushed away into the water: darker, then toward the water's colour
    rgb = rgb * darken[li]
    rgb = rgb * (1 - haze[li]) + np.array(water, np.float32) * haze[li]
    if glow:
        # the abyss lights itself: what was bright in the sprite (the glowing coral) stays bright and goes cyan-blue
        bright = np.clip((lum - 90) / 120.0, 0, 1) * glow
        rgb = rgb * (1 - bright) + np.array((60, 235, 255), np.float32) * bright
    # vibrant: push colour away from grey
    grey = rgb.mean(-1, keepdims=True)
    rgb = grey + (rgb - grey) * SATURATE[tier]
    if glow:
        rgb = rgb + np.clip((lum - 90) / 120.0, 0, 1) * glow * np.array((30, 90, 120), np.float32)
    ys, xs = np.mgrid[0:SIZE, 0:SIZE].astype(np.float32)
    # a slow light/shadow wash, tileable, and caustic-ish dapple on the shallow floors
    wash = 0.92 + 0.10 * np.sin(xs / SIZE * 2 * np.pi * 2 + 1.3) * np.sin(ys / SIZE * 2 * np.pi + 0.4)
    rgb = rgb * wash[..., None]
    out = Image.fromarray(np.concatenate([np.clip(rgb, 0, 255), al], -1).astype(np.uint8), "RGBA")
    if blur:
        out = _tile_blur(out, blur)
    return out.convert("RGB") if opaque else out


def make_haze(tier):
    """The water between the layers: soft drifting light and plankton motes on black, for adding."""
    water, *_rest, glow = TIERS[tier]
    rng = np.random.default_rng(4200 + list(TIERS).index(tier))
    ys, xs = np.mgrid[0:SIZE, 0:SIZE].astype(np.float32)
    f = np.zeros((SIZE, SIZE), np.float32)
    for _ in range(9):                                   # soft clouds of suspended light
        cx, cy = rng.uniform(0, SIZE, 2)
        r = rng.uniform(SIZE * 0.12, SIZE * 0.28)
        dx, dy = _wrap_dist(xs, ys, cx, cy)
        f += np.clip(1 - np.hypot(dx, dy * 1.4) / r, 0, 1) ** 2 * rng.uniform(0.25, 0.55)
    motes = np.zeros((SIZE, SIZE), np.float32)
    for _ in range(220 if glow < 0.5 else 320):          # plankton: tiny specks, brighter in the dark
        cx, cy = rng.uniform(0, SIZE, 2)
        r = rng.uniform(0.8, 2.2)
        dx, dy = _wrap_dist(xs, ys, cx, cy)
        motes = np.maximum(motes, np.clip(1 - np.hypot(dx, dy) / r, 0, 1) * rng.uniform(0.4, 1.0))
    colour = np.array(water, np.float32) / 255.0
    tint = (colour * 0.6 + 0.4) if glow < 0.5 else np.array((0.35, 0.85, 1.0), np.float32)
    v = np.clip(f, 0, 1)[..., None] * tint * (140 if glow < 0.5 else 70) + motes[..., None] * tint * 230
    im = Image.fromarray(np.clip(v, 0, 255).astype(np.uint8), "RGB")
    return _tile_blur(im, 0.6)


def caustics():
    """Light-only caustics for the shallow floors, from the game's own caustic water tiles: the bright web of lines
    kept, everything else black, for adding. Two of them cross at different scales and drifts in the zone's weather."""
    out = {}
    for name, src, gain in (("uw_caustics_a", "fx_caustics_deep", 1.0), ("uw_caustics_b", "fx_caustics_shallow", 0.8)):
        im = Image.open(ROOT / f"assets/effects/ground/{src}.png").convert("RGB")
        a = np.asarray(im).astype(np.float32)
        lum = a.max(-1)
        # keep only the bright web: a high-pass (lum minus its blurred self), then a soft threshold
        blur = np.asarray(Image.fromarray(lum.astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32)
        web = np.clip((lum - blur - 6) / 40.0, 0, 1) ** 1.3 * gain
        rgb = np.stack([web * 200, web * 245, web * 255], -1)
        out[name] = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB").resize((256, 256), Image.LANCZOS)
    return out


def water_vignette():
    """The water round you (Kyle, 9 Dec 2026: "try to really make it look underwater", and "obviously it gets 'more'
    underwater as it goes down"): a screen-fixed field, multiplied, pale aqua where you are and deepening to blue at
    the edges, the way visibility falls off in water. Each tier uses it harder (world/underwater_effects)."""
    w, h = 494, 324
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xs - w / 2) / (w * 0.62)) ** 2 + ((ys - h / 2) / (h * 0.62)) ** 2)
    k = np.clip(r, 0, 1) ** 1.6
    centre = np.array((205, 238, 240), np.float32)
    edge = np.array((20, 70, 120), np.float32)
    rgb = centre * (1 - k[..., None]) + edge * k[..., None]
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB")


def main(preview_dir=None):
    made = {}
    placeholders = "--placeholders" in sys.argv
    for tier in TIERS:
        for layer in LAYERS:
            im = make_layer(tier, layer)
            # Kyle's real layers (tools/slice_sea_backdrops.py) are never overwritten unless asked
            if placeholders or not (OUT / f"sea_{tier}_{layer}.png").exists():
                im.save(OUT / f"sea_{tier}_{layer}.png")
            made[(tier, layer)] = im
        h = make_haze(tier)
        h.save(OUT / f"sea_{tier}_haze.png")
        made[(tier, "haze")] = h
        print("wrote sea_" + tier + "_{far,mid,near,haze}")
    water_vignette().save(ROOT / "assets/effects/shade/shade_water_depth.png")
    print("wrote shade_water_depth")
    wx = ROOT / "assets/effects/weather"
    for name, im in caustics().items():
        im.save(wx / f"{name}.png")
        print("wrote", wx / f"{name}.png")
    if preview_dir:
        pd = Path(preview_dir)
        pd.mkdir(parents=True, exist_ok=True)
        for tier in TIERS:
            pv = Image.new("RGBA", (SIZE * 2, SIZE * 2))
            for layer, off in (("far", 0), ("mid", 90), ("near", 200)):
                im = made[(tier, layer)].convert("RGBA")
                for i in range(-1, 3):
                    for j in range(-1, 3):
                        if -SIZE < i * SIZE + off < SIZE * 2 and -SIZE < j * SIZE + off // 3 < SIZE * 2:
                            pv.alpha_composite(im, (i * SIZE + off, j * SIZE + off // 3))
                if layer != "near":
                    hz = np.asarray(made[(tier, "haze")]).astype(np.int32)
                    base = np.asarray(pv).astype(np.int32)
                    tiled = np.tile(hz, (2, 2, 1))[:SIZE * 2, :SIZE * 2]
                    base[..., :3] = np.clip(base[..., :3] + (tiled * (0.30 if layer == "far" else 0.18)).astype(np.int32),
                                            0, 255)
                    pv = Image.fromarray(base.astype(np.uint8), "RGBA")
            pv.convert("RGB").resize((SIZE, SIZE)).save(pd / f"sea_{tier}.png")
        print("previews in", pd)


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None)
