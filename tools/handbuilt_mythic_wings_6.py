"""
Hand-built: the sixth eight mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE GOOD KETTLE (164x172), the House That Stayed. It's on the hob, and it's as big as a church, and it's coming to the boil.
    The Hob (1 the Hob, On All Winter)    The Belly    The Lid    The Handle    The Spout    The Steam (2 the Whistle)
THE UMBRELLA STAND (166x176), the Office of Tomorrow's Weather. It's one umbrella, and it's open, and it's indoors.
    The Hook    The Stick (1 the Doorman, Dripping)    The Canopy (2 the Storm They Filed Away)
SUNNY SIDE (176x172), the Clutch. She laid six. It's a frying pan.
    The Handle (1 the Short-Order Cook)    The Pan    The White    The Yolk (2 What Would Have Been the Fifth)
THE ONE THEY GOT WRONG (168x172), Jaedenar. It's a summoning circle, and there are five points on it, and then there's another one.
    The Chalk Line (1 the Apprentice Who Drew It)    The Circle    The Middle (2 the One Who Came Instead)    The Sixth Point
THE WISHBONE (150x176), the Marrow Shaft. Somebody's got to have the big half.
    The Short Side (1 the Gnawer Who Won't Let Go)    The Knuckle    The Long Side (2 the Wish)
THE LATCHKEY (140x178), Stratholme's Service Entrance. Every house in the city left one under the mat.
    The Blade (1 the Lodger, Home Late)    The Teeth    The Bow (2 the Landlady of Stratholme)
WHERE IT LANDED (174x176), Grom's Rest. He threw it, and it went a long way in. It's an axe.
    The Haft (1 the One Who Can't Lift It)    The Head    The Edge (2 the Blow That's Still Falling)
THE LAST DROP (150x176), the First Cup. There's always one that won't come out.
    The Ripple (1 the Toastmaster, Glass Raised)    The Drop (2 the Last Drop)
"""
import math

from tools.cave_kit import lobes, poly, rect, room
from tools.handbuilt_mythic_wings_4 import _arc, _line

KETTLE, BROLLY, YOLK, WRONG = "The House That Stayed: The Good Kettle", "The Office of Tomorrow's Weather: The Umbrella Stand", "The Clutch: Sunny Side", "Jaedenar: The One They Got Wrong"
WISH, LATCH, AXE, DROP = "The Marrow Shaft: The Old Bones", "Stratholme: The Carters' Rest", "Grom's Rest: The Deep Cut", "The First Cup: The Last Drop"
FLOORS = (KETTLE, BROLLY, YOLK, WRONG, WISH, LATCH, AXE, DROP)
OUTSIDE = {
    "The House That Stayed": ("The House That Stayed", (63, 78), (63, 83)),
    "The Office of Tomorrow's Weather": ("The Office of Tomorrow's Weather", (140, 56), (140, 61)),
    "The Clutch": ("The Clutch", (121, 56), (121, 61)),
    "Jaedenar": ("Jaedenar", (78, 3), (78, 8)),
    "The Marrow Shaft": ("The Marrow Shaft", (88, 33), (88, 38)),
    "Stratholme: Service Entrance": ("Stratholme: Service Entrance", (33, 28), (33, 33)),
    "Grom's Rest": ("Grom's Rest", (120, 9), (120, 14)),
    "The First Cup": ("The First Cup", (81, 8), (81, 13)),
}
SLUG = {KETTLE: "kettle", BROLLY: "brolly", YOLK: "yolk", WRONG: "wrongstar", WISH: "wishbone", LATCH: "latchkey", AXE: "axeblow", DROP: "lastdrop"}
SIZE = {KETTLE: (164, 172), BROLLY: (166, 176), YOLK: (176, 172), WRONG: (168, 172), WISH: (172, 166), LATCH: (140, 176), AXE: (150, 176), DROP: (150, 176)}
DOOR = {KETTLE: (76, 171), BROLLY: (69, 175), YOLK: (84, 171), WRONG: (84, 171), WISH: (30, 165), LATCH: (70, 175), AXE: (122, 175), DROP: (75, 175)}
START = {KETTLE: (76, 163), BROLLY: (69, 167), YOLK: (84, 163), WRONG: (84, 163), WISH: (30, 157), LATCH: (70, 167), AXE: (122, 167), DROP: (75, 167)}
DESC = {
    KETTLE: "It's the kettle that you moved to get the door open, and you're in it. It's copper, all the way up, and you can see yourself in it a hundred times, a bit wide. It's only warm. There's a sort of a tick in it, though, as if it's thinking about something.",
    BROLLY: "Somebody's opened an umbrella indoors. You know that you're not meant to. It's as wide as a field, and it's black and it's blue, and there's rain going past the edge of it, and all of the rain's going up.",
    YOLK: "It's hot underfoot, and it spits. There's a great white field with a frill round the edge of it. There's something gold in the middle, as round as a hill, and it wobbles when you breathe.",
    WRONG: "They've drawn it on the floor in red. It's got a circle round it, and it's got five points, as they do. You count them again, to be sure. Somebody's rubbed a bit out with his sleeve, over in the corner, and then he's hoped for the best.",
    WISH: "It's a hole, and it's been chewed. Then there are ribs. They go up on both sides of you, as high as a church, and they've got tooth marks on them as far as anything could reach. There's a light in the biggest of the bones. It's gold, and it's warm, and you'd very much like to get closer to it.",
    LATCH: "It's a boarding house. There's a hall with a row of pegs, and there's a stair, and there's a lamp burning in the room at the top. The windows have been boarded from the inside. There are marks on the back of the front door, and they go all the way down to the floor.",
    AXE: "The ground's been cut open. It's one stroke, as long as a street and as straight as a rule, and the sides of it are glass. You're walking along the bottom. It's red down here, and it's shaking a little. It's been years, and there's still dust coming down.",
    DROP: "It's hanging there, right over you, out of the lip of the cup. It's as big as a house. It's been about to fall since the hill was a field. There are rings on the water underneath, and they're going in, and not out.",
}
DW, PL, CS, SK, UF, NA = "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "mulgore/ground/"
FE, SN, CL, WT, MG = "feralas/ground/fe_", "southern_needles/materials/", "cold_lands/ground/cl_", "worldtree/ground/", "moonglade/ground/"
_bare = dict(edge=[], bits=[])


def _wedge(cx, cy, r, a0, a1, k=1.0, n=10):
    """A slice of a circle, from the middle of it to the edge."""
    return poly((cx, cy), *[(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + k * r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)])


def _points(cx, cy, r, n=5, turn=-90):
    return [(round(cx + r * math.cos(math.radians(turn + 360 * i / n))), round(cy + r * math.sin(math.radians(turn + 360 * i / n)))) for i in range(n)]


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE GOOD KETTLE
    ke = [("ip_barrel_stack", 3), ("ip_drawers", 3)]
    P[KETTLE] = dict(
        seed=1851,
        rooms={
            "The Hob": room(rect(46, 144, 106, 166, 3), "iron", edge=ke), "The Belly": room(lobes((76, 104, 42, 31)), "copper", edge=[("ip_candelabra", 4)]), "The Lid": room(lobes((76, 66, 25, 9)), "copper", **_bare), "_knob": room(lobes((76, 54, 7, 6)), "iron", **_bare),
            "_shine": room(poly((48, 92), (56, 84), (60, 86), (52, 98), (50, 112), (46, 110)), "shine", **_bare), "The Steam": room(lobes((138, 38, 18, 15), (124, 26, 12, 9), (148, 26, 12, 10)), "steam", edge=[]),
        },
        links=[([(76, 158), (76, 168)], 13, "iron"), ([(76, 152), (76, 126)], 13, "iron"), ([(76, 84), (76, 64)], 9, "copper"), ([(106, 106), (124, 86), (130, 64), (138, 46)], 11, "copper"), (_arc(76, 82, 41, 62, 180, 360, 30), 7, "iron")],
        pools=[], floors={"iron": (SK + "ab_iron_plates", .66), "copper": (SK + "ae_bronze_floor", .72), "shine": ("lowsky/glow_ground", .7), "steam": (CL + "snow_wind", .95)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("steam", (235, 245, 255), 7.0, .3), ("copper", (255, 170, 90), 2.4, .12)],
        bosses=[(76, 144, "The Hob, On All Winter"), (138, 36, "The Whistle, Building Up to It")], final="The Whistle, Building Up to It",
        dressing=[*each(3, ("ip_barrel_stack", 54, 150), ("ip_crates", 98, 150))], bits=[], chests=[(76, 20), (62, 66), (102, 122)],
    )
    # ============================================================================================ THE UMBRELLA STAND
    P[BROLLY] = dict(
        seed=1852,
        rooms={
            "The Hook": room(lobes((69, 160, 9, 7)), "wood", **_bare),
            **{n: room(_wedge(83, 86, 72, 180 + i * 30, 210 + i * 30), "black" if i % 2 else "blue", **_bare) for i, n in enumerate(("The West Rib", "The Low West Panel", "The High West Panel", "The High East Panel", "The Low East Panel", "The East Rib"))},
            "The Canopy": room(lobes((83, 58, 13, 10)), "brass", **_bare), **{f"_rib{i}": room(poly((82, 85), (84, 85), (83 + 70 * math.cos(math.radians(a)) + 1, 86 + 70 * math.sin(math.radians(a))), (83 + 70 * math.cos(math.radians(a)) - 1, 86 + 70 * math.sin(math.radians(a)))), "brass", **_bare) for i, a in enumerate((210, 240, 270, 300, 330))}, "_spike": room(poly((80, 16), (83, 2), (86, 16)), "brass", **_bare), "The Coat Hook": room(lobes((52, 146, 9, 8)), "wood", edge=[("ip_drawers", 3)]),
        },
        links=[([(83, 80), (83, 148)], 13, "wood"), (_arc(68, 148, 15, 14, 0, 180, 20), 13, "wood"), ([(69, 160), (69, 170)], 13, "wood")],
        pools=[(30, 76, 4, 3, 0), (136, 76, 4, 3, 0), (60, 34, 4, 3, 0), (106, 34, 4, 3, 0)], water=(PL + "black_pond", .7, PL + "black_pond", .55), solid_pools=0.8,
        floors={"blue": (SK + "ab_blue_carpet", .8), "black": (DW + "black_rock", .9), "wood": (CS + "library_wood", .8), "brass": (SK + "ae_gold_floor", .9)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("blue", (150, 190, 255), 3.0, .14)],
        bosses=[(83, 118, "The Doorman, Dripping"), (83, 42, "The Storm They Filed Away")], final="The Storm They Filed Away",
        dressing=[], bits=[], chests=[(22, 80), (144, 80), (50, 144)],
    )
    # ============================================================================================ SUNNY SIDE
    P[YOLK] = dict(
        seed=1853,
        rooms={
            "The Pan": room(lobes((84, 64, 62, 56)), "iron", edge=[]), "The White": room(lobes((84, 62, 40, 32), (58, 74, 22, 18), (112, 50, 22, 19), (104, 82, 22, 15), (66, 42, 20, 14)), "white", **_bare), "The Yolk": room(lobes((86, 60, 19, 17)), "yolk", **_bare), "_gleam": room(lobes((79, 53, 4, 3)), "gleam", **_bare),
            "The Handle": room(rect(75, 116, 93, 166, 4), "wood", edge=[]), "_band": room(rect(74, 114, 94, 124, 1), "iron", **_bare),
        },
        links=[([(84, 156), (84, 168)], 13, "wood"), ([(84, 128), (84, 108)], 15, "iron")],
        pools=[], floors={"iron": (SK + "ab_iron_plates", .5), "white": (CL + "snow_wind", .96), "yolk": (SK + "ae_gold_floor", .95), "gleam": ("lowsky/glow_ground", 1.0), "wood": (CS + "library_wood", .8)}, walls={"wall": (DW + "black_rock", .6)}, glows=[("yolk", (255, 200, 80), 6.0, .4), ("white", (255, 250, 235), 2.0, .1)],
        bosses=[(84, 134, "The Short-Order Cook"), (86, 58, "What Would Have Been the Fifth")], final="What Would Have Been the Fifth",
        dressing=[], bits=[], chests=[(32, 56), (136, 68), (84, 14)],
    )
    # ============================================================================================ THE ONE THEY GOT WRONG
    pts = _points(84, 78, 60)
    star = [pts[i] for i in (0, 2, 4, 1, 3, 0)]
    P[WRONG] = dict(
        seed=1854,
        rooms={"The Chalk Line": room(rect(74, 142, 94, 166, 3), "stone", edge=[("ip_candelabra", 4)]), "The Middle": room(lobes((84, 78, 22, 20)), "stone", **_bare), "The Sixth Point": room(lobes((152, 20, 12, 10)), "stone", edge=[("ip_candelabra", 4)]),
               **{f"_p{i}": room(lobes((x, y, 8, 7)), "stone", **_bare) for i, (x, y) in enumerate(pts)}, **_line("chalk", star, 3.0, "red")},
        links=[([(84, 158), (84, 168)], 13, "stone"), ([(84, 150), (84, 136)], 11, "stone"), (_arc(84, 78, 62, 60, 0, 360, 60), 11, "stone"), *[([a, b], 9, "stone") for a, b in zip(star, star[1:])], ([(130, 40), (150, 22)], 7, "red")],
        pools=[], floors={"stone": (DW + "black_rock", .74), "red": (PL + "cathedral_runner", .95)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("red", (255, 70, 50), 3.0, .3)],
        bosses=[(84, 146, "The Apprentice Who Drew It"), (84, 76, "The One Who Came Instead")], final="The One Who Came Instead",
        dressing=[], bits=[], chests=[(154, 18), pts[1], pts[4]],
    )
    # ============================================================================================ THE WISHBONE
    P[WISH] = dict(
        seed=1765,
        rooms={"The Chewed Hole": room(lobes((30, 148, 10, 9)), "rock", edge=[]), "The Rib Walk": room(poly((18, 66), (44, 58), (52, 106), (24, 114)), "rock", edge=[]), "The Gnawing Place": room(lobes((78, 28, 19, 11)), "bone", edge=[]), "The Larder": room(lobes((112, 134, 17, 11)), "rock", edge=[]), "The Marrow": room(lobes((122, 70, 34, 29), (102, 58, 14, 13), (142, 84, 14, 13)), "bone", edge=[]), "_core": room(lobes((122, 70, 16, 13)), "light", **_bare)},
        links=[([(30, 148), (30, 160)], 11, "rock"), ([(30, 146), (40, 128), (36, 104)], 11, "rock"), ([(32, 64), (44, 42), (64, 32)], 9, "rock"), ([(94, 30), (106, 38), (112, 50)], 9, "bone"), ([(46, 88), (74, 82), (98, 74)], 13, "rock"), ([(46, 102), (74, 122), (98, 132)], 9, "rock"), ([(124, 126), (136, 110), (134, 94)], 9, "bone")],
        pools=[], floors={"rock": (DW + "black_rock", 1.05), "bone": (PL + "bone_dirt", .8), "light": (CS + "gold_sand", .72)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("light", (255, 225, 150), 6.0, .2), ("bone", (240, 230, 210), 1.6, .06)],
        bosses=[(37, 122, "The Eldest of the Gnawers"), (122, 70, "The Light in the Marrow")], final="The Light in the Marrow",
        dressing=[*each(6, ("ashx_demon_ribcage", 28, 80), ("ashx_demon_ribcage", 40, 96), ("sn_rib_bones", 98, 52), ("sn_rib_bones", 144, 60)), *each(3, ("dw_bone_heap", 72, 24), ("dw_bone_heap", 86, 32), ("dw_bone_heap", 106, 130), ("dw_bone_heap", 120, 138), ("fe_bone_pile", 128, 92), ("cs_gnawed_root", 26, 104))], bits=[], chests=[(36, 66), (124, 132), (150, 80)],
    )
    # ============================================================================================ THE LATCHKEY
    la = [("ip_drawers", 3), ("ip_chair", 3)]
    P[LATCH] = dict(
        seed=1766,
        rooms={"The Front Hall": room(rect(58, 100, 82, 166, 2), "tile", edge=[]), "The Parlor": room(rect(14, 126, 46, 156, 2), "rug", edge=[]), "The Kitchen": room(rect(94, 126, 126, 156, 2), "tile", edge=[]), "The Upper Landing": room(rect(18, 66, 122, 80, 2), "wood", edge=[]), **{f"_r{i}": room(rect(x, 36, x + 18, 56, 2), "wood", **_bare) for i, x in enumerate((18, 104))}, "The Room at the Top": room(rect(48, 14, 92, 48, 3), "rug", edge=[])},
        links=[([(70, 160), (70, 170)], 13, "tile"), ([(62, 140), (40, 140)], 9, "tile"), ([(78, 140), (100, 140)], 9, "tile"), ([(70, 106), (70, 74)], 11, "runner"), ([(27, 70), (27, 50)], 7, "wood"), ([(113, 70), (113, 50)], 7, "wood"), ([(70, 72), (70, 40)], 11, "runner")],
        pools=[], floors={"tile": (CS + "glazed_tiles", .46), "rug": (CS + "patchwork_rugs", .42), "wood": (CS + "inn_planks", .56), "runner": (PL + "cathedral_runner", .55)}, walls={"wall": (DW + "rock_wall", .42)}, glows=[("rug", (255, 200, 130), 2.4, .14)],
        bosses=[(70, 116, "The Lodger on the Stair"), (70, 32, "The Landlady of Stratholme")], final="The Landlady of Stratholme",
        dressing=[*each(3, ("ip_bench", 22, 130), ("ip_card_table", 32, 142), ("ip_washstand", 98, 130), ("ip_trunk", 24, 40), ("ip_trunk", 118, 40), ("ip_bench", 66, 152), ("ip_desk", 78, 124)), *each(4, ("ip_bookcase", 40, 129), ("ip_wardrobe", 122, 130), ("banquet_table", 110, 146), ("md_bed_left", 22, 50), ("md_bed_left", 108, 50), ("ip_wardrobe", 54, 18), ("ip_wardrobe", 86, 18), ("ip_candelabra", 52, 44), ("ip_candelabra", 88, 44), ("ip_candelabra", 62, 104)), *each(4, ("md_bed_left", 70, 19))], bits=[], chests=[(42, 152), (30, 46), (120, 136)],
    )
    # ============================================================================================ WHERE IT LANDED
    P[AXE] = dict(
        seed=1767,
        rooms={"The Crack": room(lobes((122, 160, 9, 9)), "rock", edge=[]), "The Pilgrims' Ledge": room(lobes((36, 134, 17, 12), (26, 124, 10, 9)), "rock", edge=[]), "The Deep Cut": room(poly((104, 142), (120, 124), (66, 34), (46, 16), (34, 30), (50, 60)), "red", edge=[]), "_floor": room(poly((104, 128), (110, 120), (60, 40), (48, 28), (44, 34), (56, 58)), "blood", **_bare), "The Scorched Shelf": room(lobes((116, 52, 15, 12), (124, 42, 9, 9)), "rock", edge=[])},
        links=[([(122, 160), (122, 170)], 11, "rock"), ([(122, 158), (118, 146), (110, 132)], 11, "rock"), ([(84, 104), (64, 118), (48, 130)], 9, "rock"), ([(86, 74), (100, 62), (110, 56)], 9, "rock"), ([(28, 118), (26, 84), (44, 54)], 9, "rock")],
        pools=[], floors={"rock": (NA + "mu_red_mud", .6), "red": (NA + "mu_red_mud", .85), "blood": (NA + "mu_red_mud", .5)}, walls={"wall": (NA + "mu_red_mud", .26)}, glows=[("blood", (255, 90, 60), 4.0, .26)],
        bosses=[(116, 140, "The Pilgrim Who Stayed"), (56, 40, "The Blow That's Still Falling")], final="The Blow That's Still Falling",
        dressing=[*each(5, ("ashx_orc_hero_tomb", 30, 124), ("ashx_demon_ribcage", 118, 46)), *each(4, ("orc_brazier", 44, 138), ("orc_brazier", 128, 156), ("stv_axe_rack", 26, 138), ("nb_nine_banners", 40, 128), ("sn_cairn", 114, 58)), *each(3, ("fe_bone_pile", 78, 72), ("fe_bone_pile", 96, 106), ("dw_bone_heap", 126, 52), ("fe_bone_pile", 58, 60))], bits=[], chests=[(22, 126), (128, 40), (40, 24)],
    )
    # ============================================================================================ THE LAST DROP
    P[DROP] = dict(
        seed=1858,
        rooms={"The Inside Ring": room(lobes((75, 136, 25, 10)), "ring", edge=[]), "The Last Drop": room(poly((75, 6), (82, 24), (94, 42), (106, 60), (110, 78), (105, 90), (92, 100), (75, 104), (58, 100), (45, 90), (40, 78), (44, 60), (56, 42), (68, 24)), "water", edge=[]), "_light": room(poly((58, 66), (62, 58), (66, 60), (60, 74), (60, 86), (55, 84)), "white", **_bare)},
        links=[([(75, 158), (75, 172)], 13, "ring"), (_arc(75, 138, 60, 19, 0, 360, 50), 9, "ring"), ([(75, 138), (75, 162)], 9, "ring"), ([(75, 136), (75, 100)], 11, "water")],
        pools=[], floors={"ring": (WT + "wt_sea", .8), "water": (FE + "sea_deep", .95), "white": ("lowsky/glow_ground", .9)}, walls={"wall": (FE + "sea_deep", .34)}, glows=[("water", (130, 200, 255), 6.0, .3), ("white", (240, 250, 255), 2.0, .3)],
        bosses=[(75, 122, "The Toastmaster, Glass Raised"), (75, 74, "The Last Drop, Hanging On")], final="The Last Drop, Hanging On",
        dressing=[], bits=[], chests=[(16, 136), (134, 136), (75, 22)],
    )
    return P


TL, SU, SC = "Tea-Leaf That Knows Something", "Sugar Lump, Damp", "Scald That Got Out"
UP, GL, LM = "Rain Going the Wrong Way", "Galosh, Unpaired", "Left-Behind Mackintosh"
SP, TO, EG = "Spit of Hot Fat", "Soldier Made of Toast", "Egg-Slice, Swinging"
CH, HF, KB = "Chalk That Won't Rub Out", "Half of an Imp", "Knee of Something Bigger"
WG, SX, BG = "Marrow-Mad Gnawer", "Marrow-Sucker", "Living Gristle"
CT, MO, RT = "Fever Damp", "Corpse Moth", "Lodger Who Never Left"
RD, SH, TF = "Blood-Red Dust", "Echo of the Charge", "Lost Pilgrim"
RP, FL, GU = "Ripple, Going In", "Fly in the Cup", "Guest Who Won't Sit Down"
TRASH = {
    KETTLE: [(58, 156, (SU, TL, SU, SC)), (96, 156, (TL, SC, SU, TL)), (58, 112, (SC, TL, TL, SU)), (96, 104, (SU, SU, SC, TL)), (76, 90, (TL, TL, SC, SC)), (76, 66, (SC, SU, TL, SC)), (128, 74, (SC, SC, TL, SU, SC))],
    BROLLY: [(58, 156, (GL, UP, LM, GL)), (83, 92, (LM, UP, GL, UP)), (42, 74, (UP, UP, LM, GL)), (124, 74, (GL, LM, UP, LM)), (52, 48, (LM, GL, UP, UP)), (114, 48, (UP, LM, LM, GL)), (83, 72, (GL, GL, UP, LM, UP))],
    YOLK: [(84, 154, (EG, TO, SP, SP)), (84, 106, (SP, SP, TO, EG)), (40, 84, (TO, TO, SP, EG)), (128, 84, (EG, SP, TO, SP)), (44, 40, (SP, EG, TO, TO)), (122, 36, (TO, SP, EG, SP)), (84, 88, (TO, EG, TO, SP, SP))],
    WRONG: [(84, 134, (HF, CH, HF, CH)), (32, 104, (CH, KB, HF, HF)), (136, 104, (HF, HF, CH, KB)), (26, 62, (KB, CH, CH, HF)), (142, 62, (CH, HF, KB, HF)), (62, 24, (HF, KB, CH, CH)), (106, 100, (KB, HF, CH, HF, CH))],
    WISH: [(30, 148, (WG, SX, WG, BG)), (34, 92, (SX, WG, BG, SX)), (32, 72, (BG, WG, SX, WG)), (76, 30, (SX, SX, WG, BG)), (72, 82, (WG, BG, SX, BG)), (110, 132, (BG, SX, BG, WG)), (136, 102, (WG, SX, BG, WG, SX))],
    LATCH: [(70, 156, (CT, MO, CT, RT)), (30, 142, (RT, CT, RT, MO)), (110, 142, (MO, CT, RT, CT)), (40, 73, (RT, RT, MO, CT)), (100, 73, (CT, RT, CT, MO)), (28, 46, (MO, RT, MO, RT)), (70, 62, (RT, CT, MO, RT, CT))],
    AXE: [(122, 160, (TF, RD, TF, SH)), (100, 118, (RD, TF, SH, RD)), (34, 132, (SH, TF, RD, TF)), (82, 86, (RD, RD, TF, SH)), (114, 52, (TF, SH, RD, SH)), (30, 90, (SH, RD, SH, TF)), (60, 58, (TF, RD, SH, TF, RD))],
    DROP: [(75, 161, (RP, FL, RP, GU)), (30, 150, (FL, GU, RP, FL)), (120, 150, (GU, RP, FL, RP)), (28, 122, (RP, RP, GU, FL)), (122, 122, (FL, FL, RP, GU)), (75, 98, (GU, RP, GU, RP)), (60, 82, (RP, GU, FL, RP, GU))],
}
SHADES = {KETTLE: .14, BROLLY: .14, YOLK: .1, WRONG: .2, WISH: .16, LATCH: .16, AXE: .16, DROP: .14}
