"""
The Shardcut's chasm, as layers of crystal instead of cloud.

    PYTHONPATH=. python3 tools/make_gemstone_backdrop.py [--preview OUT.png]

Kyle, 29 Nov 2026: "For the chasm we can do the gilded canopy trick but with crystals. I'd love this zone to be
gorgeous blues, purples, basically a gemstone sky map." The Gilded Canopy's drop is layers of treetops
(tools/make_canopy_backdrop.py); the Shardcut's gorge is the same trick with the seam itself: the crystal floor far down,
packed solid, then two looser layers of crystal spires rising toward you, each pushed away into a violet-blue haze.
ui/tilemap_renderer._draw_sky scrolls them at their own parallax, so walking a bridge over the gorge slides the near
spires past the far ones.

    gem_n_far / gem_s_far    opaque, the gorge's crystal floor, packed solid, deepest haze
    gem_n_mid / gem_s_mid    see-through, clusters of spires with gaps that show the floor
    gem_n_near / gem_s_near  see-through, a few big spires close under the bridges, the least haze
  (n the North Shardcut's sapphire, s the South's amethyst)

Made from the crystal sprites already in the game; GEM_SPRITES takes the gemstone sheet's spires first when they land.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import make_canopy_backdrop as C  # noqa: E402

#: the gemstone sheet's spires and clusters when they exist (assets/tiles/caelora/gems/), the crystal props until then
GEMS = sorted((ROOT / "assets/tiles/caelora/gems").glob("cs_gem_*.png"))
GEM_SPRITES = [str(p.relative_to(ROOT)) for p in GEMS] or [
    "assets/tiles/sky/props/sk_crystal_spire.png",
    "assets/tiles/sky/props/sk_crystal_blue.png",
    "assets/tiles/caelora/props/cs_crystal_burst.png",
    "assets/tiles/caelora/props/cs_crystal_dark.png",
    "assets/tiles/sky/props/sk_crystal_boulder.png",
]
#: two sets (Kyle, 29 Nov 2026: "some difference between north an south, a hue shift, gemstone difference"): the North
#: Shardcut's gorge is sapphire, its air deep blue; the South's is amethyst, its air violet. hue: degrees to turn the
#: crystal sprites (they're drawn blue, so the north turns them a little toward cyan and the south well into violet)
SETS = {
    "north": dict(prefix="gem_n", haze=(40, 62, 120), ground=(22, 32, 66), hue=-12,
                  gems=("sapphire", "aquamarine", "cyan", "blue")),
    "south": dict(prefix="gem_s", haze=(86, 48, 124), ground=(44, 24, 66), hue=48,
                  gems=("amethyst", "lilac", "rose", "violet")),
}
#: layer: (sprite px, row step, density 0-1, clusters?, darken, haze, blur, seed)
#: darker and hazier than the ground at every depth, the near layer included (Kyle, 29 Nov 2026: "I want an obvious
#: distance from the walkable ground to the gorge. You do it perfectly in gilded Canopy"): the first pass lit the near
#: gems brighter than the paving, so the drop read as more floor. These sit at the Canopy's levels, a touch darker,
#: because crystal throws its own light where leaves don't
GEM_LAYERS = {
    "far":  (46, 12, 1.00, False, 0.38, 0.58, 1.5, 41),
    "mid":  (84, 24, 0.55, True, 0.47, 0.44, 0.9, 42),
    "near": (140, 42, 0.30, True, 0.56, 0.32, 0.6, 43),
}


def _hue_shifted(paths, deg, out_dir):
    """Copies of the sprites turned round the colour wheel by deg, alpha kept."""
    from PIL import Image
    out_dir.mkdir(parents=True, exist_ok=True)
    made = []
    for p in paths:
        im = Image.open(ROOT / p).convert("RGBA")
        a = im.getchannel("A")
        hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(np.int16)
        hsv[..., 0] = (hsv[..., 0] + int(deg / 360 * 255)) % 256
        rgb = Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB")
        rgb.putalpha(a)
        q = out_dir / Path(p).name
        rgb.save(q)
        made.append(str(q.relative_to(ROOT)))
    return made


def main(preview=None):
    import tempfile
    C.TOP_DOWN = False                    # crystals grow up out of the floor: they keep their up
    made = {}
    for key, cfg in SETS.items():
        tmp = Path(tempfile.mkdtemp(dir=ROOT / "assets/tiles/sky", prefix=".gem_tmp_"))
        try:
            # Kyle's CS22 gems come in both palettes: each half takes its own, as drawn; the hue turn is only for the
            # old blue crystal props, before the gems landed
            own = [p for p in GEM_SPRITES if any(g in Path(p).name for g in cfg["gems"])]
            C.SPRITES = own if GEMS else (_hue_shifted(GEM_SPRITES, cfg["hue"], tmp) if cfg["hue"] else GEM_SPRITES)
            C.HAZE = np.array(cfg["haze"], np.float32)
            C.LAYERS = {f'{cfg["prefix"]}_{k}': v + ((cfg["ground"],) if k == "far" else (None,))
                        for k, v in GEM_LAYERS.items()}
            for name in C.LAYERS:
                im = C.make_layer(name)
                im.save(C.OUT / f"{name}.png")
                made[name] = im
                print("wrote", C.OUT / f"{name}.png")
        finally:
            import shutil
            shutil.rmtree(tmp, ignore_errors=True)
    if preview:
        from PIL import Image
        pv = Image.new("RGBA", (C.SIZE * 4, C.SIZE * 2))
        for col, pre in enumerate(("gem_n", "gem_s")):
            for name, off in ((f"{pre}_far", 0), (f"{pre}_mid", 90), (f"{pre}_near", 200)):
                im = made[name].convert("RGBA")
                for i in range(-1, 3):
                    for j in range(-1, 3):
                        x, y = col * C.SIZE * 2 + i * C.SIZE + off, j * C.SIZE + off // 3
                        if col * C.SIZE * 2 - C.SIZE < x < (col + 1) * C.SIZE * 2 and -C.SIZE < y < C.SIZE * 2:
                            pv.alpha_composite(im, (x, y))
        pv.convert("RGB").save(preview)
        print("preview", preview)


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None)
