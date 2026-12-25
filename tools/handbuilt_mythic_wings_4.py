"""
Hand-built: the fourth eight mythic wings (docs/mythic_design.md, 24 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE FLAWED STONE (168x164), the Lapidary. It would've been the biggest diamond in the sky. Somebody hit it in the wrong place. It's a cut gem from the side, and it's got a crack in it.
    The Culet    The Pavilion    The Girdle (1 the Apprentice's First Cut)    The Table (2 the Flaw, Which Spread)
RETURN TO SENDER (176x150), the Dead Letter Office. Everybody's got one letter that they wrote and never sent. It's an envelope, and it's sealed.
    The Slot (1 the Man Who Licks the Stamps)    The Front    The Seal (2 the Letter You Didn't Send)    The Stamp
THE ACORN (150x176), the Eldest Sequoia. It fell when the tree was young, and it never got its turn.
    The Stalk    The Cup (1 the Squirrel, Who's Forgotten Where)    The Nut (2 the Tree It Would've Been)
THE OTHER LIGHT (150x182), the Foundations. There's a lighthouse on top of the harbor, and there's one underneath, and it points down.
    The Footing    The Stair (1 the Keeper of the Other Light)    The Lamp Room (2 What It Was a Signal For)    two beams
THE BANNED SHELF (156x172), the Scarlet Library. It's a padlock, and somebody's undone it.
    The Lock (1 the Censor)    The Shackle    The Loose End (2 the Book That Reads You)
THE TIP OF THE TONGUE (150x178), the Oubliette. You had it a minute ago. It's a question mark.
    The Dot    The Pause (1 the One Whose Name You've Lost)    The Hook (2 the Word for It)
THE TOPIARY (176x166), Dire Maul's Capital Gardens. He clipped it every morning for ten thousand years. It's a swan.
    The Body    The Neck (1 the Gardener, Who Kept Clipping)    The Head (2 the Hedge That's Tired of Being a Swan)
THE CRADLE (176x160), Khaz Varun. The giants built this mountain round something that wouldn't settle.
    The Rocker    The One Good Leg (1 the Lullaby, Third Verse)    The Cradle    The Hood (2 What They Were Singing To)
"""
import math

from tools.cave_kit import lobes, poly, rect, room

GEM, POST, ACORN, LAMP = "The Lapidary: The Eleventh Hall", "The Dead Letter Office: The Unsent Room", "The Eldest Sequoia: The Heartwood Hollow", "The Foundations: The Other Light"
SHELF, WORD, SWAN, CRADLE = "Scarlet Monastery: The Sealed Stacks", "The Oubliette: The Unnamed Cells", "Dire Maul: The Overgrown Terrace", "Khaz Varun: The Singers' Hollow"
FLOORS = (GEM, POST, ACORN, LAMP, SHELF, WORD, SWAN, CRADLE)
OUTSIDE = {
    "The Lapidary": ("The Lapidary", (129, 47), (129, 52)),
    "The Dead Letter Office": ("The Dead Letter Office", (66, 14), (66, 19)),
    "The Eldest Sequoia": ("The Eldest's Crown", (65, 6), (65, 11)),
    "The Foundations": ("The Foundations: The Deep Moorings", (155, 34), (155, 39)),
    "Scarlet Monastery: Library": ("Scarlet Monastery: Library", (99, 45), (99, 50)),
    "The Oubliette": ("The Oubliette: The Forgetting", (132, 6), (132, 11)),
    "Dire Maul: The Capital Gardens": ("Dire Maul: The Capital Gardens", (186, 10), (186, 15)),
    "Khaz Varun, the Black Hollow": ("Khaz Varun, the Black Hollow", (92, 4), (92, 9)),
}
SLUG = {GEM: "gem", POST: "post", ACORN: "acorn", LAMP: "lamp", SHELF: "shelf", WORD: "word", SWAN: "swan", CRADLE: "cradle"}
SIZE = {GEM: (180, 150), POST: (160, 164), ACORN: (156, 176), LAMP: (154, 176), SHELF: (164, 160), WORD: (160, 176), SWAN: (170, 172), CRADLE: (176, 164)}
DOOR = {GEM: (24, 149), POST: (80, 163), ACORN: (78, 175), LAMP: (77, 175), SHELF: (140, 159), WORD: (80, 175), SWAN: (85, 171), CRADLE: (88, 163)}
START = {GEM: (24, 141), POST: (80, 155), ACORN: (78, 167), LAMP: (77, 167), SHELF: (140, 151), WORD: (80, 167), SWAN: (85, 163), CRADLE: (88, 155)}
DESC = {
    GEM: "It's the eleventh cutting hall, and there are only supposed to be ten. The saws are still up. There's a stool, and a chisel, and a cup of something that's dried to a ring. There's so much light coming from the room at the end that everything in here's got two shadows.",
    POST: "It smells of glue and old paper. There are pigeonholes up to the ceiling, and they've all got a name on them, and they're all full. Nothing in here's got a stamp. There's a lamp burning in the room at the back, and there's a pen moving, and you know the handwriting.",
    ACORN: "You're inside the tree, right in the middle of it, where it ought to be solid. It's dry, and it's so quiet that you can hear the sap going up. There are small bones on the floor. A long way in there's a patch of green, no wider than a table, with a little light coming off it.",
    LAMP: "The stair goes down for a very long way, and then there's a lighthouse at the bottom. It's got a keeper's room, and it's got an oil store. There's a big lamp turning at the end of it, and it doesn't shine out. It shines straight down through the floor, and then it waits, as if it's giving somebody a chance to answer.",
    SHELF: "There's a chain on every book. They're heavy chains, and they've been bolted to the floor. A few of the books are breathing. There's a desk with a pot of black ink on it, and a lamp, and somebody's been sitting there for so long that there's a hollow in the chair.",
    WORD: "It's the lowest ring of the gaol, and there aren't any numbers on the doors. There's a brass holder on each of them for a card, and all of the cards are blank. You can hear somebody saying something, over and over, and stopping just before the end of it. The shaft goes on down.",
    SWAN: "It was a very fine garden. The box is still square, and the gravel's still raked, and there isn't a leaf on the path. It's only when you look past the pool that you can see the rest of it. It's over the wall, and it's as high as a house, and it's leaning in.",
    CRADLE: "It's a hall for giants, with stone benches down both sides, worn smooth, and there's nobody on them. There's a bank of coals at the far end, as wide as a field. It goes dull, and it goes bright, very slowly, like something breathing. Somebody's singing, and there isn't a mouth to it.",
}
MG, DW, PL, CS, SK, UF, NA = "moonglade/ground/mg_", "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "mulgore/ground/"
DM, FE, CL_ = "dire_maul/ground/dm_", "feralas/ground/fe_", "cold_lands/ground/cl_"
_bare = dict(edge=[], bits=[])


def _arc(cx, cy, rx, ry, a, b, n=24):
    """Points along an ellipse from a to b degrees (0 is east, 90 is south)."""
    return [(round(cx + rx * math.cos(math.radians(a + (b - a) * i / n))), round(cy + ry * math.sin(math.radians(a + (b - a) * i / n)))) for i in range(n + 1)]


def _line(name, pts, w, floor):
    """A line drawn on a floor that's there already: one bare strip for each length of it."""
    out = {}
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
        d = math.hypot(x1 - x0, y1 - y0)
        a, b = -(y1 - y0) / d * w / 2, (x1 - x0) / d * w / 2
        out[f"_{name}{i}"] = room(poly((x0 + a, y0 + b), (x1 + a, y1 + b), (x1 - a, y1 - b), (x0 - a, y0 - b)), floor, **_bare)
    return out


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE FLAWED STONE
    ge = [("cs_crystal_burst", 4), ("ud_crystal_cyan", 4), ("ud_crystal_cyan", 4)]
    P[GEM] = dict(
        seed=1741,
        rooms={"The Bricked Arch": room(rect(12, 128, 36, 142, 2), "stone", edge=[]), "The Saw Floor": room(rect(12, 58, 84, 90, 3), "stone", edge=[]), "The Polishing Room": room(rect(22, 18, 58, 38, 3), "tile", edge=[]), "The Wash Pit": room(lobes((92, 122, 18, 12)), "stone", edge=[]), "The Great Stone": room(poly((108, 34), (140, 18), (166, 40), (168, 84), (144, 106), (114, 92)), "crystal", edge=[]), "_heart": room(poly((126, 48), (142, 40), (154, 58), (150, 80), (132, 84)), "light", **_bare)},
        links=[([(24, 134), (24, 144)], 13, "stone"), ([(24, 132), (24, 84)], 11, "stone"), ([(40, 64), (40, 34)], 9, "stone"), ([(54, 28), (84, 26), (116, 42)], 9, "tile"), ([(78, 74), (118, 68)], 13, "stone"), ([(66, 84), (78, 104), (84, 116)], 9, "stone"), ([(104, 118), (122, 108), (128, 94)], 9, "stone")],
        pools=[(92, 122, 9, 5, 0)], water=(CS + "cyan_pool", .7, CS + "cyan_pool", .5), solid_pools=0.8,
        floors={"stone": (CS + "marble_grid", .5), "tile": (CS + "glazed_tiles", .5), "crystal": (CS + "star_tiles", .6), "light": (CL_ + "river_ice", .78)}, walls={"wall": (SK + "sk_storm_rock", .34)}, glows=[("light", (200, 230, 255), 6.0, .24), ("crystal", (170, 200, 255), 2.4, .14)],
        bosses=[(24, 108, "The Apprentice's Work"), (138, 62, "The Flaw in the Great Stone")], final="The Flaw in the Great Stone",
        dressing=[*each(4, ("ip_desk", 30, 64), ("ip_desk", 52, 64), ("sk_giant_gear", 70, 62), ("sk_giant_gear", 18, 84), ("cs_crystal_lantern", 28, 22), ("cs_crystal_lantern", 52, 22), ("ab_chain_coil", 60, 86)), *each(5, ("cs_root_crystal", 116, 44), ("cs_root_crystal", 160, 48), ("cs_root_crystal", 154, 92)), *each(3, ("bbc_rubble", 32, 132), ("crate_stack", 104, 126))], bits=[], chests=[(28, 34), (82, 130), (158, 78)],
    )
    # ============================================================================================ RETURN TO SENDER
    po = [("ip_desk", 3), ("ip_crates", 3), ("ip_bookcase", 4)]
    P[POST] = dict(
        seed=1742,
        rooms={"The Locked Pigeonhole": room(rect(68, 142, 92, 156, 2), "wood", edge=[]), "The Sorting Floor": room(rect(24, 92, 136, 118, 3), "wood", edge=[]), "The Censor's Office": room(rect(14, 52, 44, 74, 2), "rug", edge=[]), "The Strong Room": room(rect(116, 52, 146, 74, 2), "wood", edge=[]), "The Unsent Room": room(rect(58, 14, 102, 60, 3), "paper", edge=[]), "_ink": room(lobes((80, 34, 14, 12)), "ink", **_bare)},
        links=[([(80, 148), (80, 158)], 13, "wood"), ([(80, 146), (80, 112)], 11, "wood"), ([(30, 98), (29, 68)], 9, "wood"), ([(130, 98), (131, 68)], 9, "wood"), ([(80, 98), (80, 52)], 13, "wood"), ([(40, 60), (64, 48)], 7, "wood")],
        pools=[], floors={"wood": (CS + "library_wood", .56), "rug": (PL + "cathedral_runner", .48), "paper": (CS + "library_wood", .74), "ink": (DW + "black_glass", .62)}, walls={"wall": (DW + "rock_wall", .36)}, glows=[("ink", (150, 170, 255), 3.0, .16), ("paper", (255, 225, 170), 1.8, .1)],
        bosses=[(80, 130, "The Night Sorter"), (80, 34, "The Letter You Didn't Send")], final="The Letter You Didn't Send",
        dressing=[*grid("ip_bookcase", 4, (30, 42, 54, 106, 118, 130), (95,)), *grid("ip_desk", 3, (36, 56, 104, 124), (110,)), *each(4, ("ip_bookcase", 62, 17), ("ip_bookcase", 72, 17), ("ip_bookcase", 88, 17), ("ip_bookcase", 98, 17), ("ip_desk", 24, 56), ("cs_scroll_crate", 122, 56), ("cs_scroll_crate", 138, 56), ("cs_scroll_crate", 138, 68)), *each(4, ("ip_candelabra", 64, 54), ("ip_candelabra", 96, 54), ("ip_candelabra", 38, 56))], bits=[], chests=[(20, 70), (126, 68), (96, 28)],
    )
    # ============================================================================================ THE ACORN
    ac = [("wt_root_arch", 6), ("fe_reeds", 3), ("ps_bog_oak_stump", 4)]
    P[ACORN] = dict(
        seed=1743,
        rooms={"The Knothole": room(lobes((78, 160, 9, 9)), "wood", edge=[]), "The Hoard": room(lobes((40, 118, 15, 12), (30, 106, 10, 10)), "leaf", edge=[]), "The Bored Gallery": room(lobes((122, 112, 14, 12), (130, 98, 10, 10)), "wood", edge=[]), "The Heartwood": room(lobes((78, 52, 40, 32), (52, 66, 14, 12), (104, 64, 14, 12)), "moss", edge=[]), "_soil": room(lobes((78, 50, 20, 14)), "soil", **_bare), "_light": room(lobes((78, 50, 7, 5)), "light", **_bare)},
        links=[([(78, 160), (78, 170)], 11, "wood"), ([(78, 158), (74, 140), (80, 124), (76, 104), (78, 80)], 11, "wood"), ([(74, 128), (48, 120)], 9, "wood"), ([(82, 122), (112, 114)], 9, "wood"), ([(28, 100), (34, 80), (48, 68)], 7, "wood"), ([(130, 92), (124, 76), (108, 66)], 7, "wood")],
        pools=[], floors={"wood": (CS + "library_wood", .6), "leaf": (FE + "leaf_litter", .8), "moss": (FE + "moss", .72), "soil": (FE + "loam_roots", .8), "light": (FE + "dream_flowers", 1.0)}, walls={"wall": (FE + "redwood_duff", .4)}, glows=[("light", (230, 255, 180), 7.0, .4), ("moss", (180, 230, 160), 1.6, .06)],
        bosses=[(75, 142, "The Hollow's Owl"), (78, 48, "The Tree It Would've Been")], final="The Tree It Would've Been",
        dressing=[*each(5, ("cs_root_arch", 56, 38), ("cs_root_arch", 102, 38), ("cs_root_knot", 48, 58), ("cs_root_knot", 110, 58)), *each(4, ("cs_bird_nest", 28, 104), ("fe_shelf_stump", 128, 108), ("cs_gnawed_root", 118, 118), ("cs_gnawed_root", 132, 96), ("fe_shelf_stump", 44, 124)), *each(3, ("fe_bone_pile", 38, 114), ("ip_crates", 124, 100))], bits=[], chests=[(28, 112), (134, 102), (104, 48)],
    )
    # ============================================================================================ THE OTHER LIGHT
    li = [("ps_bog_lantern_post", 5), ("stv_barrel_stack", 3), ("stv_anchor", 4)]
    P[LAMP] = dict(
        seed=1744,
        rooms={"The Footing": room(rect(65, 152, 89, 168, 2), "stone", edge=[]), "The Keeper's Rooms": room(rect(18, 106, 46, 130, 2), "wood", edge=[]), "The Oil Store": room(rect(108, 106, 136, 130, 2), "wood", edge=[]), "The Winding Gallery": room(lobes((77, 104, 22, 16)), "stone", edge=[]), "_well": room(lobes((77, 104, 10, 7)), "wet", **_bare), "The Lamp Room": room(poly((48, 30), (62, 16), (92, 16), (106, 30), (106, 52), (92, 66), (62, 66), (48, 52)), "stone", edge=[]), "_lens": room(lobes((77, 41, 16, 13)), "glass", **_bare)},
        links=[([(77, 160), (77, 170)], 13, "stone"), ([(77, 158), (77, 116)], 11, "stone"), ([(60, 108), (40, 116)], 9, "stone"), ([(94, 108), (114, 116)], 9, "stone"), ([(77, 92), (77, 58)], 13, "stone")],
        pools=[], floors={"stone": (CS + "marble_grid", .46), "wood": (CS + "library_wood", .5), "wet": (DW + "black_pond", .6), "glass": (CL_ + "river_ice", .74)}, walls={"wall": (DW + "rock_wall", .28)}, glows=[("glass", (230, 245, 255), 9.0, .3)],
        bosses=[(77, 140, "The Keeper of the Other Light"), (77, 42, "What It Was a Signal For")], final="What It Was a Signal For",
        dressing=[*each(4, ("ip_barrel_stack", 114, 110), ("ip_barrel_stack", 128, 110), ("ip_barrel_stack", 130, 124), ("md_bed_left", 24, 110), ("ip_desk", 38, 110), ("cs_valve_wheel", 60, 96), ("ab_chain_coil", 94, 96), ("stv_anchor", 58, 24), ("ab_chain_coil", 96, 24)), *each(3, ("stv_dock_lantern", 70, 156), ("stv_dock_lantern", 84, 156), ("ip_trunk", 24, 126))], bits=[], chests=[(40, 126), (114, 126), (98, 56)],
    )
    # ============================================================================================ THE BANNED SHELF
    bk = [("ip_bookcase", 4), ("ip_bookcase", 4), ("ab_chain_coil", 4)]
    P[SHELF] = dict(
        seed=1745,
        rooms={"The Iron Gate": room(rect(128, 138, 152, 152, 2), "stone", edge=[]), "The Chained Aisle": room(rect(126, 34, 150, 116, 2), "wood", edge=[]), "The Middle Aisle": room(rect(88, 34, 110, 116, 2), "wood", edge=[]), "The Reading Room": room(rect(46, 96, 72, 118, 2), "rug", edge=[]), "The Last Lectern": room(lobes((42, 48, 28, 24)), "rug", edge=[]), "_circle": room(lobes((42, 48, 13, 10)), "stone", **_bare)},
        links=[([(140, 144), (140, 154)], 13, "stone"), ([(140, 142), (138, 110)], 11, "stone"), ([(130, 40), (104, 40)], 9, "wood"), ([(94, 106), (66, 106)], 9, "wood"), ([(94, 62), (62, 52)], 13, "wood"), ([(54, 100), (48, 68)], 9, "rug")],
        pools=[], floors={"stone": (CS + "marble_grid", .46), "wood": (CS + "library_wood", .5), "rug": (PL + "cathedral_runner", .55)}, walls={"wall": (DW + "rock_wall", .32)}, glows=[("rug", (255, 170, 120), 2.2, .12)],
        bosses=[(139, 126, "The Censor"), (42, 48, "The Book That Reads You")], final="The Book That Reads You",
        dressing=[*grid("ip_bookcase", 4, (129, 147), (46, 60, 74, 88, 102)), *grid("ip_bookcase", 4, (91, 107), (76, 90)), *each(4, ("ip_desk", 52, 100), ("ip_desk", 64, 112), ("ab_lectern", 42, 34), ("bbc_candelabra", 24, 40), ("bbc_candelabra", 60, 38), ("bbc_candelabra", 24, 58), ("ab_chain_coil", 132, 148)), *each(4, ("cs_floating_books", 30, 62), ("cs_floating_books", 54, 60))], bits=[], chests=[(144, 40), (50, 114), (22, 48)],
    )
    # ============================================================================================ THE TIP OF THE TONGUE
    wo = [("ip_chair", 3), ("ip_coat_rack", 4), ("ip_globe", 3), ("ip_music_box", 2)]
    P[WORD] = dict(
        seed=1746,
        rooms={"The Turnkey's Lodge": room(rect(66, 152, 94, 168, 3), "stone", edge=[]), "The Shaft Walk": room(lobes((80, 84, 42, 36)), "stone", edge=[]), "_shaft": room(lobes((80, 84, 25, 20)), "dark", **_bare), **{f"_c{i}": room(rect(x - 6, y - 5, x + 6, y + 5, 2), "cell", **_bare) for i, (x, y) in enumerate(((22, 106), (18, 84), (22, 62), (138, 106), (142, 84), (138, 62)))}, "The Name Room": room(rect(52, 14, 108, 36, 4), "paper", edge=[])},
        links=[([(80, 160), (80, 170)], 13, "stone"), ([(80, 156), (80, 118)], 11, "stone"), *[([(x, y), (80 + (28 if x > 80 else -28), 84 + (y - 84) * .5)], 7, "cell") for x, y in ((22, 106), (18, 84), (22, 62), (138, 106), (142, 84), (138, 62))], ([(80, 54), (80, 28)], 13, "paper")],
        pools=[(80, 84, 21, 16, 0)], water=(DW + "black_glass", .3, DW + "black_glass", .2), solid_pools=1.0,
        floors={"stone": (CS + "marble_grid", .5), "dark": (DW + "black_rock", .5), "cell": (DW + "black_rock", .95), "paper": (CS + "library_wood", .6)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("paper", (255, 220, 160), 2.2, .14), ("dark", (120, 130, 200), 2.0, .12)],
        bosses=[(80, 136, "The One Whose Name They Took"), (80, 26, "What Kept the Names")], final="What Kept the Names",
        dressing=[*grid("ip_bookcase", 4, (56, 66, 94, 104), (17,)), *each(4, ("uc_cage_cell", 18, 104), ("uc_cage_cell", 14, 82), ("uc_cage_cell", 18, 60), ("uc_cage_cell", 142, 104), ("uc_cage_cell", 146, 82), ("uc_cage_cell", 142, 60)), *each(3, ("ip_desk", 72, 156), ("ab_chain_coil", 56, 110), ("ab_chain_coil", 104, 58), ("ip_desk", 60, 32), ("cs_scroll_crate", 100, 32))], bits=[], chests=[(24, 86), (136, 84), (102, 22)],
    )
    # ============================================================================================ THE TOPIARY
    he = [("mg_flower_hedge", 3), ("dh_hedge", 3), ("mg_flower_hedge", 3)]
    P[SWAN] = dict(
        seed=1747,
        rooms={"The Gate Walk": room(rect(70, 150, 100, 164, 3), "path", edge=[]), "The Box Garden": room(rect(56, 100, 114, 130, 4), "lawn", edge=[]), "The West Border": room(poly((14, 92), (40, 86), (46, 128), (20, 134)), "flower", edge=[]), "The Potting Yard": room(rect(128, 98, 152, 128, 3), "path", edge=[]), "The Long Pool": room(rect(62, 60, 108, 84, 3), "path", edge=[]), "The Wild End": room(lobes((85, 28, 36, 19), (56, 34, 14, 12), (116, 34, 14, 12)), "lawn", edge=[]), "_heart": room(lobes((85, 28, 15, 9)), "flower", **_bare)},
        links=[([(85, 156), (85, 166)], 13, "path"), ([(85, 154), (85, 124)], 13, "path"), ([(38, 112), (62, 114)], 9, "path"), ([(108, 114), (132, 114)], 9, "path"), ([(68, 104), (68, 80)], 9, "path"), ([(102, 104), (102, 80)], 9, "path"), ([(66, 66), (68, 44)], 9, "lawn"), ([(104, 66), (102, 44)], 9, "lawn")],
        pools=[(85, 72, 13, 6, 0)], water=(DW + "black_pond", .5, DW + "black_pond", .4), solid_pools=0.8,
        floors={"lawn": (FE + "lush_grass", .85), "path": (PL + "sorrow_gravel", .95), "flower": (FE + "dream_flowers", .85)}, walls={"wall": (FE + "fern_floor", .42)}, glows=[("flower", (240, 255, 190), 3.0, .12)],
        bosses=[(85, 141, "The Gardener, Who Kept Clipping"), (85, 30, "What the Garden Wanted to Be")], final="What the Garden Wanted to Be",
        dressing=[*each(3, *[("dh_hedge", x, y) for x, y in ((62, 106), (74, 106), (96, 106), (108, 106), (62, 124), (74, 124), (96, 124), (108, 124))]), *each(4, ("ip_statue", 74, 153), ("ip_statue", 96, 153), ("ip_statue", 56, 28), ("cs_overturned_cart", 142, 104)), *each(5, ("dm_column_w", 65, 64), ("dm_column_w", 105, 64)), *each(3, ("ip_crates", 146, 122))], bits=[], chests=[(26, 122), (146, 112), (116, 38)],
    )
    # ============================================================================================ THE CRADLE
    cr = [("orc_brazier", 4), ("ip_crates", 3), ("dw_bone_heap", 3)]
    P[CRADLE] = dict(
        seed=1748,
        rooms={"The Giants' Door": room(rect(74, 140, 102, 156, 3), "stone", edge=[]), "The Choir Stalls": room(rect(56, 92, 120, 116, 3), "stone", edge=[]), "The West Bench": room(poly((14, 60), (30, 54), (40, 104), (22, 110)), "stone", edge=[]), "The East Bench": room(rect(140, 74, 162, 112, 2), "stone", edge=[]), "The Banked Fire": room(lobes((88, 46, 42, 27)), "ash", edge=[]), "_bed": room(lobes((88, 44, 25, 15)), "ember", **_bare)},
        links=[([(88, 148), (88, 158)], 13, "stone"), ([(88, 146), (88, 110)], 13, "stone"), ([(62, 104), (34, 98)], 9, "stone"), ([(114, 104), (142, 98)], 9, "stone"), ([(24, 60), (36, 46), (54, 46)], 9, "ash"), ([(150, 80), (150, 56), (124, 48)], 9, "ash"), ([(88, 98), (88, 64)], 13, "ash")],
        pools=[], water=(UF + "molten_crust", 1.0, UF + "hot_iron", .9), solid_pools=True,
        floors={"stone": (DW + "black_rock", 1.1), "ash": (DW + "black_rock", .75), "ember": (UF + "molten_crust", .5)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("ember", (255, 130, 60), 6.0, .36), ("ash", (255, 170, 110), 1.6, .08)],
        bosses=[(88, 128, "The Last of the Singing"), (88, 48, "What They Were Singing To")], final="What They Were Singing To",
        dressing=[*each(6, ("sm_stone_column", 64, 96), ("sm_stone_column", 112, 96), ("sm_stone_column", 64, 112), ("sm_stone_column", 112, 112)), *each(4, ("orc_brazier", 78, 144), ("orc_brazier", 98, 144), ("uc_bench", 24, 72), ("uc_bench", 28, 90), ("uc_bench", 156, 84), ("uc_bench", 156, 102), ("ab_chain_coil", 58, 36), ("ab_chain_coil", 118, 36)), *each(5, ("ab_knight_statue", 88, 24))], bits=[], chests=[(20, 64), (144, 106), (118, 52)],
    )
    return P


LS, FC, GD = "Shard of the Great Stone", "Reflection of Somebody Else", "Grinding-Dust Elemental"
PS, SO, IB = "Flock of Envelopes", "Words in Ink", "Sealed Parcel"
NT, WV, LF = "Blind Seedling", "Heartrot Grub", "Golden Sapling"
FA, DO, MO = "Lantern-Fish From Below", "Drowned Oilman", "Pale Deep Moth"
CB, PG, FN = "Chained Book", "Torn-Out Pages", "Voice of the Index"
WD, TH, SM = "Struck-Out Name", "Records Engine", "Prisoner Nobody Remembers"
CY, SH_, TW = "Unclipped Topiary", "Gardener's Construct", "Whipping Briar"
NU, RT, CO = "Singer of the First House", "Hollow Sentinel", "Restless Coal"
TRASH = {
    GEM: [(24, 134, (LS, FC, LS, GD)), (32, 74, (FC, LS, GD, FC)), (62, 74, (GD, LS, FC, LS)), (40, 28, (FC, FC, LS, GD)), (92, 122, (LS, GD, FC, GD)), (96, 72, (GD, FC, GD, LS)), (122, 98, (LS, FC, GD, LS, FC))],
    POST: [(80, 148, (PS, SO, PS, IB)), (48, 104, (SO, PS, IB, SO)), (110, 104, (IB, PS, SO, PS)), (28, 62, (SO, SO, PS, IB)), (130, 62, (PS, IB, SO, IB)), (80, 76, (IB, SO, IB, PS)), (66, 44, (PS, SO, IB, PS, SO))],
    ACORN: [(78, 162, (WV, LF, WV, NT)), (76, 118, (LF, WV, NT, WV)), (38, 114, (NT, WV, LF, WV)), (122, 108, (WV, WV, LF, NT)), (78, 92, (LF, NT, LF, WV)), (54, 64, (NT, LF, WV, LF)), (104, 60, (LF, WV, NT, WV, LF))],
    LAMP: [(77, 160, (DO, FA, DO, MO)), (34, 116, (FA, DO, MO, FA)), (120, 116, (MO, DO, FA, DO)), (77, 122, (FA, FA, DO, MO)), (64, 100, (DO, MO, FA, MO)), (77, 78, (MO, FA, MO, DO)), (60, 56, (DO, FA, MO, DO, FA))],
    SHELF: [(140, 144, (CB, PG, CB, FN)), (138, 92, (PG, CB, FN, PG)), (138, 56, (FN, CB, PG, CB)), (99, 50, (PG, PG, CB, FN)), (99, 96, (CB, FN, PG, FN)), (60, 106, (FN, PG, FN, CB)), (74, 58, (CB, PG, FN, CB, PG))],
    WORD: [(80, 162, (SM, WD, SM, TH)), (80, 116, (WD, SM, TH, WD)), (46, 100, (TH, SM, WD, SM)), (114, 100, (SM, SM, WD, TH)), (44, 70, (WD, TH, WD, SM)), (116, 70, (TH, WD, SM, WD)), (80, 46, (WD, SM, TH, SM, WD))],
    SWAN: [(85, 158, (TW, SH_, TW, CY)), (85, 116, (CY, TW, SH_, TW)), (32, 108, (SH_, SH_, TW, CY)), (140, 114, (CY, SH_, TW, SH_)), (68, 88, (TW, TW, CY, SH_)), (102, 88, (SH_, CY, SH_, TW)), (58, 38, (CY, CY, SH_, TW, TW))],
    CRADLE: [(88, 148, (NU, CO, NU, RT)), (74, 104, (CO, NU, RT, CO)), (104, 104, (RT, NU, CO, NU)), (28, 84, (CO, CO, NU, RT)), (148, 84, (NU, RT, CO, RT)), (88, 80, (RT, CO, RT, NU)), (60, 44, (NU, CO, RT, NU, CO))],
}
SHADES = {GEM: .06, POST: .1, ACORN: .14, LAMP: .16, SHELF: .2, WORD: .14, SWAN: .06, CRADLE: .2}
