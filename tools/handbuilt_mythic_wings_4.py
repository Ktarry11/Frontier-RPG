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

GEM, POST, ACORN, LAMP = "The Lapidary: The Flawed Stone", "The Dead Letter Office: Return to Sender", "The Eldest Sequoia: The Heartwood Hollow", "The Foundations: The Other Light"
SHELF, WORD, SWAN, CRADLE = "Scarlet Monastery: The Banned Shelf", "The Oubliette: The Unnamed Cells", "Dire Maul: The Overgrown Terrace", "Khaz Varun: The Cradle"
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
SIZE = {GEM: (168, 164), POST: (176, 150), ACORN: (156, 176), LAMP: (150, 182), SHELF: (156, 172), WORD: (160, 176), SWAN: (170, 172), CRADLE: (176, 160)}
DOOR = {GEM: (84, 163), POST: (88, 149), ACORN: (78, 175), LAMP: (75, 181), SHELF: (78, 171), WORD: (80, 175), SWAN: (85, 171), CRADLE: (88, 159)}
START = {GEM: (84, 155), POST: (88, 141), ACORN: (78, 167), LAMP: (75, 173), SHELF: (78, 163), WORD: (80, 167), SWAN: (85, 163), CRADLE: (88, 151)}
DESC = {
    GEM: "It's so bright that you've got to look at your feet. There's one of you in every wall, and they've all got their hands up as well. About halfway up there's a line, no thicker than a hair, and none of them are standing near it.",
    POST: "It smells of glue and warm paper. There's writing all along the wall, as tall as a house, and you know the handwriting, because it's yours.",
    ACORN: "You're inside the tree, right in the middle of it, where it ought to be solid. It's dry, and it's so quiet that you can hear the sap going up. There are small bones on the floor. A long way in there's a patch of green, no wider than a table, with a little light coming off it.",
    LAMP: "The stairs go the wrong way. You climb them, and you get lower down. There's a big lamp turning at the end of it, and when it comes round it shines straight down into the rock, and then it waits, as if it's giving somebody a chance to answer.",
    SHELF: "There's a chain on every book. A few of them are breathing. The nearest one opens by itself, about an inch, and says, 'Oh, thank goodness. Have you read me?'",
    WORD: "It's the lowest ring of the gaol, and there aren't any numbers on the doors. There's a brass holder on each of them for a card, and all of the cards are blank. You can hear somebody saying something, over and over, and stopping just before the end of it. The shaft goes on down.",
    SWAN: "It was a very fine garden. The box is still square, and the gravel's still raked, and there isn't a leaf on the path. It's only when you look past the pool that you can see the rest of it. It's over the wall, and it's as high as a house, and it's leaning in.",
    CRADLE: "It creaks, and it goes a little way over, and it comes a little way back, and the whole mountain goes with it. Somebody's humming, a long way down, and they've lost their place, and they've gone back to the beginning.",
}
MG, DW, PL, CS, SK, UF, NA = "moonglade/ground/mg_", "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "mulgore/ground/"
DM, FE = "dire_maul/ground/dm_", "feralas/ground/fe_"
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
        rooms={
            "The Culet": room(poly((76, 132), (92, 132), (92, 160), (76, 160)), "facet", edge=ge), "The Pavilion": room(poly((16, 72), (152, 72), (92, 142), (76, 142)), "facet", edge=ge),
            "The Table": room(poly((44, 8), (124, 8), (156, 50), (12, 50)), "facet", edge=ge),
            "_f1": room(poly((58, 72), (110, 72), (84, 118)), "clear", **_bare), "_f2": room(poly((50, 12), (118, 12), (110, 46), (58, 46)), "clear", **_bare), "_c1": room(lobes((12, 100, 7, 6)), "facet", **_bare), "_c2": room(lobes((156, 100, 7, 6)), "facet", **_bare),
            **_line("crack", [(92, 134), (86, 118), (96, 102), (82, 90), (89, 74), (80, 61), (88, 46), (74, 30), (82, 12)], 3, "crack"),
        },
        links=[([(84, 78), (84, 44)], 13, "facet"), ([(40, 88), (14, 99)], 5, "facet"), ([(128, 88), (154, 99)], 5, "facet")],
        pools=[], floors={"facet": (CS + "blue_silver_paving", .82), "clear": ("lowsky/glow_ground", .92), "crack": (DW + "black_rock", .7)}, walls={"wall": (CS + "wall_study_blue", .5)}, glows=[("clear", (190, 225, 255), 5.0, .34)],
        bosses=[(84, 61, "The Apprentice's First Cut"), (84, 26, "The Flaw, Which Spread")], final="The Flaw, Which Spread",
        dressing=[*each(5, ("cs_lens_telescope", 34, 38), ("cs_broken_lens", 134, 38)), *each(4, ("cs_crystal_lantern", 52, 80), ("cs_crystal_lantern", 116, 80), ("cs_crystal_lantern", 64, 100), ("cs_crystal_lantern", 104, 100))], bits=[], chests=[(12, 100), (156, 100), (26, 46)],
    )
    # ============================================================================================ RETURN TO SENDER
    po = [("ip_desk", 3), ("ip_crates", 3), ("ip_bookcase", 4)]
    P[POST] = dict(
        seed=1742,
        rooms={
            "The Slot": room(rect(74, 122, 102, 146, 3), "card", edge=po), "The Front": room(rect(10, 20, 166, 112, 3), "paper", edge=po), "The Stamp": room(rect(136, 26, 160, 52, 2), "stamp", **_bare),
            **_line("foldl", [(12, 22), (88, 72), (164, 22)], 2.4, "fold"), **_line("foldb", [(12, 110), (66, 62)], 2.4, "fold"), **_line("foldc", [(164, 110), (110, 62)], 2.4, "fold"),
            "The Seal": room(lobes((88, 62, 19, 16)), "wax", **_bare), "_seal": room(lobes((88, 62, 10, 8)), "stamp", **_bare),
        },
        links=[([(88, 128), (88, 108)], 13, "card")],
        pools=[], floors={"card": (CS + "cellar_flags", .74), "paper": (CS + "marble_grid", .56), "fold": (CS + "library_wood", .62), "wax": (PL + "cathedral_runner", .82), "stamp": (DM + "carpet_w", .8)}, walls={"wall": (CS + "library_wood", .34)}, glows=[("wax", (255, 170, 140), 3.0, .2)],
        bosses=[(88, 118, "The Man Who Licks the Stamps"), (88, 60, "The Letter You Didn't Send")], final="The Letter You Didn't Send",
        dressing=[*each(4, ("ip_desk", 30, 40), ("ip_desk", 30, 60), ("ip_desk", 30, 80), ("ip_desk", 140, 80), ("ip_desk", 140, 96), ("ip_candelabra", 66, 44), ("ip_candelabra", 110, 44), ("ip_candelabra", 66, 82), ("ip_candelabra", 110, 82)), *each(3, ("ip_crates", 48, 98), ("ip_crates", 126, 100))], bits=[], chests=[(154, 32), (18, 104), (158, 104)],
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
        rooms={
            "The Footing": room(rect(40, 144, 110, 176, 4), "flag", edge=li), "The Stair": room(poly((50, 134), (100, 134), (90, 78), (60, 78)), "band", edge=li), "The Gallery": room(rect(42, 58, 108, 70, 3), "flag", edge=[("stv_ships_bell", 4)]),
            "The Lamp Room": room(lobes((75, 34, 26, 22)), "lamp", edge=[("cs_crystal_lantern", 4), ("cs_broken_lens", 4)]), "_b1": room(poly((52, 126), (98, 126), (96, 114), (54, 114)), "red", **_bare), "_b2": room(poly((56, 102), (94, 102), (92, 90), (58, 90)), "red", **_bare),
            "The West Beam": room(poly((52, 28), (52, 40), (6, 60), (6, 8)), "beam", **_bare), "The East Beam": room(poly((98, 28), (98, 40), (144, 60), (144, 8)), "beam", **_bare),
        },
        links=[([(75, 150), (75, 130)], 13, "flag"), ([(75, 84), (75, 64)], 20, "flag"), ([(75, 64), (75, 48)], 13, "flag"), ([(56, 34), (44, 34)], 11, "beam"), ([(94, 34), (106, 34)], 11, "beam")],
        pools=[], floors={"flag": (CS + "cellar_flags", .7), "band": (CS + "marble_grid", .52), "red": (PL + "cathedral_runner", .74), "lamp": (CS + "blue_silver_paving", .9), "beam": ("lowsky/glow_ground", .82)}, walls={"wall": (DW + "rock_wall", .42)}, glows=[("beam", (230, 240, 255), 5.0, .34), ("lamp", (255, 236, 190), 4.0, .3)],
        bosses=[(75, 139, "The Keeper of the Other Light"), (75, 32, "What It Was a Signal For")], final="What It Was a Signal For",
        dressing=[*each(3, ("ip_crates", 50, 166), ("ip_crates", 100, 166)), *each(5, ("dh_wrecked_skiff", 18, 34), ("stv_boat_wreck", 130, 34))], bits=[], chests=[(10, 20), (140, 20), (46, 170)],
    )
    # ============================================================================================ THE BANNED SHELF
    bk = [("ip_bookcase", 4), ("ip_bookcase", 4), ("ab_chain_coil", 4)]
    P[SHELF] = dict(
        seed=1745,
        rooms={
            "The Way In": room(rect(66, 152, 90, 168, 3), "wood", edge=[("ip_bookcase", 4)]), "The Lock": room(rect(14, 82, 142, 144, 8), "iron", edge=bk), "_plate": room(rect(46, 92, 110, 134, 5), "brass", **_bare),
            "The Loose End": room(lobes((128, 48, 19, 16)), "red", edge=[("ip_bookcase", 4), ("ip_candelabra", 4)]),
        },
        links=[([(78, 158), (78, 138)], 13, "wood"), ([(38, 92), (38, 46)] + _arc(78, 44, 40, 30, 180, 330, 18), 15, "iron"), ([(38, 86), (38, 46)] + _arc(78, 44, 40, 30, 180, 340, 18), 5, "red")],
        pools=[(78, 108, 7, 6, 0), (78, 120, 3, 7, 0)], water=(DW + "stopped_water", .3, DW + "stopped_water", .2), solid_pools=0.8,
        floors={"wood": (CS + "library_wood", .8), "iron": (SK + "ab_iron_plates", .85), "brass": (CS + "marble_grid", .42), "red": (PL + "cathedral_runner", .8)}, walls={"wall": (CS + "library_wood", .3)}, glows=[("red", (255, 180, 130), 3.0, .22), ("brass", (255, 214, 140), 3.0, .12)],
        bosses=[(38, 72, "The Censor"), (128, 48, "The Book That Reads You")], final="The Book That Reads You",
        dressing=[*each(4, *[("ip_bookcase", x, y) for x in (26, 34, 122, 130) for y in (100, 126)]), *each(4, ("ip_candelabra", 54, 98), ("ip_candelabra", 102, 98), ("ip_candelabra", 54, 130), ("ip_candelabra", 102, 130))], bits=[], chests=[(20, 138), (136, 138), (136, 90)],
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
        rooms={
            "The Doorstep": room(rect(76, 138, 100, 156, 3), "iron", edge=cr), "The Cradle": room(poly((14, 52), (150, 52), (138, 104), (32, 104)), "blanket", edge=cr), "The Hood": room(poly((104, 60), (106, 22), (126, 8), (152, 10), (168, 28), (164, 60), (150, 66)), "iron", edge=[("orc_brazier", 4)]),
            "_quilt": room(rect(36, 62, 96, 94, 4), "quilt", **_bare), "The Broken Leg": room(lobes((142, 116, 8, 7)), "iron", **_bare), "_fire": room(lobes((136, 36, 17, 13)), "fire", **_bare),
        },
        links=[(_arc(88, 96, 78, 46, 165, 15, 26), 13, "iron"), ([(36, 126), (44, 98)], 13, "iron"), ([(140, 126), (142, 116)], 9, "iron")],
        pools=[], floors={"iron": (SK + "ab_iron_plates", .8), "blanket": (DW + "aged_dust", .8), "quilt": (DM + "carpet_w", .85), "fire": (NA + "mu_pyre_ash", .95)}, walls={"wall": (DW + "rock_wall", .42)}, glows=[("fire", (255, 150, 70), 6.0, .4)],
        bosses=[(39, 114, "The Lullaby, Third Verse"), (136, 38, "What They Were Singing To")], final="What They Were Singing To",
        dressing=[*each(4, ("orc_brazier", 28, 62), ("orc_brazier", 104, 96)), *each(3, ("dw_bone_heap", 60, 56), ("ip_crates", 84, 98))], bits=[], chests=[(142, 116), (24, 58), (12, 110)],
    )
    return P


LS, FC, GD = "Left Over From the Cut", "Reflection of Somebody Else", "Grinding Dust"
PS, SO, IB = "Postage Stamp, Peeling", "Sorry, in Ink", "Blot With Your Initials"
NT, WV, LF = "Blind Seedling", "Heartrot Grub", "Golden Sapling"
FA, DO, MO = "Fish That Came to Look", "Drowned Oilman", "Moth From Further Down"
CB, PG, FN = "Chained Book", "Page They Tore Out", "Finger of the Index"
WD, TH, SM = "Struck-Out Name", "Records Engine", "Prisoner Nobody Remembers"
CY, SH_, TW = "Unclipped Topiary", "Gardener's Construct", "Whipping Briar"
NU, RT, CO = "Nursemaid of the First House", "Rattle, One Ton", "Coal That Won't Settle"
TRASH = {
    GEM: [(84, 144, (GD, GD, LS, GD)), (66, 112, (LS, FC, GD, LS)), (102, 112, (FC, LS, FC, GD)), (34, 80, (LS, LS, GD, FC)), (134, 80, (FC, FC, LS, GD)), (40, 26, (FC, LS, GD, LS)), (128, 28, (LS, FC, FC, GD, LS))],
    POST: [(88, 132, (PS, PS, IB, SO)), (52, 98, (IB, SO, IB, PS)), (128, 96, (SO, SO, PS, IB)), (32, 52, (PS, IB, SO, PS)), (124, 40, (SO, PS, IB, IB)), (56, 34, (IB, IB, SO, PS)), (90, 30, (SO, SO, IB, PS, SO))],
    ACORN: [(78, 162, (WV, LF, WV, NT)), (76, 118, (LF, WV, NT, WV)), (38, 114, (NT, WV, LF, WV)), (122, 108, (WV, WV, LF, NT)), (78, 92, (LF, NT, LF, WV)), (54, 64, (NT, LF, WV, LF)), (104, 60, (LF, WV, NT, WV, LF))],
    LAMP: [(56, 160, (DO, FA, FA, DO)), (94, 160, (FA, DO, MO, FA)), (75, 118, (DO, DO, MO, FA)), (75, 94, (MO, FA, DO, MO)), (54, 64, (FA, FA, DO, MO)), (96, 64, (DO, MO, MO, FA)), (24, 34, (MO, MO, FA, DO)), (124, 34, (FA, MO, DO, MO, FA))],
    SHELF: [(78, 146, (CB, PG, PG, FN)), (110, 100, (FN, CB, PG, CB)), (106, 126, (PG, PG, FN, CB)), (34, 114, (CB, CB, FN, PG)), (44, 28, (PG, FN, CB, PG)), (78, 14, (FN, FN, CB, PG)), (108, 24, (CB, PG, FN, CB, PG))],
    WORD: [(80, 162, (SM, WD, SM, TH)), (80, 116, (WD, SM, TH, WD)), (46, 100, (TH, SM, WD, SM)), (114, 100, (SM, SM, WD, TH)), (44, 70, (WD, TH, WD, SM)), (116, 70, (TH, WD, SM, WD)), (80, 46, (WD, SM, TH, SM, WD))],
    SWAN: [(85, 158, (TW, SH_, TW, CY)), (85, 116, (CY, TW, SH_, TW)), (32, 108, (SH_, SH_, TW, CY)), (140, 114, (CY, SH_, TW, SH_)), (68, 88, (TW, TW, CY, SH_)), (102, 88, (SH_, CY, SH_, TW)), (58, 38, (CY, CY, SH_, TW, TW))],
    CRADLE: [(64, 138, (CO, CO, RT, NU)), (34, 128, (NU, CO, RT, CO)), (114, 140, (RT, CO, NU, CO)), (56, 88, (NU, NU, CO, RT)), (40, 62, (CO, RT, CO, NU)), (86, 62, (RT, RT, NU, CO)), (112, 84, (NU, CO, CO, RT, NU))],
}
SHADES = {GEM: .06, POST: .1, ACORN: .14, LAMP: .16, SHELF: .2, WORD: .14, SWAN: .06, CRADLE: .2}
