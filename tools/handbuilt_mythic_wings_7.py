"""
Hand-built: the seventh eight mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE BALL OF WOOL (170x178), the Sleeping Cat. She's had it since she was a kitten, and she's never got to the middle.
    The Loose End    The Thread (1 the Kitten She Was)    The Ball    The Middle (2 the Knot)
THE FOURTH LEAF (172x178), the Dandelion. Everybody's looked for it, and it was over here.
    The Stalk (1 the Ladybird, Counting Them)    Three leaves    The Fourth Leaf (2 Your Luck, Running Out)
THE HOOK (168x176), the Big One. Somebody's been fishing from the shore, and he's got a very long line.
    The Eye    The Shank (1 the Angler)    The Bend (2 the One That Got Away)    The Barb
THE WINNER'S CUP (164x178), Gurbashi Arena. It's never been given to anybody.
    The Plinth    The Stem (1 the Bookmaker)    The Bowl (2 Every Fight He Ever Won)    Two handles
THE WHEEL (176x180), the Bloodsail Raider. It's been let go of.
    The South Spoke (1 the Cabin Boy)    The Rim    Eight handles    The Hub (2 the Wheel)
THE CROWN (176x174), Mazthoril. It's at the bottom of the hoard, and it's got somebody's name in it.
    The Way Out (1 the Thief)    The Band    Five points    The Great Stone (2 the King Who'd Like It Back)
THE KEYHOLE (150x176), Darkwhisper Gorge. They spent a hundred years on the seals, and there was a gap.
    The Step (1 the Locksmith)    The Slot    The Round (2 What's Been Looking Back)
THE SPADE (150x178), the Scarlet Monastery's Graveyard. It's been left standing in the last one that he dug.
    The Grip    The Shaft (1 the Sexton)    The Blade    The Last One (2 the One They Buried Too Soon)
"""
import math

from tools.cave_kit import lobes, poly, rect, room
from tools.handbuilt_mythic_wings_4 import _arc, _line

WOOL, LEAF, HOOK, CUP = "The Sleeping Cat: The Ball of Wool", "The Dandelion: The Fourth Leaf", "The Big One: The Hook", "Gurbashi Arena: The Winner's Cup"
WHEEL, CROWN, KEYHOLE, SPADE = "The Bloodsail Raider: The Wheel", "Mazthoril: The Crown", "Darkwhisper Gorge: The Keyhole", "Scarlet Graveyard: The Spade"
FLOORS = (WOOL, LEAF, HOOK, CUP, WHEEL, CROWN, KEYHOLE, SPADE)
OUTSIDE = {
    "The Sleeping Cat": ("The Sleeping Cat", (156, 73), (156, 78)),
    "The Dandelion": ("The Dandelion", (84, 14), (84, 19)),
    "The Big One": ("The Big One", (53, 57), (53, 62)),
    "Gurbashi Arena": ("Gurbashi Arena", (63, 78), (63, 83)),
    "The Bloodsail Raider": ("The Bloodsail Raider", (77, 24), (77, 29)),
    "Mazthoril": ("Mazthoril", (38, 9), (38, 14)),
    "Darkwhisper Gorge": ("Darkwhisper Gorge", (133, 36), (133, 41)),
    "Scarlet Monastery: Graveyard": ("Scarlet Monastery: Graveyard", (44, 9), (44, 14)),
}
SLUG = {WOOL: "wool", LEAF: "fourleaf", HOOK: "hook", CUP: "winnerscup", WHEEL: "shipwheel", CROWN: "crown", KEYHOLE: "keyhole", SPADE: "spade"}
SIZE = {WOOL: (170, 178), LEAF: (172, 178), HOOK: (168, 176), CUP: (164, 178), WHEEL: (176, 180), CROWN: (176, 174), KEYHOLE: (150, 176), SPADE: (150, 178)}
DOOR = {WOOL: (36, 177), LEAF: (84, 177), HOOK: (118, 3), CUP: (82, 177), WHEEL: (88, 179), CROWN: (88, 173), KEYHOLE: (75, 175), SPADE: (75, 177)}
START = {WOOL: (36, 169), LEAF: (84, 169), HOOK: (118, 11), CUP: (82, 169), WHEEL: (88, 171), CROWN: (88, 165), KEYHOLE: (75, 167), SPADE: (75, 169)}
DESC = {
    WOOL: "It's blue, and it's round, and it's as big as a hill. There's a thread coming off it as wide as a street, and it goes off across the floor in a great big loop. Something small and quick has just gone round the back of it.",
    LEAF: "It's green underfoot, and it's soft, and there's dew on it. There are three great leaves, all the same. You look over to the right, and there's another one, and it isn't green, it's gold.",
    HOOK: "It's come down from a very long way up, on a line that you can't see the end of. It's steel, and it's cold, and it's got a bend in it like a bay. There's a worm. It looks as though it'd like a word with you.",
    CUP: "It's a cup, and it's solid gold, and it's got two handles like a pair of ears. There's a plate on the front for the name. You bend down, and you give it a rub with your sleeve. There isn't one.",
    WHEEL: "It's the ship's wheel, and you're on it. It's dark wood, worn as smooth as a bone, and it's got eight handles, and it's going round. It's very slow. There's nobody steering.",
    CROWN: "It was right at the bottom, under all of the gold. It's got five points on it, and there's a stone in every one, and it's cold enough to stick to your hand. It's a good deal too big for anybody.",
    KEYHOLE: "It's brass round the edge, and it's rubbed bright, and it's black in the middle. There's a draft coming through. You put your eye to it, as you do. There's an eye there.",
    SPADE: "It's been stuck in the ground up to the top of the blade, and he's gone off for his supper. The handle's as smooth as glass. There's fresh earth on it. There's something in the hole, and it's knocking.",
}
DW, PL, CS, SK, UF, NA = "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "mulgore/ground/"
FE, SN, CL, WT, MG = "feralas/ground/fe_", "southern_needles/materials/", "cold_lands/ground/cl_", "worldtree/ground/", "moonglade/ground/"
_bare = dict(edge=[], bits=[])


def _ends(cx, cy, r, n, skip=()):
    return [(round(cx + r * math.cos(math.radians(90 + 360 * i / n))), round(cy + r * math.sin(math.radians(90 + 360 * i / n)))) for i in range(n) if i not in skip]


def _heart(cx, cy, dx, dy):
    """One leaf of a clover, out from (cx, cy) towards a corner: two round lobes and the point between them."""
    return lobes((cx + dx * 37, cy + dy * 19, 17, 15), (cx + dx * 20, cy + dy * 35, 16, 15), (cx + dx * 19, cy + dy * 18, 16, 14))


def _wind(name, cx, cy, radii, a, b):
    """The strands on the ball: arcs round a point outside it, and only where they're on the wool."""
    out = {}
    for r in radii:
        pts = [p for p in _arc(cx, cy, r, r, a, b, 18) if ((p[0] - 86) / 54) ** 2 + ((p[1] - 64) / 46) ** 2 < 1]
        out.update(_line(f"{name}{r}_", [p for p, q in zip(pts, pts[1:] + [None]) if p != q], 1.8, "dark"))
    return out


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE BALL OF WOOL
    P[WOOL] = dict(
        seed=1871,
        rooms={"The Loose End": room(lobes((36, 160, 13, 9)), "wool", edge=[]), "The Ball": room(lobes((86, 64, 58, 50)), "wool", edge=[]), "The Middle": room(lobes((86, 64, 17, 15)), "light", **_bare),
               **_wind("wa", 20, 104, (44, 56, 68, 80), -90, 6), **_wind("wb", 150, 8, (40, 52, 64), 84, 190)},
        links=[([(36, 160), (36, 172)], 13, "wool"), ([(40, 158), (62, 150), (88, 146), (114, 148), (134, 144), (142, 130), (134, 116), (118, 102)], 9, "wool")],
        pools=[], floors={"wool": (SK + "ae_royal_carpet", .9), "light": (SK + "ae_royal_carpet", 1.15), "dark": (SK + "ae_royal_carpet", .62)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("light", (255, 170, 150), 4.0, .2)],
        bosses=[(88, 146, "The Kitten She Was"), (86, 62, "The Knot, Pulled Tight")], final="The Knot, Pulled Tight",
        dressing=[], bits=[], chests=[(86, 22), (36, 64), (136, 70)],
    )
    # ============================================================================================ THE FOURTH LEAF
    P[LEAF] = dict(
        seed=1872,
        rooms={"The Stalk": room(lobes((84, 160, 8, 9)), "stem", edge=[]), "The Low West Leaf": room(_heart(86, 66, -1, 1), "leaf", edge=[]), "The High West Leaf": room(_heart(86, 66, -1, -1), "leaf", edge=[]), "The Low East Leaf": room(_heart(86, 66, 1, 1), "leaf", edge=[]), "The Fourth Leaf": room(_heart(86, 66, 1, -1), "gold", edge=[]), "_mid": room(lobes((86, 66, 9, 8)), "pale", **_bare),
               **_line("va", [(82, 62), (54, 38)], 2.0, "pale"), **_line("vb", [(82, 70), (54, 94)], 2.0, "pale"), **_line("vc", [(90, 70), (118, 94)], 2.0, "pale"), **_line("vd", [(90, 62), (118, 38)], 2.0, "pale")},
        links=[([(86, 66), (88, 104), (82, 130), (80, 150), (84, 172)], 13, "stem")],
        pools=[(40, 88, 3, 3, 0), (118, 96, 3, 3, 0), (62, 24, 3, 3, 0)], water=(CS + "cyan_pool", .9, CS + "cyan_pool", .7), solid_pools=0.8,
        floors={"stem": (FE + "moss", .95), "leaf": (CS + "emerald_moss", .85), "gold": (SK + "ae_gold_floor", .62), "pale": (FE + "moss", .85)}, walls={"wall": (FE + "moss_stones", .3)}, glows=[("gold", (255, 220, 110), 5.0, .3), ("leaf", (170, 255, 190), 1.6, .06)],
        bosses=[(81, 138, "The Ladybird, Counting Them"), (112, 38, "Your Luck, Running Out")], final="Your Luck, Running Out",
        dressing=[], bits=[], chests=[(46, 48), (68, 102), (126, 84)],
    )
    # ============================================================================================ THE HOOK
    P[HOOK] = dict(
        seed=1873,
        rooms={"The Eye": room(lobes((118, 13, 8, 5)), "steel", edge=[]), "The Bend": room(lobes((78, 140, 26, 15)), "steel", edge=[]), "The Barb": room(poly((40, 62), (30, 92), (36, 104), (52, 98), (60, 88)), "edge", edge=[]), "_shine": room(poly((121, 52), (124, 52), (124, 104), (121, 100)), "edge", **_bare)},
        links=[(_arc(118, 24, 15, 13, 0, 360, 24), 7, "steel"), ([(118, 13), (118, 6)], 9, "rope"), ([(118, 36), (118, 108)], 13, "steel"), (_arc(79, 108, 39, 34, 0, 180, 24), 15, "steel"), ([(40, 108), (42, 80)], 13, "steel")],
        pools=[], floors={"steel": (SK + "ab_iron_plates", .74), "edge": (CS + "blue_silver_paving", .85), "rope": (SN + "sn_rope_matting", .8)}, walls={"wall": (FE + "sea_deep", .36)}, glows=[("steel", (170, 210, 255), 3.0, .14)],
        bosses=[(118, 72, "The Angler, Who'll Tell You"), (78, 142, "The One He Nearly Had")], final="The One He Nearly Had",
        dressing=[], bits=[], chests=[(42, 76), (38, 98), (132, 26)],
    )
    # ============================================================================================ THE WINNER'S CUP
    P[CUP] = dict(
        seed=1874,
        rooms={"The Plinth": room(rect(50, 144, 114, 162, 2), "wood", edge=[]), "The Bowl": room(poly((38, 16), (126, 16), (122, 60), (108, 86), (92, 100), (72, 100), (56, 86), (42, 60)), "gold", edge=[]), "_rim": room(rect(38, 16, 126, 22, 0), "pale", **_bare), "_plate": room(rect(70, 148, 94, 156, 1), "pale", **_bare), "The Collar": room(rect(68, 110, 96, 114, 1), "pale", **_bare)},
        links=[([(82, 150), (82, 94)], 13, "gold"), ([(82, 156), (82, 172)], 13, "wood"), (_arc(38, 48, 25, 24, 90, 270, 20), 7, "gold"), (_arc(126, 48, 25, 24, -90, 90, 20), 7, "gold")],
        pools=[], floors={"gold": (SK + "ae_gold_floor", .58), "pale": (SK + "ae_gold_floor", .78), "wood": (CS + "library_wood", .7)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("gold", (255, 215, 120), 4.0, .24)],
        bosses=[(82, 122, "The Bookmaker, Paying Out"), (82, 50, "Every Fight He Ever Won")], final="Every Fight He Ever Won",
        dressing=[], bits=[], chests=[(16, 48), (148, 48), (82, 26)],
    )
    # ============================================================================================ THE WHEEL
    hand = _ends(88, 72, 63, 8, skip=(0,))
    P[WHEEL] = dict(
        seed=1875,
        rooms={"The South Spoke": room(lobes((88, 160, 8, 8)), "wood", edge=[]), "The Hub": room(lobes((88, 72, 16, 15)), "brass", edge=[]), **{f"_h{i}": room(lobes((x, y, 6, 6)), "wood", **_bare) for i, (x, y) in enumerate(hand)}},
        links=[(_arc(88, 72, 43, 41, 0, 360, 48), 13, "wood"), *[([(88, 72), p], 7, "wood") for p in hand], ([(88, 72), (88, 174)], 11, "wood")],
        pools=[], floors={"wood": (CS + "library_wood", .72), "brass": (SK + "ae_bronze_floor", .62)}, walls={"wall": (FE + "sea_deep", .3)}, glows=[("brass", (255, 205, 130), 5.0, .3), ("wood", (190, 215, 255), 1.6, .06)],
        bosses=[(88, 146, "The Cabin Boy, Eighty Now"), (88, 70, "The Wheel, Turning for Home")], final="The Wheel, Turning for Home",
        dressing=[], bits=[], chests=[hand[0], hand[3], hand[6]],
    )
    # ============================================================================================ THE CROWN
    P[CROWN] = dict(
        seed=1876,
        rooms={"The Band": room(rect(26, 92, 150, 116, 2), "gold", edge=[]), "_band": room(rect(26, 110, 150, 113, 0), "pale", **_bare),
               **{f"_t{i}": room(poly((x - 14, 94), (x, y), (x + 14, 94)), "gold", **_bare) for i, (x, y) in enumerate(((40, 40), (64, 30), (112, 30), (136, 40)))}, "_t9": room(poly((66, 94), (82, 16), (94, 16), (110, 94)), "gold", **_bare),
               "The Great Stone": room(lobes((88, 60, 18, 16)), "blue", edge=[]), **{f"_s{i}": room(lobes((x, y, 7, 7)), f, **_bare) for i, (x, y, f) in enumerate(((40, 38, "red"), (64, 28, "ice"), (112, 28, "ice"), (136, 38, "red"), (88, 16, "red")))}},
        links=[([(88, 104), (88, 168)], 13, "gold")],
        pools=[], floors={"gold": (SK + "ae_gold_floor", .56), "pale": (SK + "ae_gold_floor", .76), "blue": (SK + "ab_blue_carpet", .62), "red": (PL + "cathedral_runner", .66), "ice": (CL + "river_ice", 1.1)}, walls={"wall": (CL + "river_ice", .22)}, glows=[("blue", (130, 180, 255), 6.0, .4), ("ice", (210, 240, 255), 4.0, .3), ("red", (255, 110, 100), 4.0, .3), ("gold", (255, 220, 140), 1.8, .1)],
        bosses=[(88, 138, "The Thief, Very Nearly Out"), (88, 58, "The King Who'd Like It Back")], final="The King Who'd Like It Back",
        dressing=[], bits=[], chests=[(40, 40), (136, 40), (88, 18)],
    )
    # ============================================================================================ THE KEYHOLE
    P[KEYHOLE] = dict(
        seed=1877,
        rooms={"The Slot": room(poly((56, 80), (94, 80), (108, 128), (42, 128)), "brass", edge=[]), "The Round": room(lobes((75, 54, 40, 36)), "brass", edge=[]), "The Dark": room(lobes((75, 54, 32, 28)), "dark", **_bare), "_slot": room(poly((63, 76), (87, 76), (98, 121), (52, 121)), "dark", **_bare), "_eye": room(poly((75, 32), (84, 54), (75, 76), (66, 54)), "red", **_bare)},
        links=[([(75, 120), (75, 170)], 13, "brass")],
        pools=[], floors={"brass": (SK + "ae_bronze_floor", .84), "dark": (DW + "black_rock", .8), "red": (PL + "cathedral_runner", .5)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("red", (255, 80, 50), 6.0, .4), ("brass", (255, 200, 120), 2.4, .14)],
        bosses=[(75, 146, "The Locksmith, Under Protest"), (75, 54, "What's Been Looking Back")], final="What's Been Looking Back",
        dressing=[], bits=[], chests=[(40, 54), (110, 54), (75, 22)],
    )
    # ============================================================================================ THE SPADE
    P[SPADE] = dict(
        seed=1878,
        rooms={"The Grip": room(rect(58, 160, 92, 170, 3), "wood", edge=[]), "The Blade": room(poly((38, 94), (112, 94), (112, 44), (98, 20), (75, 6), (52, 20), (38, 44)), "iron", edge=[]), "The Last One": room(rect(60, 30, 90, 66, 2), "earth", edge=[]), "_tread1": room(rect(38, 90, 66, 95, 0), "worn", **_bare), "_tread2": room(rect(84, 90, 112, 95, 0), "worn", **_bare)},
        links=[([(75, 164), (75, 174)], 13, "wood"), ([(75, 146), (62, 152), (61, 164)], 7, "wood"), ([(75, 146), (88, 152), (89, 164)], 7, "wood"), ([(75, 150), (75, 88)], 11, "wood")],
        pools=[], floors={"iron": (SK + "ab_iron_plates", .95), "worn": (SK + "ab_iron_plates", 1.2), "earth": (FE + "loam_roots", .7), "wood": (CS + "library_wood", .78)}, walls={"wall": (FE + "loam_roots", .32)}, glows=[("earth", (170, 230, 170), 3.0, .16)],
        bosses=[(75, 122, "The Sexton, Working Nights"), (75, 48, "The One They Buried Too Soon")], final="The One They Buried Too Soon",
        dressing=[*each(3, ("fe_bone_pile", 64, 36), ("fe_bone_pile", 85, 61))], bits=[], chests=[(46, 60), (104, 60), (75, 14)],
    )
    return P


TG, ND, FZ = "Tangle, Getting Worse", "Stitch That Was Dropped", "Fluff With a Grudge"
OL, BE, GR = "Ordinary Clover, Jealous", "Bees, Extremely Busy", "Beetle in the Dew"
WM, FR, EE = "Worm Who'd Like a Word", "Small Fry", "Eel in a Hurry"
FN, LS, CH = "Fan With a Big Hand", "Loser's Second", "Cheer That Won't Die Down"
MK, WV, DS = "Monkey With the Matches", "Weevil in the Biscuit", "Deckhand, Still Seasick"
WH, GM, CO = "Whelp With One Penny", "Gem That Bites", "Courtier on Ice"
WS, KW, IM = "Whisper Through the Gap", "Wrong Key, Walking", "Imp Who Went for Help"
GH, FO, EA = "Ghoul on the Night Shift", "Flowers From Nobody", "Earth That Won't Settle"
TRASH = {
    WOOL: [(36, 158, (TG, FZ, ND, FZ)), (126, 146, (ND, TG, FZ, TG)), (118, 98, (FZ, FZ, ND, TG)), (54, 88, (TG, ND, ND, FZ)), (46, 44, (ND, FZ, TG, FZ)), (120, 42, (FZ, TG, ND, ND)), (86, 88, (TG, FZ, ND, TG, FZ))],
    LEAF: [(83, 158, (BE, GR, OL, BE)), (87, 102, (OL, OL, BE, GR)), (50, 84, (GR, OL, BE, OL)), (66, 98, (BE, BE, GR, OL)), (52, 48, (OL, GR, GR, BE)), (120, 88, (GR, BE, OL, GR)), (92, 50, (OL, BE, GR, OL, BE))],
    HOOK: [(104, 26, (FR, EE, FR, WM)), (118, 48, (EE, WM, FR, FR)), (118, 98, (WM, FR, EE, FR)), (112, 128, (FR, FR, WM, EE)), (48, 126, (EE, EE, FR, WM)), (42, 104, (WM, WM, EE, FR)), (98, 138, (FR, EE, WM, FR, EE))],
    CUP: [(62, 153, (FN, LS, FN, CH)), (102, 153, (CH, FN, LS, FN)), (82, 98, (LS, CH, FN, FN)), (58, 78, (FN, FN, CH, LS)), (106, 76, (CH, LS, FN, CH)), (54, 36, (LS, LS, CH, FN)), (112, 36, (FN, CH, LS, FN, CH))],
    WHEEL: [(88, 122, (DS, WV, MK, WV)), (58, 102, (MK, WV, DS, DS)), (118, 102, (WV, WV, MK, DS)), (45, 72, (DS, MK, WV, WV)), (131, 72, (MK, DS, DS, WV)), (58, 42, (WV, DS, MK, MK)), (118, 42, (DS, WV, MK, DS, WV))],
    CROWN: [(88, 118, (WH, GM, WH, CO)), (52, 104, (GM, CO, WH, GM)), (124, 104, (CO, WH, GM, WH)), (40, 80, (WH, WH, CO, GM)), (136, 80, (GM, GM, WH, CO)), (64, 72, (CO, CO, GM, WH)), (112, 72, (WH, CO, GM, WH, GM))],
    KEYHOLE: [(75, 122, (KW, IM, WS, KW)), (58, 114, (WS, WS, KW, IM)), (92, 112, (IM, KW, WS, IM)), (75, 94, (KW, WS, IM, WS)), (48, 64, (WS, IM, KW, KW)), (102, 64, (IM, IM, WS, KW)), (75, 26, (WS, KW, IM, WS, IM))],
    SPADE: [(75, 160, (GH, EA, GH, FO)), (75, 98, (EA, GH, FO, EA)), (48, 82, (FO, FO, GH, EA)), (102, 82, (GH, EA, EA, FO)), (46, 48, (EA, FO, GH, GH)), (104, 48, (FO, GH, EA, GH)), (75, 78, (GH, EA, FO, GH, EA))],
}
SHADES = {WOOL: .12, LEAF: .1, HOOK: .16, CUP: .12, WHEEL: .14, CROWN: .12, KEYHOLE: .2, SPADE: .18}
