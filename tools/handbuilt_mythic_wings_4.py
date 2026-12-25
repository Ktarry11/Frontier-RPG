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

GEM, POST, ACORN, LAMP = "The Lapidary: The Flawed Stone", "The Dead Letter Office: Return to Sender", "The Eldest Sequoia: The Acorn", "The Foundations: The Other Light"
SHELF, WORD, SWAN, CRADLE = "Scarlet Monastery: The Banned Shelf", "The Oubliette: The Tip of the Tongue", "Dire Maul: The Overgrown Terrace", "Khaz Varun: The Cradle"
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
SIZE = {GEM: (168, 164), POST: (176, 150), ACORN: (150, 176), LAMP: (150, 182), SHELF: (156, 172), WORD: (150, 178), SWAN: (170, 172), CRADLE: (176, 160)}
DOOR = {GEM: (84, 163), POST: (88, 149), ACORN: (75, 175), LAMP: (75, 181), SHELF: (78, 171), WORD: (70, 177), SWAN: (85, 171), CRADLE: (88, 159)}
START = {GEM: (84, 155), POST: (88, 141), ACORN: (75, 167), LAMP: (75, 173), SHELF: (78, 163), WORD: (70, 169), SWAN: (85, 163), CRADLE: (88, 151)}
DESC = {
    GEM: "It's so bright that you've got to look at your feet. There's one of you in every wall, and they've all got their hands up as well. About halfway up there's a line, no thicker than a hair, and none of them are standing near it.",
    POST: "It smells of glue and warm paper. There's writing all along the wall, as tall as a house, and you know the handwriting, because it's yours.",
    ACORN: "It's snug in here, and it's brown, and it's perfectly dry. Somebody small has been hiding things for a very long time. There are nuts up to the ceiling on one side, and on the other side there's a list, and it says 'Nuts?'",
    LAMP: "The stairs go the wrong way. You climb them, and you get lower down. There's a big lamp turning at the end of it, and when it comes round it shines straight down into the rock, and then it waits, as if it's giving somebody a chance to answer.",
    SHELF: "There's a chain on every book. A few of them are breathing. The nearest one opens by itself, about an inch, and says, 'Oh, thank goodness. Have you read me?'",
    WORD: "You came in here for something. It'll come back to you if you don't think about it. There's a chair, and there's a thing next to the chair, you know, with the, for putting your feet on.",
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
        rooms={
            "The Stalk": room(rect(65, 140, 85, 172, 4), "bark", edge=[("ps_bog_oak_stump", 4)]), "The Cup": room(poly((24, 98), (126, 98), (130, 116), (112, 138), (90, 148), (60, 148), (38, 138), (20, 116)), "scale", edge=ac),
            "The Nut": room(poly((30, 84), (120, 84), (122, 58), (108, 30), (84, 12), (75, 4), (66, 12), (42, 30), (28, 58)), "shell", edge=[("ps_bog_oak_stump", 4), ("mg_reed_bed", 3), ("ip_barrel_stack", 3)]), "_heart": room(lobes((75, 44, 22, 18)), "green", **_bare),
            "_c1": room(lobes((10, 62, 7, 6)), "shell", **_bare), "_c2": room(lobes((140, 62, 7, 6)), "shell", **_bare),
        },
        links=[([(75, 104), (75, 78)], 13, "bark"), ([(34, 62), (12, 62)], 5, "shell"), ([(116, 62), (138, 62)], 5, "shell")],
        pools=[], floors={"bark": (FE + "redwood_duff", .9), "scale": (FE + "loam_roots", 1.0), "shell": (CS + "library_wood", .9), "green": (FE + "dream_grass", .95)}, walls={"wall": (FE + "loam_roots", .4)}, glows=[("green", (170, 240, 150), 5.0, .26)],
        bosses=[(75, 91, "The Squirrel, Who's Forgotten Where"), (75, 42, "The Tree It Would've Been")], final="The Tree It Would've Been",
        dressing=[*each(3, *[("ip_barrel_stack", x, y) for x, y in ((44, 112), (52, 124), (98, 124), (106, 112))]), *ring("mg_silver_birch", 5, 75, 46, 30, 25, (200, 340, 150, 30))], bits=[], chests=[(10, 62), (140, 62), (75, 14)],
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
        rooms={"The Dot": room(lobes((70, 158, 20, 15)), "fog", edge=wo), "The Hook": room(lobes((66, 40, 14, 12)), "plain", **_bare), "The Tip": room(lobes((22, 58, 16, 14)), "fog", edge=wo), "_c1": room(lobes((132, 96, 7, 6)), "fog", **_bare)},
        links=[([(70, 148), (70, 128)], 11, "fog"), ([(70, 130), (70, 112), (76, 100), (94, 88)], 24, "plain"), (_arc(70, 52, 46, 36, 50, -180, 30), 24, "plain"), (_arc(70, 52, 46, 36, 50, -180, 30), 6, "fog"), ([(70, 130), (70, 112), (76, 100), (94, 88), (100, 80)], 6, "fog"), ([(24, 52), (22, 58)], 24, "plain"), ([(104, 90), (130, 96)], 5, "fog")],
        pools=[], floors={"fog": (CS + "carpet_silver", .72), "plain": (DW + "aged_dust", .95)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("fog", (220, 220, 255), 2.6, .2)],
        bosses=[(70, 128, "The One Whose Name You've Lost"), (22, 56, "The Word for It")], final="The Word for It",
        dressing=[*each(4, ("ip_coat_rack", 112, 58), ("ip_wardrobe", 104, 26), ("ip_coat_rack", 40, 24)), *each(3, ("ip_chair", 74, 14), ("ip_globe", 60, 20), ("ip_chair", 118, 44), ("ip_trunk", 86, 100))], bits=[], chests=[(132, 96), (54, 158)],
    )
    P[WORD]["rooms"].pop("The Hook")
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
NT, WV, LF = "Nut With Something In It", "Weevil, Well Fed", "Leaf Off the Wrong Tree"
FA, DO, MO = "Fish That Came to Look", "Drowned Oilman", "Moth From Further Down"
CB, PG, FN = "Chained Book", "Page They Tore Out", "Finger of the Index"
WD, TH, SM = "What's-Its-Name", "The Thing for the Doings", "Somebody You Went to School With"
CY, SH_, TW = "Unclipped Topiary", "Gardener's Construct", "Whipping Briar"
NU, RT, CO = "Nursemaid of the First House", "Rattle, One Ton", "Coal That Won't Settle"
TRASH = {
    GEM: [(84, 144, (GD, GD, LS, GD)), (66, 112, (LS, FC, GD, LS)), (102, 112, (FC, LS, FC, GD)), (34, 80, (LS, LS, GD, FC)), (134, 80, (FC, FC, LS, GD)), (40, 26, (FC, LS, GD, LS)), (128, 28, (LS, FC, FC, GD, LS))],
    POST: [(88, 132, (PS, PS, IB, SO)), (52, 98, (IB, SO, IB, PS)), (128, 96, (SO, SO, PS, IB)), (32, 52, (PS, IB, SO, PS)), (124, 40, (SO, PS, IB, IB)), (56, 34, (IB, IB, SO, PS)), (90, 30, (SO, SO, IB, PS, SO))],
    ACORN: [(75, 152, (WV, WV, LF, WV)), (46, 118, (NT, WV, NT, LF)), (104, 118, (LF, NT, WV, WV)), (44, 72, (NT, NT, LF, WV)), (106, 72, (WV, LF, NT, NT)), (46, 40, (LF, LF, NT, WV)), (104, 40, (NT, WV, LF, NT, LF))],
    LAMP: [(56, 160, (DO, FA, FA, DO)), (94, 160, (FA, DO, MO, FA)), (75, 118, (DO, DO, MO, FA)), (75, 94, (MO, FA, DO, MO)), (54, 64, (FA, FA, DO, MO)), (96, 64, (DO, MO, MO, FA)), (24, 34, (MO, MO, FA, DO)), (124, 34, (FA, MO, DO, MO, FA))],
    SHELF: [(78, 146, (CB, PG, PG, FN)), (110, 100, (FN, CB, PG, CB)), (106, 126, (PG, PG, FN, CB)), (34, 114, (CB, CB, FN, PG)), (44, 28, (PG, FN, CB, PG)), (78, 14, (FN, FN, CB, PG)), (108, 24, (CB, PG, FN, CB, PG))],
    WORD: [(70, 156, (WD, TH, WD, SM)), (74, 106, (TH, TH, SM, WD)), (104, 80, (SM, WD, TH, WD)), (114, 48, (WD, WD, SM, TH)), (96, 22, (TH, SM, WD, SM)), (58, 18, (SM, SM, TH, WD, TH))],
    SWAN: [(85, 158, (TW, SH_, TW, CY)), (85, 116, (CY, TW, SH_, TW)), (32, 108, (SH_, SH_, TW, CY)), (140, 114, (CY, SH_, TW, SH_)), (68, 88, (TW, TW, CY, SH_)), (102, 88, (SH_, CY, SH_, TW)), (58, 38, (CY, CY, SH_, TW, TW))],
    CRADLE: [(64, 138, (CO, CO, RT, NU)), (34, 128, (NU, CO, RT, CO)), (114, 140, (RT, CO, NU, CO)), (56, 88, (NU, NU, CO, RT)), (40, 62, (CO, RT, CO, NU)), (86, 62, (RT, RT, NU, CO)), (112, 84, (NU, CO, CO, RT, NU))],
}
SHADES = {GEM: .06, POST: .1, ACORN: .14, LAMP: .16, SHELF: .2, WORD: .14, SWAN: .06, CRADLE: .2}
