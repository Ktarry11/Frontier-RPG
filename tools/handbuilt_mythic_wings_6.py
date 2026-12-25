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

KETTLE, BROLLY, YOLK, WRONG = "The House That Stayed: The Root Cellar", "The Weather House: The Storm Vault", "The Clutch: Where They Fell", "Jaedenar: The One They Got Wrong"
WISH, LATCH, AXE, DROP = "The Marrow Shaft: The Old Bones", "Stratholme: The Carters' Rest", "Grom's Rest: The Deep Cut", "The First Spring: The Dry Font"
FLOORS = (KETTLE, BROLLY, YOLK, WRONG, WISH, LATCH, AXE, DROP)
OUTSIDE = {
    "The House That Stayed": ("The House That Stayed", (101, 109), (101, 114)),
    "The Weather House": ("The Weather House", (87, 79), (87, 84)),
    "The Clutch": ("The Clutch", (31, 20), (31, 25)),
    "Jaedenar": ("Jaedenar", (78, 3), (78, 8)),
    "The Marrow Shaft": ("The Marrow Shaft", (88, 33), (88, 38)),
    "Stratholme: Service Entrance": ("Stratholme: Service Entrance", (33, 28), (33, 33)),
    "Grom's Rest": ("Grom's Rest", (120, 9), (120, 14)),
    "The First Spring": ("The First Spring", (119, 21), (119, 26)),
}
SLUG = {KETTLE: "kettle", BROLLY: "brolly", YOLK: "yolk", WRONG: "wrongstar", WISH: "wishbone", LATCH: "latchkey", AXE: "axeblow", DROP: "lastdrop"}
SIZE = {KETTLE: (150, 164), BROLLY: (160, 170), YOLK: (168, 162), WRONG: (168, 172), WISH: (172, 166), LATCH: (140, 176), AXE: (150, 176), DROP: (156, 166)}
DOOR = {KETTLE: (118, 163), BROLLY: (80, 169), YOLK: (28, 161), WRONG: (84, 171), WISH: (30, 165), LATCH: (70, 175), AXE: (122, 175), DROP: (34, 165)}
START = {KETTLE: (118, 155), BROLLY: (80, 161), YOLK: (28, 153), WRONG: (84, 163), WISH: (30, 157), LATCH: (70, 167), AXE: (122, 167), DROP: (34, 157)}
DESC = {
    KETTLE: "It's an old stone cellar, and it's got four walls of jam in it. The steps are warm. There's a red light from the coal hole, and past that there aren't any walls, there's only earth, and it's been pushed up from underneath. It's still moving.",
    BROLLY: "The walls are iron down here, and they're wet, and they're humming. There are shelves of drawers, and there's a year on each shelf. There's a round door at the end, and it's been barred, and there's a light going on and off behind it. It's raining in here, and it's raining upward.",
    YOLK: "It's a long way down, and it's where things end up. There's moss on everything, and there's a piece of shell as big as a door. There's another piece, further on. Something's been licking it. It's very quiet, and you can hear the nest creaking, right up above you.",
    WRONG: "They've drawn it on the floor in red. It's got a circle round it, and it's got five points, as they do. You count them again, to be sure. Somebody's rubbed a bit out with his sleeve, over in the corner, and then he's hoped for the best.",
    WISH: "It's a hole, and it's been chewed. Then there are ribs. They go up on both sides of you, as high as a church, and they've got tooth marks on them as far as anything could reach. There's a light in the biggest of the bones. It's gold, and it's warm, and you'd very much like to get closer to it.",
    LATCH: "It's a boarding house. There's a hall with a row of pegs, and there's a stair, and there's a lamp burning in the room at the top. The windows have been boarded from the inside. There are marks on the back of the front door, and they go all the way down to the floor.",
    AXE: "The ground's been cut open. It's one stroke, as long as a street and as straight as a rule, and the sides of it are glass. You're walking along the bottom. It's red down here, and it's shaking a little. It's been years, and there's still dust coming down.",
    DROP: "It's the lower temple, and it's dry. It's so dry that your lips crack. There's a font down here as well, as big as the one upstairs, and there's nothing in it but dust. There are people sitting along the walls with cups in their hands, and they've been sitting there for a very long time.",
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
        seed=1761,
        rooms={"The Cellar Steps": room(rect(106, 140, 130, 158, 2), "stone", edge=[]), "The Preserves": room(rect(44, 122, 90, 144, 2), "stone", edge=[("ip_barrel_stack", 3), ("ip_crates", 3)]), "The Coal Hole": room(rect(100, 82, 136, 114, 2), "coal", edge=[]),
               "The Old Well-Head": room(lobes((30, 88, 17, 16)), "stone", edge=[]), "Under the Floor": room(poly((34, 34), (52, 20), (92, 18), (112, 34), (106, 58), (80, 68), (48, 62)), "earth", edge=[("fe_nurse_log", 4)]), "_root": room(lobes((74, 42, 20, 13)), "root", **_bare)},
        links=[([(118, 148), (118, 158)], 13, "stone"), ([(118, 146), (118, 106)], 11, "stone"), ([(106, 104), (94, 114), (84, 126)], 9, "stone"), ([(50, 126), (38, 114), (32, 98)], 9, "stone"), ([(104, 90), (92, 74), (82, 58)], 13, "earth"), ([(34, 78), (42, 64), (54, 52)], 9, "earth")],
        pools=[(28, 90, 6, 5, 0)], water=(FE + "river_deep", .6, DW + "black_pond", .8), solid_pools=0.8,
        floors={"stone": (DW + "black_rock", 1.1), "coal": (DW + "black_rock", .6), "earth": (FE + "loam_roots", .62), "root": (WT + "wt_root_bark", .7)}, walls={"wall": (WT + "wt_root_bark", .26)}, glows=[("coal", (255, 140, 70), 3.0, .2)],
        bosses=[(118, 109, "The Fire She Left Lit"), (74, 42, "What's Come Up Under the House")], final="What's Come Up Under the House",
        dressing=[*each(4, ("ip_barrel_stack", 52, 128), ("ip_barrel_stack", 82, 128), ("fe_nurse_log", 48, 32), ("fe_nurse_log", 96, 52)), *each(3, ("ip_drawers", 66, 126), ("ip_drawers", 74, 126), ("fe_woodpile", 130, 88), ("fe_woodpile", 106, 108))], bits=[], chests=[(48, 138), (18, 96), (100, 30)],
    )
    # ============================================================================================ THE UMBRELLA STAND
    P[BROLLY] = dict(
        seed=1762,
        rooms={"The Wet Stair": room(rect(68, 148, 92, 164, 2), "stone", edge=[]), "The Lock Room": room(rect(52, 108, 108, 132, 3), "iron", edge=[("ab_storm_pillar", 5)]), "Nine Years, First Shelf": room(rect(14, 64, 38, 112, 2), "iron", edge=[("ip_drawers", 3)]), "Nine Years, Last Shelf": room(rect(122, 64, 146, 112, 2), "iron", edge=[("ip_drawers", 3)]),
               "The Storm Vault": room(poly((54, 24), (106, 24), (118, 40), (112, 68), (96, 78), (64, 78), (48, 68), (42, 40)), "stone", edge=[("ab_storm_pillar", 5)]), "_eye": room(lobes((80, 50, 22, 17)), "storm", **_bare)},
        links=[([(80, 156), (80, 164)], 13, "stone"), ([(80, 154), (80, 126)], 11, "stone"), ([(56, 120), (42, 112), (30, 104)], 9, "iron"), ([(104, 120), (118, 112), (130, 104)], 9, "iron"), ([(80, 112), (80, 70)], 13, "stone"), ([(26, 72), (34, 58), (50, 52)], 9, "stone"), ([(134, 72), (126, 58), (110, 52)], 9, "stone")],
        pools=[], floors={"stone": (CS + "marble_grid", .42), "iron": (SK + "ab_iron_plates", .56), "storm": (SK + "sk_storm_rock", .7)}, walls={"wall": (SK + "sk_storm_rock", .26)}, glows=[("storm", (150, 190, 255), 4.0, .24)],
        bosses=[(80, 120, "The Keeper of the Vault"), (80, 50, "The Storm They Locked Up")], final="The Storm They Locked Up",
        dressing=[*each(5, ("ab_storm_pillar", 60, 34), ("ab_storm_pillar", 100, 34)), *each(4, ("ip_drawers", 20, 76), ("ip_drawers", 20, 90), ("ip_drawers", 140, 76), ("ip_drawers", 140, 90), ("ab_chain_coil", 58, 126), ("cs_valve_wheel", 102, 114))], bits=[], chests=[(32, 108), (128, 108), (104, 66)],
    )
    # ============================================================================================ SUNNY SIDE
    P[YOLK] = dict(
        seed=1763,
        rooms={"The Bottom of the Drop": room(lobes((28, 144, 12, 10)), "rock", edge=[]), "The First Shell": room(lobes((54, 112, 17, 12)), "moss", edge=[("den_eggshell_pile", 3)]), "The Crow Trees": room(poly((96, 118), (138, 110), (150, 126), (138, 144), (104, 144)), "moss", edge=[("den_eggshell_pile", 3), ("fe_bone_pile", 3)]),
               "The Third and the Fourth": room(lobes((30, 64, 16, 14)), "moss", edge=[("den_eggshell_pile", 3)]), "The Soft Ground": room(lobes((104, 50, 36, 26), (128, 62, 15, 13)), "moss", edge=[("fe_bone_pile", 4)]), "_pale": room(lobes((104, 50, 19, 13)), "shell", **_bare)},
        links=[([(28, 144), (28, 156)], 11, "rock"), ([(32, 138), (46, 122)], 11, "rock"), ([(68, 116), (84, 126), (102, 130)], 9, "moss"), ([(44, 104), (32, 90), (30, 76)], 9, "moss"), ([(66, 104), (78, 84), (90, 68)], 13, "moss"), ([(42, 58), (58, 46), (74, 46)], 9, "moss"), ([(130, 114), (134, 92), (126, 72)], 9, "moss")],
        pools=[], floors={"rock": (DW + "black_rock", 1.0), "moss": (FE + "moss", .62), "shell": (SK + "sk_white_stone", .7)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("shell", (255, 236, 200), 3.0, .12)],
        bosses=[(50, 110, "The Egg-Eater"), (104, 50, "What Would Have Been the Fifth")], final="What Would Have Been the Fifth",
        dressing=[*each(5, ("den_eggshell_pile", 60, 106), ("den_eggshell_pile", 26, 58), ("den_eggshell_pile", 90, 40)), *each(4, ("fe_bone_pile", 116, 120), ("cs_bird_nest", 132, 136), ("sf_egg_cluster", 40, 68))], bits=[], chests=[(144, 128), (20, 70), (134, 56)],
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
        rooms={"The Lower Stair": room(rect(22, 144, 46, 160, 2), "stone", edge=[]), "The Robing Room": room(rect(14, 88, 40, 120, 2), "tile", edge=[("ip_vase", 2)]), "The Pilgrims' Hall": room(rect(66, 104, 134, 130, 3), "stone", edge=[("ip_vase", 2), ("gz_bronze_urn", 3)]),
               "The Dry Font": room(poly((62, 26), (80, 14), (112, 14), (130, 26), (136, 50), (122, 72), (70, 72), (56, 50)), "tile", edge=[("gz_bronze_urn", 4)]), "_bed": room(lobes((96, 44, 23, 17)), "dust", **_bare), "_crack": room(lobes((96, 44, 11, 7)), "black", **_bare)},
        links=[([(34, 152), (34, 162)], 13, "stone"), ([(72, 110), (56, 106), (36, 104)], 9, "stone"), ([(36, 138), (56, 126), (74, 118)], 11, "stone"), ([(96, 108), (96, 66)], 13, "stone"), ([(28, 94), (36, 72), (62, 54)], 9, "stone")],
        pools=[], floors={"stone": (CS + "marble_grid", .48), "tile": (CS + "blue_silver_paving", .5), "dust": (PL + "sorrow_gravel", .8), "black": (DW + "black_rock", .5)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("tile", (190, 215, 255), 1.6, .06)],
        bosses=[(76, 118, "The Last Priest of the Pouring"), (96, 44, "The Thirst Under the Hill")], final="The Thirst Under the Hill",
        dressing=[*each(5, ("sm_stone_column", 76, 110), ("sm_stone_column", 120, 110), ("sm_stone_column", 72, 32), ("sm_stone_column", 120, 32), ("sm_stone_column", 74, 62), ("sm_stone_column", 118, 62)), *each(3, ("ip_bench", 82, 124), ("ip_bench", 112, 124), ("ip_wardrobe", 20, 92)), *each(4, ("bbc_candelabra", 66, 48), ("bbc_candelabra", 126, 48))], bits=[], chests=[(18, 114), (128, 124), (112, 20)],
    )
    return P


TL, SU, SC = "Pale Root", "Cellar Stone, Shifting", "Coal Out of the Grate"
UP, GL, LM = "Rain That Never Fell", "Hailstone Beetle", "Vault Guard, Soaked Through"
SP, TO, EG = "Rot Out of a Broken Shell", "Bone-Picker Crow", "Shell-Backed Crab"
CH, HF, KB = "Chalk That Won't Rub Out", "Half of an Imp", "Knee of Something Bigger"
WG, SX, BG = "Marrow-Mad Gnawer", "Marrow-Sucker", "Living Gristle"
CT, MO, RT = "Fever Damp", "Corpse Moth", "Lodger Who Never Left"
RD, SH, TF = "Blood-Red Dust", "Echo of the Charge", "Lost Pilgrim"
RP, FL, GU = "Dust Where Water Was", "Dry-Mouthed Locust", "Pilgrim Who Drank Too Late"
TRASH = {
    KETTLE: [(118, 150, (SU, TL, SU, SC)), (66, 132, (TL, SU, SC, TL)), (110, 110, (SC, SU, TL, SU)), (32, 100, (TL, TL, SU, SC)), (88, 72, (SU, SC, TL, SC)), (46, 50, (SC, TL, SC, SU)), (96, 36, (SU, TL, SC, SU, TL))],
    BROLLY: [(80, 154, (UP, GL, UP, LM)), (62, 118, (GL, UP, LM, GL)), (98, 122, (LM, UP, GL, UP)), (26, 88, (GL, GL, UP, LM)), (134, 88, (UP, LM, GL, LM)), (80, 92, (LM, GL, LM, UP)), (60, 62, (UP, GL, LM, UP, GL))],
    YOLK: [(28, 146, (EG, TO, EG, SP)), (44, 116, (TO, EG, SP, TO)), (120, 128, (SP, EG, TO, EG)), (30, 66, (TO, TO, EG, SP)), (80, 82, (EG, SP, TO, SP)), (133, 94, (SP, TO, SP, EG)), (88, 58, (EG, TO, SP, EG, TO))],
    WRONG: [(84, 134, (HF, CH, HF, CH)), (32, 104, (CH, KB, HF, HF)), (136, 104, (HF, HF, CH, KB)), (26, 62, (KB, CH, CH, HF)), (142, 62, (CH, HF, KB, HF)), (62, 24, (HF, KB, CH, CH)), (106, 100, (KB, HF, CH, HF, CH))],
    WISH: [(30, 148, (WG, SX, WG, BG)), (34, 92, (SX, WG, BG, SX)), (32, 72, (BG, WG, SX, WG)), (76, 30, (SX, SX, WG, BG)), (72, 82, (WG, BG, SX, BG)), (110, 132, (BG, SX, BG, WG)), (136, 102, (WG, SX, BG, WG, SX))],
    LATCH: [(70, 156, (CT, MO, CT, RT)), (30, 142, (RT, CT, RT, MO)), (110, 142, (MO, CT, RT, CT)), (40, 73, (RT, RT, MO, CT)), (100, 73, (CT, RT, CT, MO)), (28, 46, (MO, RT, MO, RT)), (70, 62, (RT, CT, MO, RT, CT))],
    AXE: [(122, 160, (TF, RD, TF, SH)), (100, 118, (RD, TF, SH, RD)), (34, 132, (SH, TF, RD, TF)), (82, 86, (RD, RD, TF, SH)), (114, 52, (TF, SH, RD, SH)), (30, 90, (SH, RD, SH, TF)), (60, 58, (TF, RD, SH, TF, RD))],
    DROP: [(34, 150, (GU, RP, GU, FL)), (28, 104, (RP, GU, FL, RP)), (76, 120, (FL, GU, RP, GU)), (122, 118, (RP, RP, GU, FL)), (96, 86, (GU, FL, RP, FL)), (44, 66, (FL, RP, FL, GU)), (74, 42, (GU, RP, FL, GU, RP))],
}
SHADES = {KETTLE: .14, BROLLY: .14, YOLK: .1, WRONG: .2, WISH: .16, LATCH: .16, AXE: .16, DROP: .14}
