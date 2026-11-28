"""
The Gilded Canopy's drop, as layers of trees instead of cloud.

    PYTHONPATH=. python3 tools/make_canopy_backdrop.py [--preview OUT.png]

Kyle, 28 Nov 2026: "for the entire guilded canopy zone rather than having bridges over the clouds, we can have them
appearing like they're over golden forests? Similar to the art we use for zeppelin tower zones and freewind post",
"So it looks like layers of trees".

Freewind sells its height with the canyon floor painted from the zone's own tiles and pushed away. The Canopy does
the same with its own trees, three times over: the forest floor's crowns packed solid far below, then two looser
layers of treetops between it and you. ui/tilemap_renderer._draw_sky draws them back to front, each scrolled at its
own parallax, so walking a branch bridge slides the near crowns past the far ones and the depth reads on its own.

Each layer is made from the zone's own tree sprites (the player has just walked past them), packed in rows so every
row's crowns cover the trunks of the row behind, then pushed away by depth: smaller, darker, hazier toward the
canopy's gold-green air. Tiled seamlessly: every tree near an edge is drawn again across it.

    canopy_far   opaque, the forest floor's canopy, packed solid, deepest haze
    canopy_mid   see-through, groves of crowns with gaps that show the far layer
    canopy_near  see-through, a few big crowns close under the bridges, the least haze
"""
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/tiles/sky/backdrop"
#: Kyle's CS16 (28 Nov 2026): tree crowns drawn from directly above, so the layers are treetops with no trunks showing.
#: The side-view trees are the fallback if the crowns aren't there.
CROWNS = sorted((ROOT / "assets/tiles/caelora/crowns").glob("cs_crown_*.png"))
SPRITES = [str(p.relative_to(ROOT)) for p in CROWNS if "autumn" not in p.name and "misty" not in p.name] or [
    "assets/tiles/caelora/props/cs_great_tree.png",
    "assets/tiles/sky/props/sk_gold_tree.png",
    "assets/tiles/sky/props/sk_weeping_gold.png",
    "assets/tiles/caelora/props/cs_young_tree.png",
]
TOP_DOWN = bool(CROWNS)
SIZE = 512
#: the canopy's air: the colour distance pulls everything toward
HAZE = np.array([128, 140, 112], np.float32)

#: name: (tree px, row step, density 0-1, groves?, darken, haze, blur, seed, ground colour or None)
LAYERS = {
    "canopy_far":  (54, 13, 1.00, False, 0.44, 0.56, 1.4, 31, (52, 56, 34)),
    "canopy_mid":  (92, 26, 0.55, True, 0.52, 0.42, 0.8, 32, None),
    "canopy_near": (150, 44, 0.30, True, 0.60, 0.30, 0.5, 33, None),
}


def _load(px):
    out = []
    for p in SPRITES:
        im = Image.open(ROOT / p).convert("RGBA")
        bb = im.getbbox()
        im = im.crop(bb)
        s = px / max(im.size)
        out.append(im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS))
    return out


def _grove_field(rng, n=7):
    """A tileable 0-1 field of soft round groves, so the see-through layers come in clumps with sky between."""
    ys, xs = np.mgrid[0:SIZE, 0:SIZE].astype(np.float32)
    f = np.zeros((SIZE, SIZE), np.float32)
    for _ in range(n):
        cx, cy = rng.uniform(0, SIZE), rng.uniform(0, SIZE)
        r = rng.uniform(SIZE * 0.10, SIZE * 0.19)
        dx = np.minimum(abs(xs - cx), SIZE - abs(xs - cx))
        dy = np.minimum(abs(ys - cy), SIZE - abs(ys - cy))
        f = np.maximum(f, np.clip(1.0 - np.hypot(dx, dy * 1.15) / r, 0, 1))
    return f


def make_layer(name):
    px, step, dens, groves, darken, haze, blur, seed, ground = LAYERS[name]
    rng = random.Random(seed)
    trees = _load(px)
    canvas = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0) if ground is None else ground + (255,))
    gf = _grove_field(np.random.default_rng(seed), n=6 if name == "canopy_mid" else 4) if groves else None
    # rows top to bottom, so each row's crowns cover the trunks of the one behind it
    y = -px
    while y < SIZE + px * 0.2:
        x = rng.uniform(0, step)
        while x < SIZE:
            jx, jy = x + rng.uniform(-step * 0.35, step * 0.35), y + rng.uniform(-step * 0.3, step * 0.3)
            keep = dens
            if gf is not None:
                keep = dens * 0.15 + 0.95 * gf[int(jy) % SIZE, int(jx) % SIZE]
            if rng.random() < keep:
                t = rng.choice(trees)
                s = rng.uniform(0.82, 1.15)
                t2 = t.resize((max(1, int(t.width * s)), max(1, int(t.height * s))), Image.LANCZOS)
                if rng.random() < 0.5:
                    t2 = t2.transpose(Image.FLIP_LEFT_RIGHT)
                if TOP_DOWN:
                    # from above a crown has no up: any turn, and flipped either way
                    t2 = t2.rotate(rng.choice((0, 90, 180, 270)), expand=True)
                ox, oy = int(jx - t2.width / 2), int(jy - t2.height * (0.5 if TOP_DOWN else 0.55))
                for dx in (-SIZE, 0, SIZE):
                    for dy in (-SIZE, 0, SIZE):
                        canvas.alpha_composite(t2, (ox + dx, oy + dy)) if (
                            -t2.width < ox + dx < SIZE and -t2.height < oy + dy < SIZE) else None
            x += step * rng.uniform(0.75, 1.1)
        y += step * 0.62
    a = np.asarray(canvas).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3:]
    # pushed away: darker, then toward the canopy's air, a touch blurred
    rgb = rgb * darken
    rgb = rgb * (1 - haze) + HAZE * haze
    # a slow light/shadow wash, tileable, so the layer isn't one flat value
    ys, xs = np.mgrid[0:SIZE, 0:SIZE].astype(np.float32)
    wash = 0.92 + 0.10 * np.sin(xs / SIZE * 2 * np.pi * 2 + 1.3) * np.sin(ys / SIZE * 2 * np.pi * 1 + 0.4)
    rgb = rgb * wash[..., None]
    out = Image.fromarray(np.concatenate([np.clip(rgb, 0, 255), al], -1).astype(np.uint8), "RGBA")
    if blur:
        # blur on a 3x3 tiling so the seams stay seamless
        big = Image.new("RGBA", (SIZE * 3, SIZE * 3))
        for i in range(3):
            for j in range(3):
                big.paste(out, (i * SIZE, j * SIZE))
        out = big.filter(ImageFilter.GaussianBlur(blur)).crop((SIZE, SIZE, SIZE * 2, SIZE * 2))
    if ground is not None:
        out = out.convert("RGB")
    return out


def main(preview=None):
    made = {}
    for name in LAYERS:
        im = make_layer(name)
        im.save(OUT / f"{name}.png")
        made[name] = im
        print("wrote", OUT / f"{name}.png")
    if preview:
        # what the renderer does, still: far, then mid and near over it, offset as if the camera had moved
        pv = Image.new("RGBA", (SIZE * 2, SIZE * 2))
        for name, off in (("canopy_far", 0), ("canopy_mid", 90), ("canopy_near", 200)):
            im = made[name].convert("RGBA")
            for i in range(-1, 3):
                for j in range(-1, 3):
                    pv.alpha_composite(im, (i * SIZE + off, j * SIZE + off // 3)) if (
                        -SIZE < i * SIZE + off < SIZE * 2 and -SIZE < j * SIZE + off // 3 < SIZE * 2) else None
        pv.convert("RGB").save(preview)
        print("preview", preview)


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None)
