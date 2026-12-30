"""What the Eighteen Thrones wants that Kyle didn't draw, made out of pictures we've already got (30 Dec 2026): the household, what the kings call in, the landmarks, the door, the key, the material and the mount. The twelve kings and the Oath are his
own (sheets KB1 and KB2).

    PYTHONPATH=.:tools python3 tools/eighteen_thrones_art.py
"""
from PIL import Image

from tools.haugland_art import A, made, pile
from tools.himmelhval_art import _fit, _glow, _outline, _prop

MARBLE, NAVY, GOLD = ((52, 50, 58), (168, 164, 166), (252, 250, 244)), ((12, 14, 40), (52, 66, 128), (206, 214, 250)), ((60, 34, 6), (206, 150, 48), (255, 240, 180))
SEA, MOSS, STRAW = ((8, 24, 36), (44, 108, 122), (196, 236, 228)), ((18, 26, 14), (92, 110, 54), (222, 226, 160)), ((66, 42, 12), (204, 164, 76), (255, 242, 188))
SNOW, EMBER, IRON = ((24, 40, 76), (128, 168, 214), (246, 252, 255)), ((46, 12, 8), (196, 74, 30), (255, 220, 130)), ((16, 16, 22), (84, 86, 98), (212, 216, 226))
STAR, STORM, LEAF = ((14, 8, 40), (84, 56, 156), (236, 214, 255)), ((18, 16, 60), (94, 88, 214), (230, 234, 255)), ((58, 18, 10), (190, 84, 34), (255, 214, 120))
#: name -> (the picture it's made from, ramp, how much of its own color it keeps, gain, flip)
MADE = {
    "et_footman": ("dm_noble_host", NAVY, .40, 1.0, True), "et_courtier": ("az_ghost_noble", MARBLE, .06, 1.02, False), "et_lion": ("sk_sky_lion", ((56, 18, 26), (166, 72, 62), (246, 208, 140)), .30, .98, True),
    "et_lady": ("dw_dancing_ghost", ((40, 24, 48), (150, 104, 138), (252, 230, 226)), .30, 1.0, True), "et_halberdier": ("cw_monument_sentinel", NAVY, .45, 1.0, True),
    "et_harbormaster": ("hin_landing_ghost", SEA, .20, .98, True), "et_mourner": ("dg_weeping_figurehead", ((14, 30, 34), (64, 118, 116), (206, 232, 222)), .30, 1.0, True), "et_bog_candle": ("th_grave_candle", MOSS, .35, 1.08, True),
    "et_ox": ("th_grass_ox", ((22, 26, 14), (84, 92, 50), (214, 210, 150)), .55, .95, True), "et_reaper": ("tf_bolted_scarecrow", STRAW, .40, 1.0, True),
    "et_huntress": ("th_hunter", LEAF, .35, 1.0, True), "et_stag": ("md_dreamt_stag", ((40, 40, 30), (150, 170, 110), (255, 226, 236)), .45, 1.02, True), "et_lancer": ("sc_knight", STORM, .18, 1.02, True),
    "et_straggler": ("ps_frozen_hunter", SNOW, .40, .98, True), "et_owl": ("th_mound_owl", SNOW, .12, 1.10, True),
    "et_smith": ("uf_forge_golem", EMBER, .55, 1.0, True), "et_lamp_imp": ("dh_starved_light", ((80, 30, 10), (240, 150, 50), (255, 246, 206)), .45, 1.08, True), "et_wax": ("kw_wax_knight", ((70, 34, 24), (206, 150, 120), (255, 242, 224)), .35, 1.02, True),
    "et_loose_chain": ("th_chain_link_beast", IRON, .30, 1.0, True), "et_hauler": ("hv_chainguard", ((22, 14, 18), (98, 78, 84), (226, 208, 200)), .35, 1.0, True),
    "et_star_guard": ("pf_knight", STAR, .20, .98, True), "et_promise": ("cs_starchart_spectre", STAR, .45, 1.05, True), "et_voice": ("sf_breath_wraith", ((26, 22, 60), (120, 116, 190), (246, 240, 255)), .25, 1.05, True),
    "et_splinter": ("cs_fallen_starlight", GOLD, .40, 1.0, True), "et_weigher": ("um_weeping_orrery", GOLD, .60, 1.0, True),
    # ---- what the kings call in
    "et_kingsman": ("pf_knight", MARBLE, .03, 1.05, False), "et_crewman": ("hin_landing_ghost", ((10, 26, 40), (56, 96, 130), (206, 232, 244)), .20, 1.0, False), "et_marsh_light": ("th_table_candle", ((30, 40, 10), (150, 190, 40), (250, 255, 190)), .15, 1.05, False),
    "et_kind_light": ("th_table_candle", ((60, 40, 20), (240, 200, 120), (255, 252, 236)), .10, 1.15, True), "et_hound": ("th_ember_hound", LEAF, .30, 1.0, True), "et_ball": ("cs_star_wisp", STORM, .30, 1.10, False),
    "et_facet": ("sr_choir_shard", ((20, 22, 60), (108, 116, 200), (240, 244, 255)), .45, 1.05, True),
}


OUT = "assets/tiles/thunvald/props/"
#: each king's own chair: name -> (the picture it's made from, ramp, how much of its own color it keeps, gain)
THRONES = {
    "et_throne_marble": ("dm_throne", MARBLE, .20, 1.04), "et_throne_harbor": ("vz_coral_throne", SEA, .45, .98), "et_throne_rain": ("uc_throne", ((10, 28, 32), (50, 116, 120), (200, 238, 230)), .25, 1.02),
    "et_throne_mire": ("fr_root_throne", MOSS, .35, .98), "et_throne_harvest": ("ae_golden_throne", STRAW, .35, 1.0), "et_throne_wood": ("fr_root_throne", LEAF, .30, 1.06), "et_throne_storm": ("rf_obsidian_throne", STORM, .18, 1.10),
    "et_throne_winter": ("uf_thane_throne", SNOW, .15, 1.12), "et_throne_forge": ("rf_obsidian_throne", EMBER, .60, 1.04), "et_throne_lamps": ("kw_candle_throne", ((80, 30, 10), (236, 150, 60), (255, 246, 206)), .55, 1.06),
    "et_throne_stars": ("vz_queens_throne", STAR, .30, .92),
}


def _pasted(size, *rows):
    im = Image.new("RGBA", size)
    for pic, x, foot, high in rows:
        t = pic.crop(pic.getbbox())
        t = t.resize((max(1, round(t.width * high / t.height)), high), Image.LANCZOS)
        im.alpha_composite(t, (max(0, x - t.width // 2), max(0, foot - t.height)))
    return im.crop(im.getbbox())


def things():
    _fit(_prop("th_stone_hand", IRON, .10, .8)).save(A + "et_chain_hand.png")
    _glow(_fit(_prop("th_chain_link", EMBER, .25, 1.1), 220), (255, 120, 40), 10, 110).save(A + "et_new_link.png")
    _fit(_prop("uc_sluice_gate", SEA, .60, 1.05)).save(A + "et_sluice.png")
    _fit(_prop("th_stone_hand", MOSS, .15, .82)).save(A + "et_marsh_hands.png")
    _fit(_prop("ash_bramble_thicket", LEAF, .45, 1.05)).save(A + "et_thicket.png")
    _fit(_prop("ashx_frost_sarcophagus", SNOW, .30, 1.15)).save(A + "et_ice.png")
    _glow(_fit(_prop("ps_elven_lamp_post"), 230), (255, 220, 140), 14, 120).save(A + "et_lamp.png")
    _fit(_prop("cs_wheat_stook", STRAW, .60, 1.08)).save(A + "et_sheaf.png")


def landmarks():
    for out, (src, ramp, keep, gain) in THRONES.items():
        im = _prop(src, ramp, keep, gain)
        im.crop(im.getbbox()).save(OUT + out + ".png")
    # Haldan's got no time to sit: there's an anvil in front of the chair, and it's in use
    f = Image.open(OUT + "et_throne_forge.png").convert("RGBA")
    _pasted((900, 760), (f, 450, 640, 620), (_prop("uf_ilvane_anvil", EMBER, .40, 1.05), 180, 750, 330), (_prop("uf_ilvane_anvil", EMBER, .40, 1.05), 720, 750, 330)).save(OUT + "et_throne_forge.png")
    # and Vardulf's is the thing that the chain's fastened to
    _pasted((980, 760), (_prop("md_chain_anchor", IRON, .25, .86), 300, 700, 620), (_prop("uf_chain_anchor", IRON, .35, .95), 680, 740, 560)).save(OUT + "et_throne_chain.png")
    # the last of them's got nothing on the end of it: it's the broken edge of the crown, with eighteen chairs turned to the wall
    t = _prop("cv_court_throne", GOLD, .35, .98)
    small = [(t, 90 + i * 100, 300 - abs(i - 4) * 14, 220) for i in range(9)]
    big = [(t, 60 + i * 113, 470 - abs(i - 4) * 18, 270) for i in range(9)]
    _pasted((1000, 500), *small, *big).save(OUT + "et_eighteen_chairs.png")
    b = _prop("cs_banner_pole", NAVY, .55, 1.0)
    b.crop(b.getbbox()).save(OUT + "et_banner.png")
    k = _prop("ab_knight_statue", MARBLE, .10, 1.02)
    k.crop(k.getbbox()).save(OUT + "et_statue.png")
    p = _prop("pt_statue", MARBLE, .05, 1.05)
    p.crop(p.getbbox()).save(OUT + "et_statue_lady.png")
    c = _prop("cv_court_table", STRAW, .45, 1.05)
    c.crop(c.getbbox()).save(OUT + "et_long_table.png")


def coats():
    """Four of the eighteen, on their hooks. It's the empty coat out of Kyle's picture of Nobody's King, let out and dyed."""
    from tools.haugland_art import turn
    from PIL import ImageDraw
    src = Image.open(A + "th_boss_king_nobody.png").convert("RGBA")
    w, h = src.size
    coat = src.crop((int(w * .20), int(h * .14), int(w * .84), int(h * .99)))
    d = ImageDraw.Draw(coat)
    cw, ch = coat.size
    d.rectangle((0, int(ch * .22), int(cw * .10), int(ch * .62)), fill=(0, 0, 0, 0))
    d.rectangle((int(cw * .90), int(ch * .22), cw, int(ch * .62)), fill=(0, 0, 0, 0))
    for k, ramp in enumerate((((52, 14, 18), (166, 54, 48), (250, 206, 150)), SEA, ((40, 46, 18), (128, 136, 62), (240, 236, 180)), ((40, 34, 40), (134, 126, 134), (244, 240, 240)))):
        im = turn(coat, ramp, .14, 1.04)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        out = Image.new("RGBA", (im.width + 20, im.height + 46))
        q = ImageDraw.Draw(out)
        cx = out.width // 2
        q.rounded_rectangle((cx - 60, 4, cx + 60, 22), 7, fill=(196, 142, 60, 255), outline=(62, 36, 12, 255), width=4)
        q.line((cx, 20, cx, 60), fill=(62, 36, 12, 255), width=12)
        q.line((cx, 20, cx, 60), fill=(230, 184, 90, 255), width=6)
        out.alpha_composite(im, (10, 40))
        out.crop(out.getbbox()).save(OUT + f"et_coat_{k + 1}.png")


def door():
    """The kings' doors, with a keyhole for each of them, and there's a light in every one now."""
    from tools.haugland_art import turn
    im = turn(Image.open("assets/tiles/cave_entrances/ent_th_north_door.png").convert("RGBA"), GOLD, .45, 1.06)
    im = im if isinstance(im, Image.Image) else Image.fromarray(im)
    im = _fit(im.crop(im.getbbox()), 560, 560, 540)
    im = im.crop(im.getbbox())
    w, h = im.size
    lit = Image.new("RGBA", im.size)
    from PIL import ImageDraw, ImageFilter
    d = ImageDraw.Draw(lit)
    import math
    dots = []
    for i in range(18):
        a = math.pi * (1 + i / 17)
        dots.append((w / 2 + math.cos(a) * w * .27, h * .50 + math.sin(a) * h * .34))
    for x, y in dots:
        d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(255, 200, 90, 200))
    im.alpha_composite(lit.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(im)
    for x, y in dots:
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 238, 176, 255), outline=(92, 56, 14, 255), width=2)
    im.save("assets/tiles/cave_entrances/ent_et_kings_doors.png")


def icons():
    from tools.haugland_art import turn
    # the whole of the promise, written up fair by Basil
    im = Image.new("RGBA", (260, 260))
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    dark, paper = (62, 36, 14, 255), (244, 226, 180, 255)
    d.polygon(((58, 40), (206, 30), (214, 214), (66, 224)), fill=paper, outline=dark, width=6)
    for y0 in (26, 206):
        d.rounded_rectangle((44, y0, 224, y0 + 26), 13, fill=(222, 178, 92, 255), outline=dark, width=6)
    for k in range(9):
        d.line((80, 70 + k * 15, 192 - (k * 37) % 46, 69 + k * 15), fill=(110, 74, 40, 255), width=5)
    d.ellipse((150, 170, 200, 220), fill=(206, 60, 44, 255), outline=(92, 20, 16, 255), width=5)
    im = _glow(im, (255, 220, 130), 10, 90)
    im.crop(im.getbbox()).resize((96, 96), Image.LANCZOS).save("assets/icons/quest_items/raid_key_eighteen_thrones.png")
    g = Image.open(A + "et_splinter.png").convert("RGBA")
    g = _fit(g.crop(g.getbbox()), 96, 96, 92)
    for out in ("assets/icons/materials/", "assets/gathering_nodes/mob_reagents/"):
        g.save(out + "crown_gold.png")
    for d in ("up", "down", "left", "right"):
        im = turn(Image.open(f"assets/mounts/red_glass_destrier_{d}.png").convert("RGBA"), ((58, 54, 62), (178, 172, 172), (255, 252, 244)), .02, 1.04)
        im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        im.save(f"assets/mounts/marble_destrier_{d}.png")
        if d == "left":
            _fit(im.crop(im.getbbox()), 90, 96, 93).save("assets/icons/collection/col_reins_marble_destrier.png")


def main():
    for name, (src, ramp, keep, gain, flip) in MADE.items():
        made(src, ramp, keep, gain, flip).save(A + name + ".png")
    for f in (things, landmarks, coats, door, icons):
        f()


if __name__ == "__main__":
    main()
