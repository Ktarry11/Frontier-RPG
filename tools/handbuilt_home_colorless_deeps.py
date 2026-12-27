"""
Hand-built: the Colorless Country's dungeon and its two caves (docs/colorless_country_brief.md, 26 Dec 2026).

THE VAT HOUSE (188x180), level 45-47 ... a ring of great rooms with the loom in the middle of it. You go all the way round, red and then yellow and then blue, before there's a way in.
    The Drying Hall    The Red Room  1 What Settled in the Red Vat    The Yellow Room  2 The Mordant    The Blue Room  3 Blue-Handed Orrin    The Pattern Room  4 Isaure Vell, Master Dyer    The Loom  5 The Cloth of Every Color
    The Cloth Store (heroic only)  The Moth That Found It
THE HARE WARREN (128x112), level 44-45 ... white tunnels in the chalk, and it's brighter in there than it is outside
THE OCHRE PIT (120x116), level 45-46 ..... they dug for yellow, and then for red, and then they broke through into something

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_home_colorless_deeps
HARD CONTRACTS (world/homebrew_zones.py): DOOR, START and OUTSIDE.
"""
from tools.cave_kit import CaveKit, lobes, poly, rect, room
from tools.handbuilt_mythic_wings import each

VATS, WARREN, OCHRE = "The Vat House", "The Hare Warren", "The Ochre Pit"
FLOORS = (VATS, WARREN, OCHRE)
COUNTRY = "The Colorless Country"
REGION = {f: COUNTRY for f in FLOORS}
SIZE = {VATS: (188, 180), WARREN: (128, 112), OCHRE: (120, 116)}
DOOR = {VATS: (94, 179), WARREN: (18, 111), OCHRE: (100, 115)}
START = {VATS: (94, 171), WARREN: (18, 103), OCHRE: (100, 107)}
OUTSIDE = {VATS: (112, 78), WARREN: (204, 190), OCHRE: (12, 90)}
DESC = {
    VATS: "Wet cloth, hanging up in the dark, as far back as you can see, and none of it's any color. Something's dripping. A long way in there's a loom going, thump and rattle, thump and rattle. It doesn't stop while you listen.",
    WARREN: "It's white in here, and it's soft, and it comes off on your sleeves. The roof's low. There are a great many small round doors, and out of nearly every one of them there's a pair of ears.",
    OCHRE: "The smell of clay comes up to meet you. The walls are yellow at the top and orange lower down, and at the bottom they're a very dark red. It hasn't gone grey. Nobody ever told it, down here.",
}
CC = "colorless/ground/cc_"
_DRY = [("cc_washing_line", 5), ("cc_washing_line", 5), ("cc_wheat_stook", 3)]
_RED, _YEL, _BLU = [("cr_fern", 3), ("cr_lupins", 3), ("cr_hedge", 3)], [("cy_wheat", 3), ("cy_flowers", 3), ("cy_lupins", 3)], [("cb_reeds", 4), ("cb_lupins", 3), ("cb_hedge", 3)]
_CHALK = [("cc_split_outcrop", 4), ("cc_shore_boulders", 3)]
_PIT = [("st_ore_cart", 4), ("cs_cutters_rack", 4)]

PLANS = {}
PLANS[VATS] = dict(
    seed=5701,
    rooms={
        "The Drying Hall": room(rect(66, 146, 122, 174, 3), "boards", edge=_DRY), "The Red Room": room(poly((14, 118), (28, 104), (52, 104), (62, 120), (56, 142), (30, 148), (14, 138)), "red", edge=_RED), "The Yellow Room": room(poly((16, 50), (34, 36), (58, 40), (64, 58), (54, 76), (28, 78), (14, 66)), "yellow", edge=_YEL),
        "The Blue Room": room(poly((124, 56), (134, 38), (158, 34), (174, 48), (172, 70), (152, 78), (130, 74)), "blue", edge=_BLU), "The Pattern Room": room(rect(136, 108, 176, 138, 4), "flags", edge=[("cs_scholar_desk", 4), ("cs_trunk_stack", 4), ("cs_scroll_crate", 3)]),
        "The Loom": room(lobes((94, 104, 27, 21)), "boards", edge=[("cs_banner_pole", 6)]), "_loom_rug": room(lobes((94, 104, 19, 14)), "every"), "_loom_mid": room(lobes((94, 104, 10, 7)), "linen"), "_runner": room(rect(89, 148, 99, 174), "linen"),
        "_red_step": room(lobes((36, 126, 15, 12)), "flags"), "_yellow_step": room(lobes((40, 58, 14, 11)), "flags"), "_blue_step": room(lobes((150, 56, 14, 12)), "flags"), "_pattern_rug": room(rect(144, 114, 168, 132, 3), "linen"),
        "_red_a": room(lobes((22, 130, 6, 5)), "red_dye"), "_red_b": room(lobes((49, 112, 6, 4)), "red_dye"), "_yellow_a": room(lobes((24, 64, 6, 5)), "yellow_dye"), "_yellow_b": room(lobes((52, 46, 6, 4)), "yellow_dye"),
        "The Cloth Store": room(poly((74, 14), (110, 10), (122, 22), (116, 40), (84, 44), (70, 32)), "linen", edge=[("cs_trunk_stack", 4), ("cs_tarp_crates", 4)]),
    },
    links=[([(74, 156), (58, 146), (46, 134)], 13, "boards"), ([(32, 110), (26, 92), (32, 70)], 13, "boards"), ([(56, 54), (94, 58), (134, 56)], 13, "boards"), ([(158, 72), (166, 92), (158, 114)], 13, "boards"), ([(142, 122), (126, 116), (112, 108)], 13, "boards"), ([(94, 56), (96, 36)], 8, "linen")],
    pools=[(164, 48, 6, 4, 0), (136, 68, 5, 3, 0)], water=(CC + "blue_dye", .9, CC + "blue_dye", .7), solid_pools=0.8,
    floors={"boards": (CC + "grey_boards", .62), "flags": (CC + "grey_flags", .7), "linen": (CC + "linen", .66), "red": (CC + "red_flags", .8), "yellow": (CC + "yellow_flags", .72), "blue": (CC + "blue_flags", .85), "every": (CC + "every_color", .85), "red_dye": (CC + "red_dye", .95), "yellow_dye": (CC + "yellow_dye", .9)}, walls={"wall": (CC + "grey_wall", .42)},
    glows=[("red", (255, 80, 70), 5.0, .26), ("yellow", (255, 220, 90), 5.0, .22), ("red_dye", (255, 60, 50), 4.0, .3), ("yellow_dye", (255, 225, 70), 4.0, .3), ("blue", (90, 150, 255), 5.0, .28), ("every", (255, 240, 220), 6.0, .24), ("linen", (230, 235, 245), 3.0, .1)],
    bosses=[(36, 124, "What Settled in the Red Vat"), (40, 60, "The Mordant"), (150, 58, "Blue-Handed Orrin"), (156, 124, "Isaure Vell, Master Dyer"), (94, 106, "The Cloth of Every Color"), (96, 26, "The Moth That Found It")], final="The Cloth of Every Color",
    dressing=[*each(7, ("cr_vat", 36, 114), ("cy_vat", 40, 48), ("cb_vat", 150, 44)), *each(9, ("cr_ring", 22, 114), ("cy_ring", 26, 48), ("cb_ring", 166, 60)), *each(8, ("cs_silk_stall", 94, 90)), *each(7, ("cs_open_hands_banner", 78, 96), ("cs_open_hands_banner", 110, 96)), *each(5, ("cc_washing_line", 80, 154), ("cc_washing_line", 108, 154), ("cc_washing_line", 80, 166), ("cc_washing_line", 108, 166), ("cc_washing_line", 60, 57), ("cc_washing_line", 116, 54)), *each(6, ("cs_scholar_desk", 156, 114))], bits=[], chests=[(20, 142), (170, 134), (114, 18)],
)
PLANS[WARREN] = dict(
    seed=5702,
    rooms={"The Way In": room(lobes((18, 96, 11, 10)), "chalk", edge=_CHALK), "The Long Run": room(poly((36, 78), (62, 70), (86, 76), (90, 92), (64, 100), (38, 96)), "chalk", edge=_CHALK), "The Nursery": room(lobes((108, 72, 13, 12)), "straw", edge=[("cc_haystack", 3)]), "The Side Doors": room(lobes((22, 54, 13, 12)), "straw", edge=[("cc_wheat_stook", 3)]),
           "The Moot": room(poly((40, 14), (76, 10), (92, 24), (86, 46), (56, 52), (36, 38)), "chalk", edge=_CHALK), "_ring": room(lobes((64, 30, 14, 10)), "straw"), "_bank": room(lobes((58, 88, 12, 5)), "straw")},
    links=[([(22, 94), (44, 88)], 10, "chalk"), ([(84, 82), (100, 76)], 9, "chalk"), ([(44, 80), (28, 62)], 9, "chalk"), ([(64, 74), (66, 46)], 11, "chalk"), ([(28, 48), (44, 36)], 8, "chalk")],
    pools=[(74, 88, 4, 3, 0)], water=(CC + "chalk", 1.0, CC + "chalk", .9), solid_pools=0.6, floors={"chalk": (CC + "chalk", .95), "straw": (CC + "dust", .8)}, walls={"wall": (CC + "chalk_wall", .7)}, glows=[("chalk", (240, 245, 255), 4.0, .14)],
    bosses=[(64, 30, "Old Jack, Who's Always Been White")], final="Old Jack, Who's Always Been White", fixed_spawns=False, dressing=[*each(8, ("cc_moonstone", 64, 18)), *each(5, ("cc_moonstone", 50, 24), ("cc_moonstone", 78, 24))], bits=[], chests=[(114, 78), (14, 50)],
)
PLANS[OCHRE] = dict(
    seed=5703,
    rooms={"The Yellow Bench": room(poly((82, 86), (112, 84), (114, 110), (84, 112)), "ochre", edge=_PIT), "The Orange Bench": room(poly((22, 74), (58, 68), (68, 82), (56, 98), (26, 100), (14, 88)), "ochre", edge=_PIT), "The Old Face": room(lobes((102, 48, 11, 14)), "ochre", edge=_PIT),
           "The Red Bottom": room(poly((22, 16), (56, 10), (74, 22), (72, 44), (46, 54), (20, 44)), "deep", edge=[("cs_split_outcrop", 4)]), "_dig": room(lobes((46, 32, 15, 11)), "ochre")},
    links=[([(88, 96), (60, 88)], 11, "ochre"), ([(100, 88), (102, 58)], 9, "ochre"), ([(40, 76), (44, 46)], 11, "deep")],
    pools=[(34, 88, 5, 3, 0)], water=(CC + "ochre_deep", 1.0, CC + "ochre_deep", .8), solid_pools=0.6, floors={"ochre": (CC + "ochre", .8), "deep": (CC + "ochre_deep", .8)}, walls={"wall": (CC + "ochre_wall", .55)}, glows=[("ochre", (255, 190, 90), 4.0, .16), ("deep", (255, 110, 70), 4.0, .2)],
    bosses=[(46, 30, "What They Dug Past")], final="What They Dug Past", fixed_spawns=False, dressing=[*each(7, ("st_climbing_rig", 48, 18)), *each(3, ("tau_cook_fire", 96, 98))], bits=[], chests=[(106, 40), (20, 92)],
)
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
VH, BG, LI, LS = "Vat Hand, Bleached Through", "Bleached Guard", "Lint", "Loom Spider"
TRASH = {VATS: [(80, 160, 45, (VH, VH, LI, VH)), (108, 160, 45, (VH, BG, VH, LI)), (58, 144, 45, (LI, LI, LI, VH)), (28, 114, 45, (VH, VH, BG, VH)), (28, 92, 45, (BG, VH, BG, LI)), (28, 72, 45, (LI, VH, LI, VH)), (54, 66, 45, (VH, VH, VH, BG)), (76, 56, 46, (LS, LS, LI, LS)), (112, 56, 46, (BG, LS, BG, VH)), (138, 48, 46, (VH, LI, VH, BG)), (164, 64, 46, (LS, VH, LS, LI)),
                 (164, 92, 46, (BG, BG, LS, VH)), (146, 134, 46, (LS, LS, LS, LI)), (126, 116, 46, (BG, LS, BG, LS, LI)), (78, 98, 46, (LS, LI, LS, LI)), (110, 98, 46, (LI, LS, BG, LS))]}


def packs(name):
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, lvl, who) in TRASH.get(name, ())]


_DUST = {"sprites": ["p_ember"], "count": 4, "size": 0.25, "fall": 3, "wind": 1, "sway": 6, "spin": 0}
_SLUG = {VATS: "vats", WARREN: "warren", OCHRE: "ochre"}
for _f, _p in PLANS.items():
    _s = _SLUG[_f]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="colorless_" + _s, baked=f"assets/tiles/colorless/baked_{_s}", packs=packs(_f), effects=dict(shade={"layer": "shade_cave_vignette", "strength": .10}, particles=_DUST))
KIT = CaveKit("colorless_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)
