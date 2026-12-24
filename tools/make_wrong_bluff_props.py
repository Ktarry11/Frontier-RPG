#!/usr/bin/env python3
"""Thunder Bluff, put back up by somebody who'd only had it described to them -> assets/tiles/fallen_bluff/props/fb_*.png.

Kyle, 23 Dec 2026: "Try to have the bluffs somewhat recognized, just slightly. Rebuilt but very very very wrong." So these are
our own tauren tents and totems (assets/buildings) taken apart and put together badly: no door, upside down, one stood on
another, the totem's faces in the wrong order. All of them go the dark red of everything under the eclipse.

    PYTHONPATH=. python3 tools/make_wrong_bluff_props.py
"""
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
B, OUT = ROOT / "assets/buildings", ROOT / "assets/tiles/fallen_bluff/props"


def load(name):
    a = Image.open(B / f"{name}.png").convert("RGBA")
    a = a.crop(a.getbbox())
    if a.width > 620:
        a = a.resize((620, round(a.height * 620 / a.width)), Image.LANCZOS)
    return a


def sick(a, much=1.0):
    """The eclipse's colour: the blue and green go out of it, the canvas goes the colour of raw hide."""
    v = np.asarray(a).astype(np.float32)
    rgb, al = v[..., :3], v[..., 3:]
    g = rgb @ np.array([.35, .5, .15], np.float32)
    red = np.stack([g * 1.0 + 18, g * .50, g * .44], -1)
    out = rgb * (1 - .72 * much) + red * (.72 * much)
    return Image.fromarray(np.concatenate([np.clip(out * .74, 0, 255), al], -1).astype(np.uint8))


def flip(a):
    return a.transpose(Image.FLIP_TOP_BOTTOM)


def canvas(w, h):
    return Image.new("RGBA", (int(w), int(h)))


def stitches(d, pts, step=17, size=9):
    """A crooked seam, sewn by something that hasn't got the hang of thread."""
    r = random.Random(7)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5 / step))
        d.line([(x0, y0), (x1, y1)], fill=(40, 10, 12, 255), width=4)
        for i in range(n):
            x, y = x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i + .5) / n
            k = size + r.uniform(-3, 4)
            d.line([(x - k, y - r.uniform(-4, 4)), (x + k, y + r.uniform(-4, 4))], fill=(214, 186, 150, 255), width=4)


def over_door(a, box, frm):
    """Cover a door with canvas from beside it, and sew it shut."""
    x0, y0, x1, y1 = (int(v) for v in (box[0] * a.width, box[1] * a.height, box[2] * a.width, box[3] * a.height))
    patch = a.crop((int(frm * a.width), y0, int(frm * a.width) + x1 - x0, y1))
    m = Image.new("L", patch.size, 0)
    ImageDraw.Draw(m).rectangle([5, 5, m.width - 5, m.height + 5], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(4))
    a.paste(patch, (x0, y0), Image.composite(m, Image.new("L", m.size, 0), patch.getchannel("A")))
    d = ImageDraw.Draw(a)
    mid = (x0 + x1) / 2
    stitches(d, [(mid - 6, y0 + 4), (mid + 8, (y0 + y1) / 2), (mid - 4, y1 - 4)])
    return a


def shuffled(a, parts, seed):
    """A totem pole with its faces in the wrong order, and some of them the wrong way up."""
    r = random.Random(seed)
    h = a.height // parts
    bits = [a.crop((0, i * h, a.width, (i + 1) * h)) for i in range(parts)]
    order = list(range(parts))
    while any(i == o for i, o in enumerate(order)):
        r.shuffle(order)
    out = canvas(a.width * 1.3, a.height)
    for i, o in enumerate(order):
        b = flip(bits[o]) if r.random() < .5 else bits[o]
        out.alpha_composite(b, (int(a.width * .15 + r.uniform(-.09, .09) * a.width), i * h))
    return out


def save(name, a):
    a = a.crop(a.getbbox())
    k = min(1, 560 / max(a.size))
    a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS)
    a.save(OUT / f"{name}.png")
    print(name, a.size)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    great, elder, spirit, tent, lodge, hearth = (load(n) for n in ("tau_great_lodge", "tau_elder_lodge", "tau_spirit_lodge", "mg_tauren_tent",
                                                                   "mg_tauren_lodge", "tau_hearth_lodge"))
    # sewn shut
    save("fb_tent_shut", sick(over_door(great.copy(), (.40, .56, .60, .93), .16)))
    save("fb_lodge_shut", sick(over_door(elder.copy(), (.40, .60, .62, .95), .14)))
    # pitched upside down
    save("fb_tent_upside", sick(flip(tent)))
    save("fb_lodge_upside", sick(flip(spirit)))
    # one stood on its head on top of another
    a, b = lodge, flip(lodge.resize((int(lodge.width * .86), int(lodge.height * .86)), Image.LANCZOS))
    c = canvas(a.width, a.height + b.height * .78)
    c.alpha_composite(b, ((a.width - b.width) // 2, 0))
    c.alpha_composite(a, (0, int(b.height * .78)))
    save("fb_tent_hourglass", sick(c))
    # three, one out of the top of the next
    c, y = canvas(great.width, great.height * 2.0), great.height * 2.0
    for k in (1.0, .72, .5):
        t = great.resize((int(great.width * k), int(great.height * k)), Image.LANCZOS)
        y -= t.height * (1 if k == 1 else .70)
        c.alpha_composite(t, (int((great.width - t.width) / 2 + (1 - k) * 34), int(max(0, y))))
        if k == 1:
            y += 0
    save("fb_tent_stack", sick(c))
    save("fb_hall", sick(hearth))
    save("fb_totem_wrong_a", sick(shuffled(load("tau_totem_pole"), 5, 3), .8))
    save("fb_totem_wrong_b", sick(shuffled(load("mg_tauren_totem"), 4, 5), .8))
    # the great totem that stood in the middle of the city, put back a piece at a time with whatever came to hand
    a, b = shuffled(load("tau_totem_pole"), 5, 9), shuffled(load("mg_tauren_totem"), 4, 8)
    b = b.resize((int(b.width * a.width / b.width * 1.5), int(b.height * a.width / b.width * 1.5)), Image.LANCZOS)
    c = canvas(b.width, a.height + b.height)
    c.alpha_composite(flip(a), ((b.width - a.width) // 2, 0))
    c.alpha_composite(b, (0, a.height - 8))
    save("fb_great_totem_wrong", sick(c, .8))
    save("fb_banner_upside", sick(flip(load("fb_thunder_bluff")), .7))
    save("fb_lodge_down", sick(load("tau_lodge_collapsed")))
    save("fb_cookfire_cold", sick(load("mg_tauren_cookfire"), 1.0))


if __name__ == "__main__":
    main()
