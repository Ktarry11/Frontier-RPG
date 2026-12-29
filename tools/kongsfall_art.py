"""Kongsfall's creatures, made out of pictures we've already got (docs/kongsfall_brief.md, 28 Dec 2026). The bosses, the sentry, the herald,
the hound and the queen of the ravens have their own pictures, off Kyle's sheet (tools/slice_t2_boss_art.py). The rest of them are here.

    PYTHONPATH=. python3 tools/kongsfall_art.py
"""
from tools.haugland_art import A, made

#: shadow, middle, light
NIGHT, GOLD, MOON, GLASS, PAPER, STAR, DUSK = (((8, 10, 34), (54, 62, 128), (214, 224, 255)), ((60, 34, 6), (216, 162, 50), (255, 244, 190)), ((46, 54, 84), (176, 190, 222), (255, 255, 255)), ((6, 6, 12), (48, 50, 66), (236, 240, 255)), ((82, 66, 44), (226, 210, 172), (255, 252, 238)), ((20, 26, 84), (108, 140, 236), (244, 250, 255)), ((70, 22, 30), (226, 124, 78), (255, 226, 160)))
ROWS = {
    # out on the crown
 "th_nightbell": ("dn_jelly", STAR, .20, 1.05, True), "th_gilt_crab": ("cs_glasswater_crab", GOLD, .20, 1.04, True), "th_crown_beetle": ("bn_beetle", GOLD, .15, 1.06, True), "th_glass_raven": ("dn_crow", GLASS, .10, 1.10, True),
    "th_rare_comethound": ("cs_royal_skyhound", STAR, .35, 1.08, True), "th_rare_lastsentry": ("um_sand_held_knight", GOLD, .45, 1.02, True),
    # the Long Audience
    "th_under_usher": ("cv_palace_guard", NIGHT, .35, 1.04, True), "th_gilded_halberd": ("kw_poured_guard", GOLD, .20, 1.04, True), "th_loose_petition": ("cs_bookswarm", PAPER, .30, 1.04, True), "th_stair_candle": ("sk_gold_wisp", GOLD, .60, 1.02, True), "th_hung_hail": ("th_draft", STAR, .20, 1.05, True),

    # the caves
    "th_gold_grub": ("th_cabbage_grub", GOLD, .15, 1.06, True), "th_starfry": ("th_stray_spark", STAR, .25, 1.06, True),
}


#: how tall everybody stands, in tiles, next to a player
TALL = {"human/male": 2.4, "human/female": 2.3, "orc": 2.6, "dwarf": 1.9, "gnome": 1.5, "goblin": 1.6, "troll": 2.8, "tauren": 3.2, "forsaken": 2.35, "blood_elf": 2.45, "oaren": 2.6, "kharad": 5.0}
PX = 52                                 # to a tile
LINES = 10


def line():
    """Pieces of the line itself, five or six people to each, one behind another: assets/props/kon_line_1 to 10, all standing on the one bottom edge."""
    import random
    import re
    from pathlib import Path

    from PIL import Image
    r = random.Random(44119)
    folk = {race: sorted(p for p in Path("assets/npcs", race).iterdir() if (p / "down.png").exists() and (race in ("dwarf", "gnome", "goblin") or re.search(r"_[mwp]\d+$", p.name))) for race in TALL if race != "kharad"}
    folk["kharad"] = sorted(p for p in Path("assets/npcs/kharad").iterdir() if (p / "down.png").exists())
    used = set()
    for i in range(1, LINES + 1):
        races = r.sample([x for x in TALL if x != "kharad"], 5)
        if i % 4 == 1:
            races[r.randrange(1, 4)] = "kharad"
        people, x = [], 0
        for race in races:
            who = r.choice([p for p in folk[race] if p not in used])
            used.add(who)
            im = Image.open(who / "down.png").convert("RGBA")
            im = im.crop(im.getbbox())
            h = round(TALL[race] * PX * r.uniform(.95, 1.04))
            im = im.resize((max(1, im.width * h // im.height), h), Image.LANCZOS)
            if r.random() < .5:
                im = im.transpose(Image.FLIP_LEFT_RIGHT)
            people.append((im, x, r.randrange(0, 9)))
            x += round(im.width * .5) + r.randrange(26, 38)
        W, H = max(x0 + im.width for im, x0, _d in people), -(-max(im.height + d for im, _x, d in people) // PX) * PX                    # whole tiles
        out = Image.new("RGBA", (W, H))
        for im, x0, d in sorted(people, key=lambda p: -p[2]):
            out.alpha_composite(im, (x0, H - im.height - d))
        out.save(f"assets/props/kon_line_{i}.png", optimize=True)
        print(f"kon_line_{i}", out.size, round(H / PX, 1))


def main():
    line()
    for out, row in ROWS.items():
        made(*row).save(A + out + ".png")
    print(len(ROWS), "made")


if __name__ == "__main__":
    main()
