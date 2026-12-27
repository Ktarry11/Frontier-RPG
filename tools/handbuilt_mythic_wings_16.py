"""
Hand-built: the Vat House's mythic wing (docs/mythic_design.md, 26 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE FULLING ROOM (184x172). Behind the Cloth Store. It's where cloth goes to be made white before anybody dyes it: you soak it, and you beat it, and you stretch it out on hooks, and you leave it on the grass for the sun. All of it's still going.
    The Soaking Step    The Long Troughs    The Beating Floor (1 the Fuller)    The Drying Loft (off to the side)    The Tenter Yard (cloth on hooks)    The Bleaching Green (2 Plain Linen)
"""
from tools.cave_kit import lobes, poly, rect, room

FULLING = "The Vat House: The Fulling Room"
FLOORS = (FULLING,)
OUTSIDE = {"The Vat House": ("The Vat House", (96, 12), (96, 19))}
SLUG = {FULLING: "fulling"}
SIZE = {FULLING: (184, 172)}
DOOR = {FULLING: (30, 171)}
START = {FULLING: (30, 163)}
DESC = {FULLING: "It smells of soap, and it's so bright that you've got to shut one eye. There's water running in long stone troughs. Something heavy comes down a long way in, and there's a gap, and it comes down again. Everything in here's clean. You look at your boots, and you feel that somebody else is looking at them too."}
CC = "colorless/ground/cc_"
_bare = dict(edge=[], bits=[])
_LINES = [("cc_washing_line", 5), ("cc_washing_line", 5), ("cc_hay_cart", 4)]
_GREEN = [("cc_silver_birch", 8), ("cc_blossom_tree", 8), ("cc_silver_birch", 9)]


def build(ring, grid, each):
    strips = {f"_strip{i}": room(poly((x - 3, 20 + d), (x + 3, 19 + d), (x + 5, 50 + d), (x - 1, 51 + d)), "linen", **_bare) for i, (x, d) in enumerate(((40, 7), (54, 3), (68, 0), (112, 0), (126, 3), (140, 7)))}
    return {FULLING: dict(
        seed=1601,
        rooms={"The Soaking Step": room(lobes((30, 153, 18, 12)), "flags", edge=_LINES), "The Long Troughs": room(rect(58, 126, 128, 152, 3), "flags", edge=_LINES), "_trough_a": room(rect(66, 131, 120, 134, 1), "suds", **_bare), "_trough_b": room(rect(66, 144, 120, 147, 1), "suds", **_bare),
               "The Beating Floor": room(lobes((150, 102, 24, 18)), "boards", edge=_LINES), "_drum": room(lobes((150, 102, 16, 11)), "flags", **_bare), "_block": room(lobes((150, 102, 8, 5)), "linen", **_bare),
               "The Drying Loft": room(poly((26, 116), (46, 106), (58, 114), (54, 124), (34, 130), (24, 126)), "boards", edge=_LINES), "The Tenter Yard": room(poly((66, 76), (92, 70), (112, 78), (110, 96), (86, 104), (64, 94)), "dust", edge=_LINES),
               "The Bleaching Green": room(poly((22, 28), (54, 10), (126, 10), (158, 28), (154, 50), (122, 60), (58, 60), (26, 50)), "dust", edge=_GREEN), "_bolt": room(lobes((90, 36, 13, 10)), "linen", **_bare), "_corner": room(lobes((90, 36, 5, 4)), "every", **_bare), **strips},
        links=[([(30, 158), (30, 168)], 13, "flags"), ([(42, 148), (64, 140)], 13, "flags"), ([(122, 136), (140, 128), (148, 114)], 13, "boards"), ([(132, 96), (118, 90), (104, 88)], 13, "boards"), ([(68, 88), (54, 98), (44, 112)], 9, "boards"), ([(40, 126), (36, 136), (34, 146)], 8, "boards"),
               ([(88, 76), (90, 54)], 13, "dust")],
        pools=[(136, 88, 4, 3, 0), (166, 114, 4, 3, 0)], water=(CC + "chalk", 1.05, CC + "linen", .95), solid_pools=0.7,
        floors={"flags": (CC + "grey_flags", .86), "boards": (CC + "grey_boards", .74), "linen": (CC + "linen", .84), "suds": (CC + "chalk", .95), "dust": (CC + "dust", .72), "every": (CC + "every_color", .8)}, walls={"wall": (CC + "chalk_wall", .5)},
        glows=[("linen", (240, 245, 255), 5.0, .16), ("suds", (220, 235, 255), 4.0, .22), ("dust", (225, 232, 245), 3.0, .12), ("every", (255, 190, 120), 3.0, .18)],
        dressing=[*each(5, ("cc_washing_line", 74, 82), ("cc_washing_line", 88, 80), ("cc_washing_line", 102, 82), ("cc_washing_line", 76, 94), ("cc_washing_line", 92, 96)), *each(7, ("cc_tiered_fountain", 93, 139)), *each(5, ("cc_empty_basin", 62, 139), ("cc_empty_basin", 124, 141), ("cc_empty_basin", 22, 150)),
                  *ring("cs_cutters_rack", 4, 150, 102, 20, 14, (25, 80, 135, 205, 250, 315)), *each(4, ("cs_trunk_stack", 32, 118), ("cs_tarp_crates", 48, 114)), *each(8, ("cc_blossom_tree", 82, 14), ("cc_blossom_tree", 100, 14)), *each(3, ("cc_lupins", 30, 38), ("cc_lupins", 150, 38), ("cc_lupins", 62, 54), ("cc_lupins", 118, 54))],
        chests=[(30, 124), (164, 94), (148, 32)], bosses=[(150, 104, "The Fuller, Who Gets Everything Clean"), (90, 38, "Plain Linen")], final="Plain Linen", bits=[],
    )}


FH, BR, SU = "Fuller's Hand", "Batten, Coming Down", "Soap That Got Up"
TRASH = {FULLING: [(72, 139, (FH, SU, FH, SU)), (106, 139, (SU, FH, SU, BR)), (136, 124, (FH, BR, FH, FH)), (110, 88, (BR, FH, SU, BR)), (78, 88, (FH, FH, SU, SU)), (40, 118, (SU, SU, BR)), (90, 64, (BR, FH, BR, FH, SU))]}
SHADES = {FULLING: 0.04}
