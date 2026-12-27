"""
Hand-built: the Drowned Cathedral (236x220), level 56-59, prestige 5 (docs/drowned_cathedral_brief.md, 26 Dec 2026).

THE PLACE. A city with the water up to its eaves. You walk about on the roofs, and there are planks from one to the next, and underneath the water every window's still lit.

    Eaves .............. the town, five big roofs in the south (116,178)      The Long Nave ...... the cathedral's roof, shaped like a cross, in the middle (118,104)
    The Chimneys ....... east, clay tiles, and there's smoke (198,120)        The Copper Quarter .. north-east, green domes (190,44)
    The Bishop's Leads . north, flat lead (112,28)                            The Monasteries .... west, three roofs with gardens (34,112)
    The Gutters ........ south-east, narrow (194,184)                         The Steeples ....... north-west, only the tips (40,40)

HARD CONTRACTS (world/homebrew_zones.py)
  (116, 213) <-> Eastern Plaguelands East   (118, 72) <-> Evensong   (213, 101) <-> the Attic   (18, 134) <-> the Font
"""
from tools import drowned_kit as D
from tools.drowned_kit import K
from tools.zone_shapes import Shapes, ZoneSpec, dress_module

BAKED_DIR = "assets/tiles/drowned/baked"
NAME, REGION = "The Drowned Cathedral", D.REGION
W, H = 236, 220
SONG, ATTIC, FONT = "Evensong", "The Attic", "The Font"
HOST = ("Eastern Plaguelands East", (0, 0))
DOORS = {(116, 213): ("Eastern Plaguelands East", (116, 205)), (118, 72): (SONG, (118, 80)), (213, 101): (ATTIC, (207, 105)), (18, 134): (FONT, (25, 132))}
CAVES = {(116, 213): ("ent_dn_boat", 8, 7), (118, 72): ("ent_dn_tower", 10, 13), (213, 101): ("ent_dn_attic", 6, 6), (18, 134): ("ent_dn_font", 6, 6)}
START = (116, 205)
SHEET = D.city()
S = Shapes(W, H, 1901)


def _roof(cx, cy, w, h, turn=0.0, seed=1):
    """A roof: a rectangle, with its corners as square as they were built."""
    import math
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return S.poly([(cx + u * w / 2 * c - v * h / 2 * s, cy + u * w / 2 * s + v * h / 2 * c) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 0.25, seed=seed)


def _many(rows, seed):
    return S.many([_roof(*r, seed=seed + i) for i, r in enumerate(rows)])


#: the town: five of them, close enough to step across
_EAVES = [(100, 172, 34, 22, 0), (136, 170, 30, 20, 0), (92, 192, 22, 14, 4), (118, 192, 24, 16, 0), (144, 190, 22, 14, -4)]
EAVES = _many(_EAVES, 2)
#: the nave, the arms of the cross, and the round end
NAVE = _roof(118, 108, 26, 74, 0, 10) + _roof(118, 98, 74, 24, 0, 11) + S.ell(118, 72, 17, 13, 0, 0.3, 12)
_CHIMNEYS = [(182, 96, 20, 16, 6), (206, 104, 24, 18, -4), (180, 118, 22, 18, 0), (206, 126, 22, 16, 5), (186, 140, 24, 16, -5), (212, 146, 16, 14, 0)]
CHIMNEYS = _many(_CHIMNEYS, 20)
COPPER = S.many([S.ell(176, 42, 14, 12, 0, 0.3, 30), S.ell(204, 34, 13, 11, 0, 0.3, 31), S.ell(198, 60, 13, 11, 0, 0.3, 32), S.ell(172, 68, 9, 8, 0, 0.3, 33)])
LEADS = _roof(112, 28, 62, 26, 0, 40) + _roof(88, 48, 18, 16, 0, 41) + _roof(140, 46, 18, 14, 0, 42)
MONKS = _roof(34, 92, 28, 20, 4, 50) + _roof(26, 126, 26, 20, -4, 51) + _roof(56, 116, 22, 18, 0, 52)
GARDENS = _roof(34, 92, 18, 11, 4, 53) + _roof(28, 125, 15, 10, -4, 54) + _roof(56, 116, 13, 9, 0, 55)
_GUTTERS = [(178, 168, 30, 8, 0), (204, 174, 10, 26, 0), (186, 188, 34, 8, 0), (174, 178, 8, 24, 0), (212, 196, 18, 12, 0)]
GUTTERS = _many(_GUTTERS, 60)
_STEEPLES = [(22, 28, 16, 12, 8), (48, 34, 14, 12, -6), (28, 54, 16, 12, -8), (58, 58, 14, 12, 5)]
STEEPLES = _many(_STEEPLES, 70)
ODD = _many([(74, 74, 16, 14, 12), (72, 140, 18, 14, -8), (60, 172, 18, 14, 6), (32, 180, 22, 16, -5), (50, 200, 18, 10, 0), (158, 150, 14, 12, 10), (150, 84, 12, 10, 0), (152, 18, 14, 12, 0), (76, 26, 8, 10, 0), (158, 208, 16, 10, 0)], 80)
QUAY = _roof(116, 208, 14, 14, 0, 100)
ROOFS = EAVES + NAVE + CHIMNEYS + COPPER + LEADS + MONKS + GUTTERS + STEEPLES + ODD + QUAY
#: planks, ropes, a ladder laid flat, a door laid flat
_PLANKS = [[(116, 196), (116, 206)], [(112, 172), (126, 171)], [(96, 180), (94, 190)], [(104, 194), (110, 193)], [(128, 194), (136, 192)], [(138, 178), (142, 186)], [(116, 164), (117, 142)], [(152, 172), (166, 169)], [(154, 98), (174, 97)], [(190, 100), (196, 102)], [(184, 110), (182, 104)], [(190, 120), (198, 123)], [(208, 112), (207, 120)], [(182, 126), (184, 134)],
           [(196, 142), (206, 145)], [(188, 146), (182, 166)], [(112, 62), (112, 40)], [(140, 34), (152, 26), (164, 38)], [(158, 18), (146, 22)], [(188, 40), (194, 37)], [(204, 44), (201, 50)], [(186, 60), (180, 66)], [(172, 60), (174, 52)], [(180, 74), (182, 90)], [(80, 98), (60, 96), (46, 93)], [(32, 102), (28, 118)], [(38, 122), (46, 118)], [(58, 108), (74, 100), (82, 100)], [(64, 124), (72, 136)], [(78, 144), (96, 150), (98, 164)],
           [(68, 146), (62, 166)], [(52, 174), (42, 178)], [(36, 186), (48, 198)], [(68, 174), (84, 176)], [(82, 78), (92, 90)], [(70, 70), (62, 62)], [(52, 58), (36, 55)], [(28, 48), (24, 34)], [(30, 30), (42, 33)], [(54, 34), (74, 28)], [(78, 26), (86, 26)], [(88, 40), (86, 46)], [(82, 52), (76, 68)], [(140, 38), (140, 44)], [(148, 50), (164, 44)], [(148, 90), (150, 82), (152, 56), (146, 50)], [(164, 150), (178, 144)], [(156, 156), (152, 164)],
           [(204, 186), (202, 188)], [(150, 196), (156, 206)], [(202, 190), (208, 194)], [(210, 152), (206, 164)], [(134, 104), (150, 90)]]
PLANKS = S.many([S.stroke(p, 1.9, 0.15, smooth=False, seed=120 + i) for i, p in enumerate(_PLANKS)])
LAND = ROOFS + PLANKS
SEA = S.outside(LAND)
#: what's down there: streets, and everybody's windows
STREETS = S.many([S.stroke(p, w, 0.3, smooth=False, seed=200 + i) for i, (p, w) in enumerate((
    ([(4, 78), (232, 84)], 3.0), ([(6, 154), (230, 156)], 3.0), ([(72, 4), (66, 216)], 2.6), ([(164, 4), (164, 216)], 2.6), ([(4, 110), (92, 122)], 2.0), ([(146, 118), (232, 114)], 2.0), ([(14, 206), (90, 210)], 2.0), ([(130, 210), (232, 206)], 2.0), ([(98, 50), (134, 52)], 2.4), ([(8, 68), (100, 60)], 1.6), ([(224, 20), (222, 210)], 2.0), ([(12, 20), (10, 200)], 1.8), ([(120, 140), (90, 156)], 1.8))) ])


def _windows():
    import random
    rng, out = random.Random(1901), []
    for gx in range(4, W - 4, 7):
        for gy in range(4, H - 4, 6):
            if rng.random() < .62:
                x, y = gx + rng.uniform(-1.6, 1.6), gy + rng.uniform(-1.4, 1.4)
                for k in range(rng.choice((1, 2, 2, 3))):
                    out.append(S.rect(x + k * 1.25, y, x + k * 1.25 + .62, y + .95, 0.0))
    return S.many(out)


WINDOWS = _windows()
RIM = S.poly([(-20, -20), (256, -20), (256, 3), (-20, 3)], 1.0, seed=300) + S.poly([(-20, -20), (3, -20), (3, 240), (-20, 240)], 1.0, seed=301) + S.poly([(233, -20), (256, -20), (256, 240), (233, 240)], 1.0, seed=302) + S.poly([(-20, 217), (108, 217), (108, 240), (-20, 240)], 0.8, seed=303) + S.poly([(124, 217), (256, 217), (256, 240), (124, 240)], 0.8, seed=304)
ROADS = {"in": ([(116, 215), (116, 204)], 2.0)}
SPEC = ZoneSpec(NAME, W, H, ROADS, rivers=[], lakes={}, deep_shrink={}, mesas=[], ridges=[], woods=[], belts=[], clearings=[], rim={}, rock_rim={}, gaps=[("ell", 116, 212, 7, 7)], fords=[], thicket=None, chasm=SEA, bridges=None, water=None, wood=None, clear=LAND, rock=RIM - QUAY)
CLEARINGS = [(116, 176, 16, 6)]
BLUEBELL_PATCHES = []
TRODDEN = []
LIFT, TINT = (1.0, 1.0), (0.96, 1.0, 1.05)
NPC_POSITIONS = {"dnc_innkeeper": (92, 170), "dnc_shop": (128, 166), "dnc_smith": (144, 168), "dnc_mayor": (108, 168), "dnc_bucket": (118, 188), "dnc_troll": (90, 192), "dnc_orc": (144, 188), "dnc_undead": (136, 174), "dnc_tauren": (100, 178), "dnc_baker": (112, 194), "dnc_tiler": (124, 194)}
SUBZONES = [("Eaves", 78, 156, 82, 58, None), ("The Long Nave", 78, 56, 80, 92, None), ("The Chimneys", 168, 84, 62, 72, None), ("The Copper Quarter", 160, 18, 62, 62, None), ("The Bishop's Leads", 74, 8, 84, 48, None), ("The Monasteries", 10, 78, 62, 62, None), ("The Gutters", 164, 160, 64, 48, None), ("The Steeples", 8, 14, 62, 54, None)]
NO_TREES = [(116, 180, 44, 34), (118, 104, 40, 40), (190, 44, 40, 34), (112, 30, 46, 26), (34, 112, 36, 34), (40, 44, 36, 28), (194, 184, 36, 26), (198, 120, 34, 34)]
CHEST_SPOTS = [(22, 26), (152, 18), (208, 32), (212, 148), (50, 200), (34, 180), (72, 72), (158, 208)]
NPCS = {"chimneys": (180, 98), "copper": (172, 44), "monks": (40, 94), "gutters": (170, 168), "nave": (116, 136)}
SPOTS = {"bucket": [118, 196], "nave_west": [90, 98], "nave_east": [146, 98], "leads": [112, 30], "font_roof": [28, 118], "chimney_a": [184, 94], "chimney_b": [208, 128], "chimney_c": [186, 142], "steeple_tip": [26, 56], "square": [106, 176], "gutter_end": [212, 198], "copper_top": [204, 34], "house_a": [98, 190], "house_b": [146, 172], "house_c": [142, 192]}


def _wide(n):
    from PIL import Image
    im = Image.open(K.where(n) + n + ".png")
    return im.width / im.height


def dress(L):
    # ---- Eaves: sheds, tents and washing, on somebody else's roof
    K.put(L, [("cs_patched_shelter", 88, 164, 7), ("cs_refugee_longhouse", 104, 164, 10), ("cs_cottage_round_window", 142, 164, 9), ("ev_home_round_tower", 130, 162, 9), ("cs_patched_shelter", 94, 188, 6), ("kf_murloc_hut", 146, 194, 6), ("cs_washing_line", 98, 174, 5), ("cs_washing_line", 132, 176, 5), ("cs_lift_pulley", 118, 194, 6), ("cs_fruit_stall", 126, 170, 5), ("cs_mismatched_chairs", 112, 176, 4),
              ("cs_camp_kettle", 106, 172, 3), ("dn_chimney_stone", 84, 176, 5), ("dn_chimney_brick", 148, 176, 5), ("dn_chimney_stone", 110, 162, 5), ("fe_garden_bed", 88, 196, 4), ("fe_garden_bed", 126, 188, 4), ("cs_rope_rail_lantern", 111, 206, 4), ("cs_rope_rail_lantern", 122, 206, 4), ("cs_bakery_cart", 110, 190, 5), ("vy_weathervane", 140, 186, 6)], road_ok=True, nudge=4)
    # ---- the Long Nave
    K.put(L, [("dn_angel", 108, 128, 7), ("dn_angel", 128, 128, 7), ("dn_angel", 86, 92, 7), ("dn_angel", 150, 92, 7), ("dn_angel", 106, 86, 6), ("dn_angel", 130, 86, 6), ("sk_ancient_bell", 142, 104, 6), ("dn_chimney_cold", 126, 114, 4), ("cs_rope_ladder", 110, 112, 5), ("vy_weathervane", 118, 98, 8), ("dw_iron_lamp", 110, 142, 4), ("dw_iron_lamp", 126, 142, 4)], nudge=4)
    # ---- the Chimneys
    K.put(L, [("dn_chimney_brick", x, y, 6) for x, y in ((176, 92), (188, 92), (200, 100), (212, 98), (174, 114), (186, 114), (200, 122), (212, 122), (178, 136), (194, 136), (210, 142), (214, 110))] + [("dn_chimney_stone", 206, 108, 6), ("dn_chimney_stone", 184, 122, 6), ("dn_chimney_cold", 192, 144, 5)], nudge=3)
    # ---- the Copper Quarter, the Leads
    K.put(L, [("vy_weathervane", 176, 38, 8), ("vy_weathervane", 204, 30, 8), ("vy_weathervane", 198, 56, 8), ("cs_lens_telescope", 172, 66, 6), ("cs_bird_nest", 184, 46, 4), ("cs_bird_nest", 206, 40, 4)], nudge=3)
    K.put(L, [("dn_angel", 86, 22, 6), ("dn_angel", 138, 22, 6), ("cs_salvaged_blocks", 100, 26, 4), ("cs_salvaged_blocks", 124, 28, 4), ("cs_cutters_rack", 106, 34, 4), ("cs_lift_tower", 118, 22, 8), ("cs_log_sledge", 130, 34, 5), ("dn_chimney_cold", 92, 46, 5), ("dn_chimney_cold", 142, 44, 5)], nudge=4)
    # ---- the Monasteries: gardens, hives and three bells
    K.put(L, [("cs_shrine_hive", 28, 90, 5), ("fe_garden_bed", 36, 92, 4), ("mg_sapling", 42, 88, 6), ("sk_temple_bell", 24, 122, 7), ("fe_garden_bed", 30, 128, 4), ("mg_blossom_tree", 34, 122, 6), ("cs_open_shrine", 56, 112, 6), ("cs_sky_wheat", 54, 118, 3), ("cs_sky_wheat", 58, 119, 3), ("cs_offering_bowl", 62, 114, 3)], nudge=4)
    # ---- the Gutters, the Steeples, the odd ones
    K.put(L, [("dn_angel", 192, 166, 5), ("cs_bird_nest", 204, 180, 3), ("dn_chimney_cold", 214, 194, 4), ("dn_chimney_cold", 28, 52, 5), ("cs_bird_nest", 50, 34, 3), ("dn_chimney_stone", 74, 72, 5), ("dn_chimney_brick", 72, 138, 5), ("dn_chimney_brick", 60, 170, 5), ("dn_chimney_stone", 32, 178, 5), ("dn_chimney_cold", 158, 148, 5), ("cs_washing_line", 34, 184, 4), ("rowboat_wreck", 160, 208, 4)], nudge=4)
    # ---- and what comes up out of the water where there isn't a roof
    for n, x, y, h in (("dn_steeple_red", 62, 40, 9), ("dn_steeple_dark", 14, 44, 10), ("dn_steeple_grey", 40, 68, 10), ("dn_spire_violet", 38, 18, 9), ("dn_spires_violet", 64, 14, 10), ("dn_steeple_blue", 10, 74, 10), ("dn_tower_top", 82, 122, 9), ("dn_tower_broken", 48, 148, 9), ("dn_steeple_red", 16, 160, 9), ("dn_cottage_top", 78, 206, 8),
                       ("dn_steeple_grey", 152, 128, 9), ("dn_steeple_dark", 158, 66, 9), ("dn_spire_violet", 222, 60, 9), ("dn_steeple_red", 222, 172, 9), ("dn_cottage_top", 152, 180, 7), ("dn_steeple_blue", 222, 18, 10), ("dn_tower_top", 186, 206, 8), ("dn_spire_violet", 96, 62, 8), ("dn_cottage_top", 20, 210, 8), ("dn_steeple_dark", 230, 134, 9)):
        w = max(1, round(h * _wide(n)))
        L.z.add_landmark(K.where(n) + n + ".png", x - w // 2, y - h + 1, w, h, solid=False)


dress_module(globals(), SPEC, rock_h=2.0, chasm_d=7.0, dark=0.18, deep_col=(4, 16, 20),
             ground=[("clay", D.CLAY, CHIMNEYS + ODD, 5.0, 0.5, True), ("copper", D.COPPER, COPPER, 5.0, 0.5, True), ("lead", D.LEAD, LEADS + GUTTERS, 5.0, 0.5, True), ("thatch", D.THATCH, _roof(92, 192, 22, 14, 4, 4) + _roof(136, 170, 30, 20, 0, 3), 6.0, 0.5, True), ("moss", D.MOSS, STEEPLES + _roof(144, 190, 22, 14, -4, 6), 5.0, 0.5, True), ("garden", D.GARDEN, GARDENS, 7.0, 0.6, True),
                     ("planks", D.PLANK, PLANKS - ROOFS.grow(-0.6), 12.0, 0.3, True), ("quay", D.PLANK, QUAY, 8.0, 0.5, True)],
             floor=[("water", D.WATER, SEA.grow(-0.8)), ("streets", D.STREETS, STREETS - LAND.grow(1.2)), ("windows", D.LIT, WINDOWS - LAND.grow(1.0))],
             glows=[(WINDOWS - LAND.grow(1.0), (255, 190, 90), 3.4, 0.42), (GARDENS, (190, 255, 160), 3.0, 0.08)])
K.install(globals(), SPEC, "It's a roof. You're standing on slates, and there's a plank going across to the next one, and there's black water in between. It's as flat as a table. You lean over, to see how deep it is, and there's a street down there, with the lamps lit. Somebody's crossing it. They stop, and they look up.", 19011, D.TREES, D.CLUTTER, spacing=60, grove_keep=0.0)
