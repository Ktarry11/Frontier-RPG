"""
Bake the Scarlet Monastery's grounds (tools/handbuilt_scarlet_monastery.build_grounds). The wings are tools/bake_scarlet_monastery.py.

    PYTHONPATH=. python3 tools/bake_scarlet_grounds.py [--preview DIR]
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M

from tools import handbuilt_scarlet_monastery as SM

_L = "durotar_caves/materials/"
_TF = "tirisfal/materials/"          # already seamless


def _sl(stem):
    """A seamless copy of a Plaguelands ground tile. Kyle's sheet tiles carry a dark rim along their top and bottom
    edges, which tiles into a stripe every few metres; this crops the rim and blends the edges (generated once,
    committed, beside the other shared interior materials)."""
    import numpy as np
    from PIL import Image
    from tools.bake_ashenvale import _seamless
    out = f"{_L}{stem}_sl"
    fn = BD.TEX / (out + ".png")
    if not fn.exists():
        im = Image.open(BD.TEX / f"plaguelands/ground/{stem}.png").convert("RGB")
        w, h = im.size
        im = im.crop((10, 10, w - 10, h - 10)).resize((w, h), Image.LANCZOS)
        a = _seamless(np.asarray(im, np.float32) / 255.0)
        fn.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).save(fn)
    return out


_CFG = dict(ao=0.42, depth=0.90, lip=12, lip_col=(0.62, 0.55, 0.50), deep_dark=0.52, foam_col=(180, 170, 160),
            glows=[])

SPECS = {
    "grounds": dict(
        build="build_grounds_baked", seed=811, slug="sm_grounds", wall_tile="wall", no_smoothing=True,
        materials={"floor": M(_sl("pl_hearthglen_cobble")), "moss": M(_sl("pl_grey_moss")),
                   "wall": M(_L + "sp_keep_wall_dim60")},
        floor_keys=["floor", "moss"], wall_keys=["wall"],
        floors={"moss": [(14, 30, 12, 16)]}, walls={}, pools=[], cfg=_CFG),
}
ZONE = {"grounds": SM.GROUNDS}


class _Shim:
    def __init__(self, build_name, baked):
        self.BAKED = baked
        setattr(self, build_name, getattr(SM, build_name))


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for key in keys:
        spec = SPECS[key]
        BD.SPECS = {key: spec}
        BD.C = _Shim(spec["build"], SM.BAKED[ZONE[key]])
        BD.bake_spec(key, preview=(f"{pv}/sm_{key}.png" if pv else None))
