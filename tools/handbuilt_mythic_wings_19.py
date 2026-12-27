"""
Hand-built: Evensong's mythic wing (docs/mythic_design.md, 26 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE STAIR (176x204). What the Bishop built it out of. It's one straight stair, thirty-six wide, and every step of it's a different floor out of somebody's house, with two rooms that they haven't got round to yet still standing on either side.
    The Foot of It    Tallow Street (the first flight)    Number Fourteen, and the Schoolroom (one on each side)    The Landing (1 the First Step)    The Second Flight    As Far as They'd Got (2 the Last Step but One)
"""
from tools.cave_kit import lobes, poly, rect, room

STAIR = "Evensong: The Stair"
FLOORS = (STAIR,)
OUTSIDE = {"Evensong": ("Evensong", (123, 13), (123, 21))}
SLUG = {STAIR: "bishopsstair"}
SIZE = {STAIR: (176, 204)}
DOOR = {STAIR: (88, 203)}
START = {STAIR: (88, 195)}
DESC = {STAIR: "It goes straight up. The bottom step's a kitchen floor, and there's still a table leg on it. The next one's somebody's front path, and the next one's a hearth. They've swept them all. You can see your own feet going by a hundred front doors, and there isn't a house behind any one of them."}
DN = "drowned/ground/dn_"
_bare = dict(edge=[], bits=[])
_SCAFFOLD = [("cs_salvaged_blocks", 6), ("cs_cutters_rack", 4), ("ud_dig_scaffold", 7)]
_PARLOR = [("ip_dresser", 4), ("ip_armchair", 4), ("ip_bookcase", 5), ("ip_candelabra", 4)]
_CLASS = [("ip_bench", 3), ("ip_bookcase", 5), ("ip_bench", 3)]
_TREADS = ("kitchen", "path", "hearth", "boards", "flag", "clay", "rug", "lead")


def _flight(y0, y1, x0, x1, step=4.0, start=0):
    """Steps, one under another, and no two next to each other out of the same house."""
    n = int((y1 - y0) / step)
    return {f"_t{int(y0)}_{i}": room(rect(x0, y0 + i * step, x1, y0 + (i + 1) * step, 0.2), _TREADS[(start + i * 3) % len(_TREADS)], **_bare) for i in range(n)}


def build(ring, grid, each):
    return {STAIR: dict(
        seed=1901,
        rooms={"The Foot of It": room(rect(58, 172, 118, 198, 4), "flag", edge=_SCAFFOLD), "Tallow Street": room(rect(70, 128, 106, 174, 1), "flag", **_bare), **_flight(130, 172, 70, 106),
               "Number Fourteen": room(rect(16, 134, 50, 164, 2), "boards", edge=_PARLOR), "_rug": room(lobes((33, 149, 10, 8)), "rug", **_bare), "The Schoolroom": room(rect(126, 134, 162, 164, 2), "boards", edge=_CLASS), "_board": room(rect(136, 140, 152, 143, .4), "slate", **_bare),
               "The Landing": room(poly((52, 96), (64, 86), (112, 86), (124, 96), (124, 116), (112, 128), (64, 128), (52, 116)), "flag_dark", edge=[("dn_angel", 7), ("sm_stone_column", 6)]), "_mat": room(rect(78, 101, 98, 113, 1), "kitchen", **_bare),
               "The Second Flight": room(rect(74, 50, 102, 90, 1), "flag", **_bare), **_flight(52, 88, 74, 102, start=4),
               "As Far as They'd Got": room(poly((44, 26), (58, 10), (118, 10), (132, 26), (130, 44), (116, 54), (60, 54), (46, 44)), "lead", edge=_SCAFFOLD), "_light": room(lobes((88, 30, 22, 11)), "dry", **_bare), "_open": room(lobes((88, 28, 11, 5)), "gold", **_bare)},
        links=[([(88, 190), (88, 202)], 13, "flag"), ([(46, 150), (74, 150)], 10, "boards"), ([(102, 150), (130, 150)], 10, "boards"), ([(88, 132), (88, 122)], 16, "flag"), ([(88, 92), (88, 84)], 16, "flag"), ([(88, 54), (88, 48)], 16, "flag")],
        pools=[(62, 192, 4, 2, 0), (158, 158, 3, 2, 0)], water=("cold_lands/ground/cl_mere_deep", 1.0, "cold_lands/ground/cl_mere_deep", .7), solid_pools=0.6,
        floors={"flag": (DN + "flag", .85), "flag_dark": (DN + "flag_dark", .95), "lead": (DN + "lead", .7), "clay": (DN + "clay", .6), "slate": (DN + "slate", .5), "dry": (DN + "dry", .95), "gold": (DN + "light_gold", .85), "boards": ("moonglade/ground/mg_boardwalk", .75), "hearth": (DN + "mossy", .8), "path": (DN + "dry", .7),
                "kitchen": ("azshara/ground/az_drowned_mosaic", .95), "rug": ("caelora/ground/cs_patchwork_rugs", .8)},
        walls={"wall": (DN + "flag_dark", .42)},
        glows=[("flag", (120, 220, 220), 4.0, .12), ("flag_dark", (110, 200, 220), 4.0, .14), ("boards", (255, 205, 130), 4.0, .2), ("kitchen", (110, 240, 225), 4.0, .18), ("lead", (170, 190, 230), 4.0, .14), ("dry", (255, 236, 190), 5.0, .28), ("gold", (255, 232, 160), 7.0, .4), ("rug", (255, 210, 150), 4.0, .2)],
        dressing=[*each(5, *(("gothic_gate", x, y) for x, ys in ((68, (134, 158, 168)), (108, (134, 158, 168)), (72, (58, 70, 82)), (104, (58, 70, 82))) for y in ys)), *each(4, ("ip_armchair", 28, 144), ("ip_armchair", 40, 144), ("cs_camp_kettle", 34, 140)), *each(3, *(("ip_bench", x, y) for x in (136, 148) for y in (149, 156))), *each(9, ("na_scaffold_tower", 54, 32), ("na_scaffold_tower", 122, 32)), *each(4, ("cs_salvaged_blocks", 72, 182), ("cs_salvaged_blocks", 104, 182))],
        chests=[(20, 160), (158, 138), (118, 22)], bosses=[(88, 107, "The Very Bottom Step"), (88, 32, "The Last Step but One")], final="The Last Step but One", bits=[],
    )}


NS, CR, HS = "Mason on the Night Shift", "Carrier, Two at a Time", "Hearthstone, Still Warm"
TRASH = {STAIR: [(74, 186, (CR, NS, CR, NS)), (100, 176, (CR, CR, NS, HS)), (88, 162, (HS, CR, NS, CR)), (36, 150, (HS, HS, CR)), (144, 146, (NS, CR, NS, CR)), (88, 138, (NS, HS, NS, CR)), (88, 74, (HS, NS, HS, NS)), (88, 58, (NS, CR, HS, CR, NS))]}
SHADES = {STAIR: 0.12}
