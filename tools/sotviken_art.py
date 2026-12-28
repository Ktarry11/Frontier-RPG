"""Sotviken's creatures, its roses, its lamp, its hooks and the gate of the Long Store, made out of pictures we've already got (docs/sotviken_brief.md, 28 Dec 2026).

    PYTHONPATH=. python3 tools/sotviken_art.py
"""
import glob

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from tools.haugland_art import A, made
from tools.petrified_art import turn

#: shadow, middle, light
RED, ROSE, TAR, BRASS, PEARL, IRON, GLOW, ROPE = ((44, 6, 10), (182, 40, 44), (255, 178, 150)), ((58, 8, 26), (206, 62, 92), (255, 206, 214)), ((12, 12, 16), (62, 58, 66), (178, 168, 166)), ((48, 28, 10), (188, 134, 58), (255, 236, 180)), ((60, 56, 80), (178, 172, 200), (255, 250, 255)), ((22, 24, 32), (104, 112, 128), (232, 236, 244)), ((96, 14, 10), (244, 92, 50), (255, 236, 190)), ((44, 30, 16), (164, 124, 74), (244, 222, 176))
ROWS = {
    "th_sweet_gull": ("th_midden_gull", RED, .50, 1.05, True), "th_rose_hare": ("th_antler_hare", ROSE, .40, 1.02, True), "th_walking_rose": ("th_strangler", ROSE, .45, 1.05, True), "th_works_dog": ("th_ember_hound", RED, .45, 1.02, False), "th_store_watch": ("th_gate_guard", TAR, .45, 1.0, True), "th_quay_crab": ("th_pit_crab", RED, .45, 1.05, True),
    "th_rare_fatgull": ("th_rare_spoon_gull", RED, .35, 1.12, False), "th_rare_firstrose": ("th_boss_orchid", ROSE, .30, 1.10, True),     # the Long Store
    "th_store_hand": ("th_flenser", TAR, .50, 1.0, True), "th_barrel_roller": ("th_brewer", RED, .50, 1.0, True), "th_red_drop": ("th_slag_drop", GLOW, .15, 1.12, True),
    "th_boss_beatjar": ("th_jar_thing", GLOW, .20, 1.14, True), "th_boss_crane": ("cs_hauling_golem", TAR, .30, 1.04, True), "th_boss_redbook": ("th_high_keeper", RED, .50, 1.04, True), "th_boss_milerope": ("th_loose_rope", TAR, .25, 1.12, True), "th_boss_harbor": ("th_captain", BRASS, .60, 1.06, False), "th_boss_beforechain": ("th_beast_free", PEARL, .10, 1.12, True),
    # the caves
    "th_runs_eel": ("th_warm_eel", RED, .35, 1.06, True), "th_boss_poured": ("th_boss_lake", GLOW, .10, 1.10, True), "th_wick_moth": ("th_net_moth", BRASS, .35, 1.08, True), "th_boss_wick": ("th_grave_candle", GLOW, .25, 1.14, True),
}


def _open(name):
    im = Image.open(glob.glob(f"assets/**/{name}.png", recursive=True)[0]).convert("RGBA")
    return im.crop(im.getbbox())


def _grown(shape, seed, size, lift=1.18):
    """Real roses, cut to a shape, and darker toward the bottom."""
    tex = Image.open("assets/tiles/frontier_town/roads/cover_bloodrose.png").convert("RGB").resize((300, 300), Image.LANCZOS)
    k = 2
    w, h = size[0] * k, size[1] * k
    m = Image.new("L", (w, h))
    d, rng = ImageDraw.Draw(m), np.random.default_rng(seed)
    for x, y, r in shape:
        for _ in range(26):
            a, q = rng.uniform(0, 6.28), r * rng.uniform(.0, .86)
            b = r * rng.uniform(.20, .42)
            cx, cy = (x + q * np.cos(a)) * k, (y + q * np.sin(a)) * k
            d.ellipse([cx - b * k, cy - b * k, cx + b * k, cy + b * k], fill=255)
    m = m.resize(size, Image.LANCZOS)
    sheet = Image.new("RGB", size)
    for x in range(0, size[0], 300):
        for y in range(0, size[1], 300):
            sheet.paste(tex, (x, y))
    a = np.asarray(m, np.float32) / 255
    edge = np.asarray(m.filter(ImageFilter.GaussianBlur(7)), np.float32) / 255
    yy = np.linspace(1.12, .62, size[1])[:, None]
    px = np.asarray(sheet, np.float32) * (lift * yy * (.30 + .78 * np.clip(edge, 0, 1) ** 1.6))[..., None]
    out = Image.fromarray(np.dstack([px.clip(0, 255), a * 255]).astype(np.uint8), "RGBA")
    ring = Image.new("RGBA", size, (16, 8, 12, 255))
    ring.putalpha(m.filter(ImageFilter.MaxFilter(5)))
    ring.alpha_composite(out)
    return ring


def _hook(stone, keep, turned):
    """A hook as long as a boat, with its chain going out behind it."""
    im = _open("di_crane_hook")
    w, h = im.size
    im = im.crop((int(w * .60), int(h * .14), w, h))
    im = im.crop(im.getbbox())
    im = im.resize((im.width * 480 // im.height, 480), Image.LANCZOS)
    big = Image.new("RGBA", (512, 512))
    big.alpha_composite(im, ((512 - im.width) // 2, 16))
    big = big.rotate(turned, resample=Image.BICUBIC, expand=True)
    big = big.crop(big.getbbox())
    big = turn(big, stone, keep, 1.10)
    return big if isinstance(big, Image.Image) else Image.fromarray(big)


def _brick(name, warm):
    """One of the brick houses, in another brick."""
    a = np.asarray(_open(name)).astype(np.float32)
    hot = ((a[..., 0] > a[..., 2] + 18) & (a[..., :3].mean(axis=2) < 165))[..., None]
    a[..., :3] = np.where(hot, a[..., :3] * warm, a[..., :3]).clip(0, 255)
    return Image.fromarray(a.astype(np.uint8))


def main():
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    made("../props/th_longship", PEARL, .20, 1.08).save(A + "th_rare_emptyboat.png")
    _hook(IRON, .30, 42).save(A + "th_flown_hook.png")
    _hook(BRASS, .20, -20).save(A + "th_racked_hook.png")
    # the harbor town's houses: they're brick, and nobody else on the continent's got any
    for new, old, warm in (("sot_row", "ev_home_row_of_four", (1.06, .74, .72)), ("sot_townhouse", "ev_home_townhouse", (1.02, .74, .78)), ("sot_tall_house", "ev_home_tall_crooked", (1.06, .78, .76)), ("sot_counting_house", "ev_counting_house", (1.04, .74, .74)), ("sot_inn", "ev_inn", (1.06, .76, .70))):
        _brick(old, warm).save(f"assets/buildings/{new}.png")
    _grown([(120, 150, 62), (72, 170, 46), (170, 168, 48), (118, 96, 44)], 5, (240, 232)).save("assets/props/sot_rose_bush.png")
    # an arch of them
    _grown([(150 + 104 * np.cos(t), 156 - 116 * np.sin(t), 34) for t in np.linspace(-.1, np.pi + .1, 12)] + [(46, y, 32) for y in (190, 230, 262)] + [(254, y, 32) for y in (190, 230, 262)], 6, (300, 300)).save("assets/props/sot_rose_arch.png")
    # the great lamp in the square: the giants' own ring of stone, and what's hanging in it is a crystal as big as a house, full to the top with her light
    def lit(name):
        im = turn(_open(name), GLOW, .10, 1.10)
        return im if isinstance(im, Image.Image) else Image.fromarray(im)

    ring, gem = _open("kh_lightning_core"), lit("sk_float_crystal")
    ring = ring.resize((420, ring.height * 420 // ring.width), Image.LANCZOS)
    gem = gem.resize((gem.width * 250 // gem.height, 250), Image.LANCZOS)
    out = Image.new("RGBA", (440, ring.height + 90))
    glow = Image.new("RGBA", out.size)
    ImageDraw.Draw(glow).ellipse([90, 10, 350, 290], fill=(255, 120, 60, 130))
    out.alpha_composite(ring, (10, 90))
    out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)))
    out.alpha_composite(gem, ((440 - gem.width) // 2, 20))
    out.save("assets/props/sot_great_lamp.png")
    # small ones that float over the roofs, and a beacon for the ships
    f = lit("ud_crystal_float")
    f.thumbnail((200, 200), Image.LANCZOS)
    f.save("assets/props/sot_float_light.png")
    b = _open("ae_crystal_beacon")
    top = b.height * 42 // 100
    head = turn(b.crop((0, 0, b.width, top)), GLOW, .10, 1.10)
    b.paste(head if isinstance(head, Image.Image) else Image.fromarray(head), (0, 0))
    b.save("assets/props/sot_beacon.png")
    # the harvest fleet: black hulls, and red sails
    for new, old in (("sot_ship_great", "ae_airship_great"), ("sot_ship_hunter", "ae_airship_war"), ("sot_ship_cutter", "ae_airship_courier")):
        a = np.asarray(_open(old)).astype(np.float32)
        r, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
        lum = a[..., :3].mean(axis=2)
        blue, sail, gold = b_ > r + 14, (lum > 150) & (r - b_ < 95), (r > b_ + 40)
        tone = lambda c: np.clip(lum[..., None] / 128 * np.array(c, np.float32), 0, 255)      # noqa: E731
        px = np.where(blue[..., None], tone((214, 58, 40)), np.where(sail[..., None], tone((112, 24, 30)), np.where(gold[..., None], tone((104, 88, 80)), a[..., :3])))
        Image.fromarray(np.dstack([px, a[..., 3]]).astype(np.uint8), "RGBA").save(f"assets/props/{new}.png")
    # a rack of the throwers' hooks
    rack = _open("th_flensing_rack")
    Image.fromarray((np.asarray(rack).astype(np.float32) * (1.0, .96, .90, 1)).clip(0, 255).astype(np.uint8)).transpose(Image.FLIP_LEFT_RIGHT).save("assets/props/sot_hook_rack.png")
    # the gate of the Long Store: the great doorway, with a jar as big as a house on each side of it
    door, jar = _open("sc_great_doorway"), _open("th_red_jars")
    jar = jar.resize((jar.width * (door.height * 6 // 10) // jar.height, door.height * 6 // 10), Image.LANCZOS)
    out = Image.new("RGBA", (door.width + int(jar.width * 1.2), door.height))
    out.alpha_composite(door, ((out.width - door.width) // 2, 0))
    out.alpha_composite(jar, (0, out.height - jar.height))
    out.alpha_composite(jar.transpose(Image.FLIP_LEFT_RIGHT), (out.width - jar.width, out.height - jar.height))
    out.save("assets/tiles/cave_entrances/ent_th_store_gate.png")


if __name__ == "__main__":
    main()
