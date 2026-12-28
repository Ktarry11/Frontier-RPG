"""
Hand-built: Nordglim's dungeon and its two caves (docs/nordglim_brief.md, 27 Dec 2026).

THE UNLIT (212x216), level 60 ............. the lights went out under the one window, and something's sat down there
    The Last Lamp  1 the footprints   The Draft  2 under the door   The Candle Room  3 the moth   The End of the Line  4 the wolf   Where It's Sat Down  5 the Long Night
    The Glimmer (heroic only): what the dark's afraid of
UNDER THE DRUM (128x112), level 60 ........ you can hear it from the inside
OLD HIBBE'S SLEEP (128x108), level 60 ........ mind the paws

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_nordglim_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
import numpy as np

from tools.cave_kit import CaveKit, contours, heaps, lobes, poly, room
from tools.deep_layouts import relay

UNLIT, DRUM, SLEEP = "The Unlit", "Under the Drum", "Old Hibbe's Sleep"
FLOORS = (UNLIT, DRUM, SLEEP)
ABOVE = "Nordglim"
REGION = {f: ABOVE for f in FLOORS}
SIZE = {UNLIT: (212, 216), DRUM: (128, 112), SLEEP: (128, 108)}
DOOR = {UNLIT: (106, 215), DRUM: (64, 111), SLEEP: (24, 107)}
START = {UNLIT: (106, 207), DRUM: (64, 103), SLEEP: (24, 99)}
OUTSIDE = {UNLIT: (152, 28), DRUM: (262, 60), SLEEP: (24, 104)}
DESC = {
    UNLIT: "You go down a tunnel in the ice, and it's green, and then it's a darker sort of green, and then it isn't. Your lamp's still going. It doesn't seem to be doing very much. It lights up your hand. There's a line of old lamps, on poles, that somebody's put out for you to follow, and somebody's put each of them *out*. You can hear a very large thing breathing through its nose.",
    DRUM: "It's round, and it's warm, and the ceiling's a skin. You can see the light coming through it, and the veins. Somebody walks over the top of you, up there, and it goes 'doom,' and all the dust jumps up off the floor and comes down again somewhere else. It's quiet for a bit. Then it goes 'doom' again, and there isn't anybody walking.",
    SLEEP: "It's very soft underfoot. You've been going along for some time, on your hands and knees, before it goes up, and it stops, and it goes down. It's fur. It's all fur, and it's asleep. There's a smell of blackberries. You'll want to go round by the wall, and you'll want to do it in your socks.",
}
TH, FE = "thunvald/th_", "feralas/ground/fe_"
_COLD = [("ent_side_standing_stones_a", 4), ("nor_dead_lamp", 5), ("cs_salvaged_blocks", 3)]
_HIDE = [("sn_hide_frame", 4), ("sc_crates_small", 3), ("sn_drying_rack", 4)]
_DEN = [("nor_antler_tree", 4), ("fe_nurse_log", 4), ("sn_rib_bones", 4)]


def _trail(pts, half=1.0):
    """Somebody's been along here, and it's a line of feet."""
    p = np.array(pts, float)

    def f(x, y):
        best = np.full(np.shape(x), -9.0)
        for (ax, ay), (bx, by) in zip(p[:-1], p[1:]):
            L = np.hypot(bx - ax, by - ay)
            t = ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / L
            d = np.abs((x - ax) * (by - ay) - (y - ay) * (bx - ax)) / L
            side = np.where(np.mod(np.floor(t / 2.2), 2) == 0, 1.0, -1.0)
            off = np.abs(((x - ax) * (by - ay) - (y - ay) * (bx - ax)) / L - side * .9)
            foot = np.minimum(.62 * half - off * .8, .8 * half - np.abs(np.mod(t, 2.2) - 1.1))
            best = np.maximum(best, np.where((t >= 0) & (t <= L) & (d < 3), foot, -9))
        return best
    return f


def _rings(cx, cy, rs, w=.5, flat=.82):
    return lambda x, y: np.max([w - np.abs(np.hypot(x - cx, (y - cy) / flat) - r) for r in rs], axis=0)


def _lace(cx, cy, r, n, flat=.82):
    def f(x, y):
        d, a = np.hypot(x - cx, (y - cy) / flat), np.arctan2((y - cy) / flat, x - cx)
        return np.minimum(.55 - np.abs(np.sin(a * n / 2)) * d * 2 / n, np.minimum(d - r * .82, r - d))
    return f


PLANS = {}
PLANS[UNLIT] = dict(
    seed=15351,
    rooms={"The Last Lamp": room(lobes((106, 192, 25, 15)), "ice", edge=_COLD), "The Draft": room(poly((18, 146), (46, 136), (64, 150), (60, 172), (32, 182), (14, 168)), "ice", edge=_COLD), "The Candle Room": room(lobes((172, 154, 25, 19)), "ice", edge=_COLD), "The Long Dark": room(lobes((106, 122, 30, 22)), "deep", edge=_COLD), "The End of the Line": room(poly((14, 82), (40, 72), (62, 80), (60, 104), (34, 112), (12, 100)), "deep", edge=_COLD), "The Glimmer": room(lobes((178, 86, 22, 18)), "glim", edge=_COLD), "Where It's Sat Down": room(lobes((106, 44, 42, 26)), "deep", edge=_COLD)},
    links=[([(106, 200), (106, 215)], 13, "ice"), ([(88, 186), (54, 168)], 11, "ice"), ([(124, 186), (154, 166)], 11, "ice"), ([(106, 182), (106, 138)], 11, "ice"), ([(56, 148), (82, 130)], 11, "deep"), ([(156, 144), (130, 130)], 11, "deep"), ([(82, 114), (56, 100)], 11, "deep"), ([(130, 112), (162, 94)], 11, "glim"), ([(106, 104), (106, 66)], 14, "deep"), ([(38, 78), (68, 54)], 10, "deep")],
    pools=[(24, 162, 6, 4, 0), (188, 150, 6, 4, 0), (24, 92, 5, 4, 0), (82, 34, 7, 4, 0)], water=(TH + "glacier_ice", .5, TH + "glacier_ice", .34),
    floors={"ice": (TH + "glacier_ice", .62), "deep": (TH + "glacier_ice", .40), "glim": (TH + "glacier_ice", .78), "snow": (TH + "packed_snow", .74), "black": (TH + "open_sky", .10), "foot": (TH + "packed_snow", 1.10), "wax": (TH + "marble_sand", 1.0), "seat": (TH + "basalt", .52)}, walls={"wall": (TH + "glacier_ice", .24)},
    floor_shapes={"feet": ("foot", _trail([(106, 212), (106, 194), (88, 186), (54, 168), (36, 158)])), "feet2": ("foot", _trail([(106, 178), (106, 122), (104, 62)])), "candles": ("wax", _rings(172, 154, (8, 14), .7)), **contours("sit", [(106, 42, 32, 18)], [("black", 1.0), ("deep", .86), ("black", .66), ("seat", .40)], .14, 6), **heaps("dr", [("snow", 120, 196, 8), ("snow", 40, 172, 7), ("snow", 28, 146, 7), ("snow", 128, 112, 8), ("snow", 84, 130, 7), ("snow", 40, 102, 7), ("snow", 160, 164, 7)], 81), **contours("gl", [(178, 86, 15, 11)], [("snow", 1.0), ("glim", .82), ("snow", .50), ("glim", .38)], .12, 5)},
    glows=[("glim", (90, 255, 170), 4.0, .20), ("ice", (90, 200, 220), 4.0, .06)],
    bosses=[(106, 188, "The Footprints With Nobody in Them"), (38, 156, "What Comes In Under the Door"), (172, 160, "The Moth That Ate the Lamps"), (38, 92, "The Wolf at the Back of the Line"), (106, 48, "The Long Night, Who's Only Sat Down"), (178, 94, "What the Dark's Afraid Of")], final="The Long Night, Who's Only Sat Down",
    dressing=[("nor_dead_lamp", 96, 202, 6, "core"), ("nor_dead_lamp", 116, 176, 6, "core"), ("nor_dead_lamp", 72, 180, 6, "core"), ("nor_dead_lamp", 140, 178, 6, "core"), ("nor_dead_lamp", 98, 150, 6, "core"), ("nor_dead_lamp", 114, 84, 6, "core"), ("nor_dead_lamp", 160, 142, 6, "core"), ("nor_dead_lamp", 184, 142, 6, "core"), ("nor_dead_lamp", 160, 166, 6, "core"), ("nor_dead_lamp", 186, 166, 6, "core"), ("nor_stone_elk", 122, 132, 7, "core"), ("nor_stone_elk", 90, 112, 7, "core"), ("sc_freight_sledge", 128, 186, 6, "core")], bits=[], chests=[(20, 172), (194, 158), (194, 92)],
)
PLANS[DRUM] = dict(
    seed=15352,
    rooms={"The Rim": room(lobes((64, 92, 17, 11)), "skin", edge=_HIDE), "The Left Lacing": room(lobes((26, 62, 15, 14)), "skin", edge=_HIDE), "The Right Lacing": room(lobes((102, 62, 15, 14)), "skin", edge=_HIDE), "The Middle of the Skin": room(lobes((64, 34, 29, 21)), "skin", edge=_HIDE)},
    links=[([(64, 98), (64, 111)], 12, "skin"), ([(54, 86), (36, 72)], 11, "skin"), ([(74, 86), (92, 72)], 11, "skin"), ([(32, 50), (44, 42)], 11, "skin"), ([(96, 50), (84, 42)], 11, "skin")],
    pools=[], water=(TH + "glacier_ice", .7, TH + "glacier_ice", .5), floors={"skin": (TH + "carved_sand", .84), "worn": (TH + "carved_sand", 1.20), "lace": (TH + "log_wall", 1.1), "ring": (TH + "carved_sand", .62)}, walls={"wall": (TH + "log_wall", .52)},
    floor_shapes={"rings": ("ring", _rings(64, 34, (7, 12, 17, 22), .5)), "worn": ("worn", lambda x, y: 6 - np.hypot(x - 64, (y - 34) / .82)), "lace": ("lace", _lace(64, 34, 27, 22)), "l2": ("lace", _lace(26, 62, 13, 12)), "l3": ("lace", _lace(102, 62, 13, 12))},
    glows=[("skin", (255, 190, 120), 4.0, .08)], bosses=[(64, 38, "The Beat That Lost Its Place")], final="The Beat That Lost Its Place", fixed_spawns=False, dressing=[("sn_hide_banner", 48, 88, 6, "core"), ("sn_hide_banner", 80, 88, 6, "core")], bits=[], chests=[(18, 68), (110, 68)],
)
PLANS[SLEEP] = dict(
    seed=15353,
    rooms={"The Doormat of Leaves": room(lobes((24, 88, 14, 12)), "leaf", edge=_DEN), "The Warm Bit": room(lobes((36, 48, 18, 16)), "fur", edge=_DEN), "The Larder of Berries": room(lobes((92, 80, 19, 13)), "leaf", edge=_DEN), "Between the Paws": room(lobes((90, 32, 25, 19)), "fur", edge=_DEN)},
    links=[([(24, 94), (24, 107)], 12, "leaf"), ([(26, 78), (32, 62)], 11, "leaf"), ([(36, 88), (76, 84)], 11, "leaf"), ([(52, 42), (68, 36)], 11, "fur"), ([(92, 68), (90, 50)], 11, "fur")],
    pools=[(104, 84, 5, 3, 0)], water=(TH + "red_clay", .6, TH + "red_clay", .5), floors={"leaf": (TH + "birch_leaves", .70), "fur": (TH + "silver_grass", 1.02), "tuft": (TH + "silver_grass", 1.36), "berry": (TH + "red_clay", .80)}, walls={"wall": (FE + "loam_roots", .54)},
    floor_shapes={"paws": ("tuft", lambda x, y: np.max([4.6 - np.hypot(x - 78, (y - 44) / .8), 4.6 - np.hypot(x - 102, (y - 44) / .8)], axis=0)), **heaps("bb", [("berry", 86, 82, 6), ("berry", 98, 76, 5)], 82), **contours("curl", [(90, 28, 19, 12)], [("tuft", 1.0), ("fur", .82), ("tuft", .56), ("fur", .42)], .10, 3)},
    glows=[("fur", (190, 210, 255), 4.0, .07)], bosses=[(90, 38, "Old Hibbe, Who's Been Woken Up")], final="Old Hibbe, Who's Been Woken Up", fixed_spawns=False, dressing=[("sc_street_lamp", 34, 96, 5, "core")], bits=[], chests=[(44, 40), (80, 86)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
UN, HO, DR, LA = "Lump of the Long Night", "Hound Without a Light", "Draft in the Tunnel", "Lamp That's Out"
TRASH = {UNLIT: [(94, 204, (UN, LA, UN)), (120, 200, (LA, LA, UN)), (72, 178, (DR, UN, DR)), (138, 176, (LA, UN, LA)), (24, 172, (DR, DR, UN)), (52, 166, (DR, UN, DR)), (28, 144, (DR, HO, DR)), (156, 158, (LA, LA, UN, LA)), (188, 164, (LA, UN, LA)), (174, 140, (LA, LA, LA, LA)), (106, 162, (UN, HO, UN)), (86, 130, (HO, HO, UN)), (126, 128, (UN, HO, UN, HO)), (106, 110, (HO, UN, HO)), (70, 106, (HO, HO, UN)), (24, 84, (HO, HO, HO)), (52, 88, (HO, UN, HO)), (148, 100, (LA, UN, LA)), (166, 80, (LA, LA, LA, LA)), (106, 84, (HO, UN, UN, HO)), (54, 66, (UN, HO, UN)), (76, 48, (UN, DR, UN)), (136, 48, (UN, DR, UN))]}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH.get(name, ())]


_AIR = {UNLIT: dict(shade={"layer": "shade_cave_vignette", "strength": .24}, weather=[{"layer": "atm_waterfall_mist", "strength": .06, "floor": .03, "tile": 16, "speed": (-3, 1)}]), DRUM: dict(shade={"layer": "shade_cave_vignette", "strength": .14}), SLEEP: dict(shade={"layer": "shade_cave_vignette", "strength": .18})}
_SLUG = {UNLIT: "unlit", DRUM: "underdrum", SLEEP: "longsleep"}
relay(globals())
for _f_, _p in PLANS.items():
    _s = _SLUG[_f_]
    _p.update(size=SIZE[_f_], door=DOOR[_f_], start=START[_f_], desc=DESC[_f_], region=REGION[_f_], slug="nordglim_" + _s, baked=f"assets/tiles/thunvald/baked_{_s}", packs=packs(_f_), effects=_AIR[_f_])
KIT = CaveKit("nordglim_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
