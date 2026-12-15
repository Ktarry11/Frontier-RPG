"""
The Tilting Fields' drifting plots (tools/handbuilt_caelora_tilting_fields.DRIFTS): chunks of field that broke off a
leaning island and float past its low edge, still carrying what stood on them. Composited from existing art, a floating
chunk with a crop or a fence on top, so no new sheet was needed.

    python3 tools/make_tf_drifts.py
"""
import glob

from PIL import Image

OUT = "assets/tiles/caelora/props/"

#: (name, the chunk, what's on it, its width as a share of the chunk's, how far down the top it sits, nudge right)
DRIFTS = [
    ("tf_drift_haystack", "cs_floating_chunk", "cs_haystack", 0.42, 0.18, 0),
    ("tf_drift_scarecrow", "sk_float_rock", "cs_scarecrow", 0.38, 0.16, 8),
    ("tf_drift_cabbage", "sk_root_chunk", "cs_sky_cabbage", 0.55, 0.14, 0),
    ("tf_drift_wheat", "cs_floating_chunk", "cs_sky_wheat", 0.55, 0.16, 0),
    ("tf_drift_gate", "ff_falling_chunk", "cs_farm_gate", 0.40, 0.12, 0),
]


def _load(name):
    path = [p for p in glob.glob(f"assets/**/{name}.png", recursive=True) if "icon" not in p and "/tf_" not in p][0]
    im = Image.open(path).convert("RGBA")
    return im.crop(im.getbbox())


def make(name, chunk, top, share, down, dx):
    c, t = _load(chunk), _load(top)
    tw = int(c.width * share)
    t = t.resize((tw, int(t.height * tw / t.width)), Image.LANCZOS)
    alpha = c.split()[3]
    surface = next(y for y in range(c.height) if alpha.getpixel((c.width // 2, y)) > 128) + int(c.height * down)
    out = Image.new("RGBA", (c.width, c.height + t.height), (0, 0, 0, 0))
    out.alpha_composite(c, (0, t.height))
    out.alpha_composite(t, ((c.width - tw) // 2 + dx, surface))
    out.crop(out.getbbox()).save(f"{OUT}{name}.png")


if __name__ == "__main__":
    for row in DRIFTS:
        make(*row)
        print("wrote", row[0])
