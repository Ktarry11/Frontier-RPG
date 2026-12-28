"""
Hand-built: Tordenvik (276x256), level 60 (docs/tordenvik_brief.md, 27 Dec 2026). The fourth of the five countries behind Stenhald's North Door.

THE PLACE. It's the end of the land, and it's all black rock, and what's out there isn't sea. It's cloud, and it's got the light on inside it. They farm lightning here. There are fields of it. You put up the rods in rows, and you get in under something, and you wait.

    The Down .......... in from Holmgang, and it's all rams (240,150)        Gnistby ........... the town, and every roof's got a spike on it (160,190)
    The Long Rods ..... forty rows of them (196,96)       The Struck Field .. it got hit once, by the biggest one there's ever been, and you can see where it went (128,122)
    The Jar House ..... where they keep it (226,46)       The Bell Cape ..... somebody's always listening (128,40)
    The Cloud Stairs .. black steps, all six-sided, going down into it (62,150)       The Kettle Stacks . (70,64)
    The Glass Wood .... it was a wood (232,214)           The Earthing House  you go in and put your feet in the water (112,206)

HARD CONTRACTS (world/homebrew_zones.py)
  (266, 150) <-> Holmgang   (226, 32) <-> the Jar House   (236, 196) <-> Where It Went In   (48, 176) <-> Where the Thunder Goes
"""
import math

from tools import thunvald_kit as D
from tools.thunvald_kit import K, g
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/thunvald/baked_tordenvik"
NAME, REGION = "Tordenvik", "Thunvald"
W, H = 276, 256
JARS, WENTIN, THUNDER = "The Jar House", "Where It Went In", "Where the Thunder Goes"
DOORS = {(266, 150): ("Holmgang", (258, 150)), (226, 32): (JARS, (226, 40)), (236, 196): (WENTIN, (236, 204)), (48, 176): (THUNDER, (48, 184))}
CAVES = {(266, 150): ("ent_gate_standing_stones", 9, 8), (226, 32): ("ent_th_jar_house", 13, 11), (236, 196): ("ent_exit_root_hollow", 9, 8), (48, 176): ("ent_exit_mine_adit", 9, 8)}
START = (254, 150)
SHEET = D.storm()
S = Shapes(W, H, 12101)
# ---- the edge of the land. Everything north and west of it's cloud
LAND = S.poly([(300, 12), (262, 16), (240, 20), (214, 22), (204, 34), (190, 42), (172, 38), (150, 30), (134, 22), (120, 24), (112, 38), (114, 54), (104, 70), (92, 84), (88, 104), (80, 122), (62, 128), (48, 134), (38, 146), (30, 164), (34, 184), (26, 206), (30, 226), (20, 270), (300, 270)], 3.4, 4, seed=1)
_STACKS = [(70, 62, 11, 8), (46, 84, 8, 6), (88, 40, 8, 6), (52, 42, 7, 5.4), (28, 62, 7, 5), (24, 106, 8, 6), (156, 12, 8, 5), (182, 16, 6, 4.6)]
STACKS = S.many([S.ell(x, y, a, b, 0, 1.0, 10 + i) for i, (x, y, a, b) in enumerate(_STACKS)])
_WAYS = [[(96, 82), (82, 70), (70, 62)], [(70, 62), (58, 74), (46, 84)], [(70, 62), (80, 50), (88, 40)], [(70, 62), (60, 52), (52, 42)], [(52, 42), (40, 52), (28, 62)], [(46, 84), (34, 96), (24, 106)], [(24, 106), (32, 124), (42, 142)], [(88, 40), (102, 40), (116, 42)], [(152, 32), (156, 12)], [(156, 12), (170, 15), (182, 16)]]
WAYS = S.many([S.stroke(p, 1.7, .2, seed=30 + i) for i, p in enumerate(_WAYS)])
PLANKS = WAYS - S.many([LAND, STACKS]).grow(-1.0)
VOID = ((S.rect(-10, -10, W + 10, H + 10, 0, 50) - LAND) - STACKS) - PLANKS.grow(.3)
FLASH = S.many([S.ell(x, y, a, b, 0, 3, 52 + i) for i, (x, y, a, b) in enumerate(((20, 24, 16, 9), (110, 66, 5, 8), (10, 140, 8, 14), (104, 10, 14, 6), (200, 10, 12, 5), (60, 104, 12, 8), (8, 84, 8, 8)))])
# ---- the Cloud Stairs: it's what the rock does by itself, when it cools slowly. Every one's got six sides
_hex = lambda x, y, r, s: S.poly([(x + r * math.cos(a), y + r * .82 * math.sin(a)) for a in [math.pi / 6 + k * math.pi / 3 for k in range(6)]], .05, 9, seed=s)      # noqa: E731
_HX = [(40 + c * 5.6 + (r % 2) * 2.8, 136 + r * 4.0) for r in range(9) for c in range(8) if 36 < 40 + c * 5.6 + (r % 2) * 2.8 < 84 - abs(r - 4) * 2]
HEXES = S.many([_hex(x, y, 2.75, 60 + i % 30) for i, (x, y) in enumerate(_HX)])
STAIRS = S.poly([(38, 134), (80, 130), (88, 150), (82, 170), (46, 172), (36, 156)], 1.2, 5, seed=95)
HIGHHEX = S.many([_hex(x, y, 2.6, 96 + i) for i, (x, y) in enumerate(_HX) if (i * 7) % 5 == 0])
# ---- the Struck Field. It came down in the middle, and it went looking for the way out
def _bolt(x, y, a, n, w, depth, seed):
    """One branch of it, and what comes off that."""
    out, pts = [], [(x, y)]
    for k in range(4):
        a2 = a + math.sin(seed * 12.9 + k * 7.3) * .42
        x, y = x + math.cos(a2) * n / 4, y + math.sin(a2) * n / 4 * .80
        pts.append((x, y))
        if depth and k in (1, 2, 3):
            for s in (-1, 1):
                if (seed + k + s) % 3:
                    out += _bolt(x, y, a + s * (.55 + .12 * ((seed + k) % 3)), n * .52, w * .52, depth - 1, seed * 3 + k + s + 2)
    return [(pts, w)] + out


_BR = [b for i in range(7) for b in _bolt(128, 122, i * 2 * math.pi / 7 + .3, 31, 1.5, 2, i + 3)]
SCAR = S.many([S.stroke(p, [w, w * .8, w * .6, w * .45, w * .25], .08, seed=200 + i % 60) for i, (p, w) in enumerate(_BR)])
STRUCK = S.ell(128, 122, 34, 26, 0, 2.6, 270)
HIT = S.ell(128, 122, 4.4, 3.4, 0, .6, 271)
# ---- the Long Rods: plowed, so that it knows where to go
ROWS = S.many([S.stroke([(166, y), (196, y + 1.6), (226, y)], 1.0, .2, seed=280 + i) for i, y in enumerate(range(74, 122, 6))])
FIELD = S.poly([(162, 70), (230, 68), (234, 122), (164, 124)], 1.6, 6, seed=290)
# ---- the town
TOWN = S.poly([(130, 178), (150, 170), (180, 172), (194, 186), (188, 206), (164, 214), (138, 210), (126, 196)], 1.8, 5, seed=291)
SQUARE = S.ell(160, 192, 11, 7.4, 0, .4, 292)
COPPER = S.many([S.ell(160, 192, 9.4, 6.3, 0, .1, 293) - S.ell(160, 192, 8.8, 5.8, 0, .1, 293)] + [S.stroke([(160 + 3 * math.cos(a), 192 + 2 * math.sin(a)), (160 + 24 * math.cos(a), 192 + 15 * math.sin(a))], .36, .05, seed=294) for a in [k * math.pi / 4 + .39 for k in range(8)]])
BATH = S.ell(112, 208, 9, 6, 0, .5, 300)
CAPE = S.ell(130, 42, 13, 12, 0, 1.2, 301)
APRON = S.poly([(206, 36), (246, 36), (248, 60), (208, 62)], 1.2, 6, seed=302)
GLASSWOOD = S.poly([(206, 192), (238, 182), (266, 196), (266, 238), (230, 244), (204, 226)], 2.6, 5, seed=303)
GLASS = S.many([S.ell(x, y, a, b, r, 1.6, 304 + i) for i, (x, y, a, b, r) in enumerate(((218, 204, 7, 4, 20), (246, 222, 9, 5, -10), (224, 230, 7, 4, 0), (256, 202, 5, 5, 0), (236, 212, 6, 3.4, 0)))])
KNOBS = S.many([S.ell(x, y, a, b, r, 1.8, 320 + i) for i, (x, y, a, b, r) in enumerate(((206, 26, 8, 5, 0), (250, 28, 8, 5, 0), (98, 160, 8, 5, 0), (92, 190, 7, 5, 0), (34, 188, 6, 5, 0), (62, 186, 7, 5, 0), (226, 188, 6, 4, 0), (250, 192, 7, 4, 0), (152, 142, 7, 4, 0), (106, 88, 6, 5, 0), (244, 120, 7, 4, 0), (64, 232, 10, 5, 0), (112, 240, 9, 4, 0), (190, 236, 8, 4, 0)))])
RIM = S.many([S.stroke([(275, -10), (272, 80), (274, 140)], 4.6, 1.8, seed=340), S.stroke([(274, 160), (272, 220), (275, 266)], 4.6, 1.8, seed=341), S.stroke([(20, 254), (110, 251), (200, 254), (286, 251)], 5.0, 2.0, seed=342)])
MEADS = S.many([S.ell(x, y, a, b, r, 2.6, 350 + i) for i, (x, y, a, b, r) in enumerate(((242, 150, 18, 13, 0), (204, 150, 13, 7, 0), (90, 224, 20, 9, 0), (158, 234, 18, 6, 0), (152, 66, 12, 9, 0), (180, 56, 10, 6, 0), (48, 210, 12, 9, 0), (252, 92, 12, 12, 0)))])
WOOD = S.many([S.ell(x, y, a, b, 0, 2.0, 370 + i) for i, (x, y, a, b) in enumerate(((214, 214, 6, 6), (230, 222, 6, 5), (248, 210, 6, 5), (258, 226, 6, 7), (240, 236, 9, 4), (212, 236, 5, 4)))])
ROADS = {"in": ([(266, 150), (252, 150), (228, 154), (204, 162), (186, 178), (170, 188)], 2.4), "town": ([(170, 188), (150, 192), (134, 196)], 2.4), "rods": ([(204, 162), (204, 140), (200, 124), (198, 96), (198, 72)], 2.2), "jar": ([(198, 72), (212, 62), (226, 54), (226, 40)], 2.2), "field": ([(150, 184), (146, 164), (138, 148), (130, 134)], 2.1), "cape": ([(128, 108), (126, 88), (124, 70), (128, 54)], 2.0), "cape2": ([(198, 72), (176, 62), (152, 56), (140, 48)], 1.9), "stack": ([(126, 88), (110, 82), (98, 82)], 1.8), "bath": ([(134, 196), (122, 202), (112, 212)], 2.0),
         "stairs": ([(112, 212), (96, 206), (84, 198), (78, 180), (70, 166)], 2.0), "thun": ([(70, 170), (60, 178), (50, 184)], 1.8), "glass": ([(186, 196), (204, 206), (222, 212), (236, 206)], 2.1), "down": ([(252, 150), (254, 172), (250, 184)], 1.8), "low": ([(84, 198), (74, 218), (92, 232), (130, 234), (160, 226), (164, 210)], 1.8), "west": ([(74, 218), (50, 216), (40, 202)], 1.7), "east": ([(228, 154), (246, 132), (254, 104), (250, 76), (240, 56)], 1.8)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[], fords=[], thicket=None, chasm=VOID, water=BATH.grow(-1.4), water_deep=2.0, wood=WOOD, clear=S.many([TOWN, FIELD, STAIRS, STACKS, CAPE, APRON, BATH.grow(2), PLANKS.grow(1), STRUCK]), rock=S.many([RIM, KNOBS]) - PLANKS.grow(1))
CLEARINGS = [(254, 150, 10, 7), (226, 41, 12, 5), (236, 205, 9, 5), (48, 185, 8, 5), (160, 192, 24, 14), (128, 122, 10, 8)]
BLUEBELL_PATCHES = [(242, 150, 20, 14)]
TRODDEN = [(160, 192, 24, 14), (130, 44, 10, 9)]
LIFT, TINT = (1.24, 1.06), (.96, 1.0, 1.05)
NPC_POSITIONS = {"trd_innkeeper": (150, 187), "trd_shop": (172, 187), "trd_smith": (178, 198), "trd_reaper": (160, 196), "trd_never": (146, 198), "trd_goblin": (168, 202), "trd_tauren": (138, 194)}
SUBZONES = [("The Down", 220, 128, 50, 58, None), ("Gnistby", 122, 168, 74, 48, None), ("The Long Rods", 160, 66, 74, 60, None), ("The Struck Field", 94, 94, 66, 54, None), ("The Jar House", 200, 22, 52, 42, None), ("The Bell Cape", 112, 22, 46, 46, None), ("The Kettle Stacks", 14, 30, 88, 84, None), ("The Cloud Stairs", 30, 124, 62, 66, None), ("The Glass Wood", 202, 184, 66, 62, None), ("The Earthing House", 96, 196, 28, 26, None)]
NO_TREES = [(160, 192, 38, 26), (196, 96, 38, 30), (128, 122, 38, 30), (226, 46, 26, 22), (130, 42, 18, 16), (62, 150, 32, 28), (112, 208, 16, 14), (242, 150, 26, 18), (60, 66, 50, 44), (168, 14, 24, 10)]
CHEST_SPOTS = [(182, 17), (28, 62), (40, 230), (264, 112), (120, 226), (262, 240), (152, 70), (24, 107)]
NPCS = {"rods": (190, 126), "bell": (134, 46), "glass": (212, 208), "stairs": (76, 160), "stacks": (72, 64), "ram": (238, 156), "bath": (116, 214)}
SPOTS = {"rod_a": [180, 98], "rod_b": [214, 110], "struck": [128, 124], "bell": [128, 44], "jar": [226, 48], "stairs": [62, 152], "stairs_b": [52, 160], "glass": [230, 212], "glass_b": [248, 226], "stack": [68, 60], "stack_b": [30, 62], "ram": [246, 146], "bath": [108, 213], "town": [160, 194], "edge": [94, 90], "north": [150, 58], "south": [90, 230]}


def dress(L):
    # ---- the rods, in their rows, and there's somebody's hat on one of them
    for r, y in enumerate(range(78, 124, 12)):
        K.put(L, [(("uf_lightning_rod", "vy_lightning_spire")[(r + c) % 2], 170 + c * 10 + (r % 2) * 5, y, 12) for c in range(6)], nudge=1, road_ok=False)
    # ---- Gnistby: a rod to every roof, and a wire off every rod
    K.put(L, [("sc_mead_hall", 160, 183, 14), ("sc_small_houses", 142, 188, 12), ("sc_box_houses", 176, 184, 7), ("th_smithy", 186, 200, 10), ("sc_townhouse", 150, 208, 11), ("sc_box_houses", 172, 211, 7), ("sc_bakery", 134, 204, 10), ("uf_lightning_rod", 152, 180, 11), ("uf_lightning_rod", 182, 190, 11), ("uf_lightning_rod", 138, 182, 11), ("uf_lightning_rod", 164, 210, 10), ("cs_storm_rod", 160, 190, 8), ("sc_street_lamp", 148, 194, 6), ("sc_street_lamp", 172, 194, 6), ("sc_barrel_rack", 154, 200, 5), ("sc_crates_small", 180, 206, 4), ("sc_soup_cauldron", 142, 200, 4)], road_ok=True, nudge=5)
    # ---- outside the Jar House
    K.put(L, [("vy_lightning_spire", 212, 44, 12), ("vy_lightning_spire", 240, 44, 12), ("sc_barrel_rack", 216, 54, 5), ("sc_barrel_rack", 236, 54, 5), ("sc_freight_sledge", 244, 58, 7), ("th_crystal_torch", 220, 46, 7), ("th_crystal_torch", 232, 46, 7), ("sc_crates_small", 210, 56, 4)], nudge=5)
    # ---- the Bell Cape
    K.put(L, [("sc_bell_tower", 128, 40, 18), ("th_gong", 138, 44, 7), ("sc_shield_bench", 122, 48, 4), ("sc_street_lamp", 138, 54, 6), ("cs_storm_rod", 118, 40, 9)], nudge=4)
    # ---- the Struck Field: nobody's plowed it since, and somebody's put a rail round the place
    K.put(L, [("th_runestone", 128, 118, 7), ("asp_snag_charred", 108, 112, 9), ("asp_snag_charred", 150, 116, 9), ("asp_snag_charred", 120, 142, 8), ("asp_snag_charred", 142, 138, 7), ("asp_snag_charred", 112, 134, 8)], nudge=5)
    # ---- the Earthing House: it's only a roof, and a tub
    K.put(L, [("th_stilt_house", 102, 204, 11), ("sc_shield_bench", 106, 217, 4), ("sc_shield_bench", 118, 206, 4), ("sc_street_lamp", 124, 212, 6), ("cs_washing_line", 98, 214, 5)], shore_ok=True, nudge=4)
    # ---- the Stairs and the Stacks
    K.put(L, [("fe_sea_stack", 40, 150, 9), ("fe_sea_stack", 84, 138, 8), ("th_great_anchor", 78, 156, 6), ("sc_carved_post", 56, 140, 6), ("sc_carved_post", 68, 138, 6), ("cs_storm_rod", 46, 164, 9)], nudge=4)
    K.put(L, [("cs_storm_rod", 66, 58, 9), ("th_stilt_house", 76, 60, 9), ("fe_sea_stack", 44, 82, 7), ("cs_storm_rod", 90, 38, 9), ("cs_storm_rod", 52, 40, 8), ("sc_barrel_rack", 78, 66, 4), ("cs_storm_rod", 26, 104, 9), ("cs_storm_rod", 158, 11, 8)], nudge=2)
    # ---- the Glass Wood
    K.put(L, [("cs_crystal_tree_blue", x, y, h) for x, y, h in ((212, 200, 12), (226, 208, 11), (244, 214, 12), (260, 214, 12), (222, 224, 11), (236, 228, 12), (254, 236, 12), (208, 218, 11))] + [("asp_snag_charred", 218, 238, 10), ("asp_snag_charred", 262, 200, 10), ("pt_glass_blue", 240, 222, 5), ("pt_glass_blue", 216, 212, 5), ("pt_glass_blue", 254, 226, 5)], nudge=5)
    # ---- the Down
    K.put(L, [("th_stable", 232, 142, 11), ("sc_carved_post", 258, 143, 7), ("sc_carved_post", 258, 157, 7), ("cs_haystack", 226, 150, 6), ("cs_storm_rod", 248, 138, 9), ("cs_storm_rod", 236, 168, 9)], nudge=5)


_BL = (.94, 1.0, 1.12)
dress_module(globals(), SPEC, rock_h=4.4, chasm_d=12.0, dark=.10, deep_col=(70, 84, 130), sunk=[(HIGHHEX, -1.6), (HEXES, -.5), (SCAR, .7), (ROWS, .5), (PLANKS, -.8)],
             ground=[("mead", g("silver_grass", 1.08, .9, (.94, 1.04, .92)), MEADS, 4.0, 3.2, False), ("stackt", g("basalt", 1.40, .8), STACKS, 4.2, 1.0, False), ("struck", g("basalt", 1.10, .7), STRUCK, 4.4, 4.0, False), ("scorch", g("ember_ash", .82, .5), HIT.grow(5), 4.4, 3.0, False), ("scar", ("sky/ground/vy_lightning_glass_clean.png", 1.30), SCAR, 8.0, .3, True), ("hit", ("sky/ground/vy_lightning_glass_clean.png", 1.6), HIT, 8.0, .4, True),
                     ("field", g("plowed", .92, .75, _BL), FIELD, 4.4, 2.0, False), ("rows", g("basalt", 1.5, .7), ROWS, 4.8, .4, False), ("town", g("river_stones", 1.02, .7), TOWN, 4.0, 2.4, False), ("square", g("studded_slabs", 1.10), SQUARE, 5.4, .5, True), ("copper", ("caelora/ground/cs_storm_grass.png", 1.30, .9, (1.2, .80, .52)), COPPER, 7.0, .2, True), ("stairs", g("basalt", .92, .8), STAIRS, 4.4, 1.0, False), ("hex", g("basalt", 1.60, .7, _BL), HEXES, 6.4, .16, False), ("hexh", g("basalt", 2.0, .6, _BL), HIGHHEX, 7.0, .14, False),
                     ("cape", g("river_stones", 1.0, .7), CAPE, 4.0, 2.0, False), ("apron", g("block_wall", 1.0, .7, _BL), APRON, 4.6, 1.0, False), ("wood", g("ember_ash", .92, .5), GLASSWOOD, 4.2, 3.4, False), ("glass", ("sky/ground/vy_lightning_glass_clean.png", 1.14, .8), GLASS, 5.0, 1.4, False), ("bath", g("block_wall", 1.10, .7), BATH.grow(1.6) - BATH.grow(-1.2), 5.4, .4, False), ("plank", g("tarred_planks", 1.8, .8), PLANKS, 9.0, .3, True)],
             floor=[("rock", g("basalt", 1.10, .85, _BL), S.many([RIM, KNOBS])), ("cloud", ("sky/ground/sk_cloud_storm.png", 1.10, .95, (.92, 1.0, 1.10)), VOID), ("flash", ("underforge/ground/uf_storm_void.png", 1.30, .85, (.86, 1.0, 1.10)), FLASH)],
             shades=[], glows=[(SCAR, (130, 190, 255), 2.6, .40), (HIT, (190, 226, 255), 7.0, .55), (FLASH, (150, 190, 255), 9.0, .40), (COPPER, (255, 200, 120), 1.6, .20), (GLASS, (150, 210, 255), 3.0, .22), (S.many([S.ell(x, y, 2, 1.6) for x, y in ((160, 187), (142, 191), (176, 186), (186, 202), (150, 210), (134, 206))]), (255, 190, 100), 5.0, .34)])
D.K.install(globals(), SPEC, "All of the hair on your arms stands up. You come out onto a green hill, and there's a line where it stops, and after that it's cloud, black and purple, all the way out. It's lit up from the inside. There's a flash, and you count. You've got as far as four when you notice that it went the wrong way. There's a man in a field with a rake, and he's wearing a hat with a spike on it. He waves you down. No, he means it. He means *lie* down.", 121011, D.STORM_TREES, D.STORM_CLUTTER, spacing=18, grove_keep=.35)
