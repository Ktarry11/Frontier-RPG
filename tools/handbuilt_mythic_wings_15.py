"""
Hand-built: the Round Road's mythic wing (docs/mythic_design.md, 26 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE OTHER WAY ROUND (188x176), the Eighty-Eighth. Out of the back of the Staff Hall, where the road goes down the mountain again, at night. Some people walk it backwards. It's said that you'll meet somebody.
    The Back Step    The Lit Mile (the lanterns)    The Long Row (off to the side)    The Turn (1 the Man Who Turned Round)    The Tea Stall, Shut    The Red Mile    Where It Starts (2 the Road)
"""
from tools.cave_kit import lobes, poly, room

OTHER = "The Eighty-Eighth: The Other Way Round"
FLOORS = (OTHER,)
OUTSIDE = {"The Eighty-Eighth": ("The Eighty-Eighth", (104, 14), (104, 20))}
SLUG = {OTHER: "otherway"}
SIZE = {OTHER: (188, 176)}
DOOR = {OTHER: (150, 175)}
START = {OTHER: (150, 167)}
DESC = {OTHER: "It's dark, and it's cold, and it smells of cedar. You've come out at the back. The road goes on down the mountain, with a lantern every few yards, and they've all been lit. It's the same road. It's only that you've got it the other way round now, and there's somebody coming up it."}
RR = "round_road/ground/"
_bare = dict(edge=[], bits=[])
_CEDAR = [("rr_cedar", 9), ("rr_cedar", 8), ("rr_cedar", 10)]
_MAPLE = [("rr_maple_red", 7), ("rr_cedar", 9), ("rr_maple_red", 6)]


def build(ring, grid, each):
    return {OTHER: dict(
        seed=1501,
        rooms={"The Back Step": room(lobes((150, 157, 19, 12)), "paving", edge=_CEDAR), "The Lit Mile": room(poly((126, 120), (150, 112), (172, 120), (170, 138), (146, 142), (124, 136)), "needles", edge=_CEDAR),
               "The Turn": room(lobes((78, 128, 24, 17)), "gravel", edge=[("rr_maple_gold", 7), ("rr_cedar", 9)]), "The Red Mile": room(poly((18, 74), (40, 64), (62, 72), (66, 90), (48, 102), (24, 98)), "red", edge=_MAPLE),
               "The Tea Stall, Shut": room(lobes((22, 134, 15, 13)), "needles", edge=_CEDAR), "The Long Row": room(poly((92, 78), (128, 74), (146, 82), (142, 96), (112, 100), (90, 94)), "moss", edge=_CEDAR),
               "Where It Starts": room(lobes((100, 34, 40, 25)), "moss", edge=_MAPLE), "_round": room(lobes((100, 34, 30, 18)), "paving", **_bare), "_inside": room(lobes((100, 34, 20, 11)), "needles", **_bare),
               "_walk": room(poly((48, 104), (41, 103), (33, 90), (38, 78), (34, 66), (43, 63), (46, 78), (41, 89)), "paving", **_bare), "_mile": room(poly((145, 144), (155, 143), (153, 130), (140, 122), (122, 123), (122, 132), (138, 131)), "paving", **_bare),
               "_middle": room(lobes((100, 34, 9, 5)), "gravel", **_bare)},
        links=[([(150, 160), (150, 172)], 13, "paving"), ([(152, 150), (150, 134)], 13, "paving"), ([(134, 128), (114, 124), (96, 126)], 13, "paving"), ([(62, 122), (50, 110), (44, 94)], 13, "paving"), ([(58, 136), (44, 142), (30, 136)], 8, "needles"),
               ([(38, 74), (44, 54), (66, 40)], 13, "paving"), ([(150, 118), (152, 104), (138, 92)], 9, "needles")],
        pools=[(112, 90, 5, 3, 0)], water=(RR + "rr_river", .6, RR + "rr_river", .42), solid_pools=0.6,
        floors={"paving": (RR + "rr_old_paving", .5), "needles": (RR + "rr_needles", .46), "gravel": (RR + "rr_raked_gravel", .46), "red": (RR + "rr_red_leaves", .4), "moss": (RR + "rr_moss", .42)}, walls={"wall": (RR + "rr_cliff", .24)},
        glows=[("paving", (255, 180, 95), 4.5, .3), ("gravel", (190, 210, 255), 3.6, .16), ("red", (255, 130, 100), 2.4, .12), ("moss", (150, 190, 230), 2.4, .1)],
        dressing=[*each(5, ("rr_stone_lantern", 140, 160), ("rr_stone_lantern", 160, 160), ("rr_stone_lantern", 142, 146), ("rr_stone_lantern", 159, 144), ("rr_stone_lantern", 138, 121), ("rr_stone_lantern", 128, 134), ("rr_stone_lantern", 112, 118), ("rr_stone_lantern", 108, 131),
                          ("rr_stone_lantern", 60, 112), ("rr_stone_lantern", 40, 108), ("rr_stone_lantern", 34, 62), ("rr_stone_lantern", 54, 52)), *ring("rr_stone_lantern", 5, 100, 34, 27, 15, (20, 65, 115, 160, 200, 245, 295, 340)), *each(12, ("rr_great_cedar", 100, 30)),
                  *each(4, ("rr_jizo_row", 104, 82), ("rr_jizo_row", 118, 80), ("rr_jizo_row", 132, 84), ("rr_jizo_row", 124, 95)), *each(7, ("rr_tea_stall", 20, 128)), *each(8, ("rr_maple_red", 54, 80), ("rr_maple_gold", 84, 118)), *each(6, ("rr_wayside_shrine", 164, 126)), *each(3, ("rr_staff_rack", 144, 152), ("rr_firewood", 30, 142))],
        chests=[(14, 138), (126, 84), (130, 26)], bosses=[(78, 128, "The Man Who Turned Round"), (100, 44, "The Road, Coming the Other Way")], final="The Road, Coming the Other Way", bits=[],
    )}


WG, LB, CN = "Walker, Heading Home", "Lantern Lit for Somebody Else", "Crow That Knows Both Ways"
TRASH = {OTHER: [(152, 142, (WG, LB, WG, CN)), (158, 122, (LB, WG, LB, WG)), (116, 124, (WG, CN, WG, LB)), (52, 106, (CN, WG, CN, WG)), (36, 82, (LB, WG, CN, WG)), (22, 130, (CN, CN, LB)), (116, 88, (LB, LB, WG, LB)), (50, 52, (WG, LB, CN, WG, WG))]}
SHADES = {OTHER: 0.2}
