"""
Hand-built: the third eight mythic wings (docs/mythic_design.md, 24 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE RAISED HAND (150x164), Stromgarde Keep. Somebody was told to hold this room until he was relieved. It's a hand from above, held up flat: stop.
    The Wrist (1 the Garrison of One)    The Palm (2 the Hand That Held)    four Knuckles    The Thumb
THE WEDDING (160x166), the Widow's Lair. She's been married eleven times, and they were all done properly. It's a ring, with a stone in it.
    The Aisle, all the way round    The Claw (1 the Best Man)    The Stone (2 the First Husband)
THE HICCUP (140x172), the Plume's Throat. A volcano doesn't go off all at once. It works up to it. A row of bubbles in the rock, and each one's bigger.
    five bubbles; The Fourth (1 Old Reliable)    The Big One (2 the Next Eruption)
THE BURNED HERD (164x160), the Black Ordu. Ongar set fire to nine thousand horses, and they're still running. It's a horseshoe.
    The Near Heel    The Toe (1 the Grey Mare)    The Far Heel (2 the One They Were All Following)
THE TOY SHOP (140x174), Stratholme. The toymaker locked up on the last night, and he forgot to let the spring down. It's a jack-in-the-box, and it's open.
    The Box (1 the Doll Nobody Collected)    The Spring    Jack (2 The Toymaker's Masterpiece)
THE HAT (164x150), Ambermill Tower. The archmage kept a hat on the top shelf, and he never said why. You're in it.
    The Brim    The Band (1 the Rabbit)    The Point (2 What Was Reaching Back)
THE FIRST SNOWFLAKE (164x166), Vorgrun Hall. It fell before there was anybody to see it, and nobody's ever let it melt.
    six arms; The South Arm (1 the Snowman)    The Middle (2 the First Winter)
THE BROKEN HEART (164x160), Maraudon. Theradras had one, once. It's got a crack all the way down.
    The Tip (1 the Flower That Grew Anyway)    The Half That Was His    The Half That Was Hers (2 Grief, Wearing Her Face)
"""
import math

from tools.cave_kit import lobes, poly, rect, room

FIST, WEDDING, HICCUP, HERD = "Stromgarde Keep: The Raised Hand", "Widow's Lair: The Wedding", "The Plume's Throat: The Rising Chamber", "The Black Ordu: The Burned Herd"
TOYS, HAT, FLAKE, HEART = "Stratholme: The Toymaker's Workshop", "Ambermill Tower: The Sealed Study", "Vorgrun Hall: The First Snowflake", "Maraudon: The Broken Heart"
FLOORS = (FIST, WEDDING, HICCUP, HERD, TOYS, HAT, FLAKE, HEART)
OUTSIDE = {
    "Stromgarde Keep": ("Stromgarde Keep", (24, 110), (24, 115)),
    "Widow's Lair": ("Widow's Lair", (65, 6), (65, 11)),
    "The Plume's Throat": ("The Plume's Throat", (75, 22), (75, 27)),
    "The Black Ordu": ("The Black Ordu: The Kiln Below", (144, 88), (144, 93)),
    "Stratholme": ("Stratholme", (135, 27), (135, 32)),
    "Ambermill Tower": ("Ambermill Tower", (71, 3), (71, 8)),
    "Vorgrun Hall: The Frozen Deep": ("Vorgrun Hall: The Frozen Deep", (77, 66), (77, 71)),
    "Maraudon: Earth Song Falls": ("Maraudon: Earth Song Falls", (119, 15), (119, 20)),
}
SLUG = {FIST: "fist", WEDDING: "wedding", HICCUP: "hiccup", HERD: "herd", TOYS: "toys", HAT: "hat", FLAKE: "flake", HEART: "heart"}
SIZE = {FIST: (150, 164), WEDDING: (160, 166), HICCUP: (156, 172), HERD: (164, 160), TOYS: (156, 170), HAT: (160, 170), FLAKE: (164, 166), HEART: (164, 160)}
DOOR = {FIST: (78, 163), WEDDING: (80, 165), HICCUP: (130, 171), HERD: (30, 159), TOYS: (48, 169), HAT: (80, 169), FLAKE: (82, 165), HEART: (82, 159)}
START = {FIST: (78, 155), WEDDING: (80, 157), HICCUP: (130, 163), HERD: (30, 151), TOYS: (48, 161), HAT: (80, 161), FLAKE: (82, 157), HEART: (82, 151)}
DESC = {
    FIST: "There's a barricade made of beds. On the wall behind it somebody's written, 'HOLD UNTIL RELIEVED.' Under that he's written the date, and he's done that every day, and it goes all the way round the room.",
    WEDDING: "There's white silk over everything, and there's music. Somebody comes scuttling up with a list. \"Is it bride's side or groom's?\" She looks up at the ceiling, where the guests are hanging. \"There's more room on the groom's.\"",
    HICCUP: "It's the inside of the ridge, and it's the part that the fire hasn't got to yet. The walls are glass where it's been before. The floor lifts, about an inch, and it holds there, and then it goes down again. It's happening a bit more often than it was when you came in.",
    HERD: "You can smell smoke and wet grass. There's a sound that you think is thunder, and it isn't stopping. It's coming round again.",
    TOYS: "There's a bell over the door, and it rings. The shelves are all full, and it takes you a moment to see that every one of them's been turned to face the street. There's a card on the counter that says, 'Back in five minutes.' It's in a child's writing.",
    HAT: "It's the study that isn't on the plan of the tower. There's a fire laid, and there's a book open, and it's ten years' worth of dusty. A white dove goes over your head without making any noise. In the room at the end there's a circle on the floor, and the middle of it's missing.",
    FLAKE: "It's so quiet that you can hear yourself blink. The floor's one piece of ice, and there's a pattern in it. You follow a line of it with your foot, and it goes on for a long way, and every bit of it's the same.",
    HEART: "The stone's warm, and it's beating. There are flowers growing here, and nobody's ever watered them. There's a crack down the middle, and somebody's tried to push the two sides together. You can see the marks of her hands.",
}
MG, DW, PL, CS, SK, UF, AZ, NA = "moonglade/ground/mg_", "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "azshara/ground/az_", "mulgore/ground/"
CL, DM, FE, FT, DS = "cold_lands/ground/cl_", "dire_maul/ground/dm_", "feralas/ground/fe_", "frontier_town/ground/ft_", "desolace/ground/ds_"
_bare = dict(edge=[], bits=[])


def _arc(cx, cy, rx, ry, a, b, n=24):
    """Points along an ellipse from a to b degrees (0 is east, 90 is south)."""
    return [(round(cx + rx * math.cos(math.radians(a + (b - a) * i / n))), round(cy + ry * math.sin(math.radians(a + (b - a) * i / n)))) for i in range(n + 1)]


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE RAISED HAND
    fi = [("stv_arena_weapon_rack", 4), ("ip_barrel_stack", 3), ("ip_crates", 3), ("ip_bed_bunk", 5)]
    P[FIST] = dict(
        seed=1731,
        rooms={
            "The Wrist": room(rect(56, 118, 100, 158, 4), "flag", edge=fi), "The Palm": room(rect(30, 52, 118, 112, 12), "stone", edge=[("stv_arena_weapon_rack", 4), ("pl_knight_statue", 5), ("ip_barrel_stack", 3)]),
            "The First Knuckle": room(rect(30, 14, 50, 60, 8), "stone", edge=fi), "The Second Knuckle": room(rect(53, 8, 73, 60, 8), "stone", edge=fi), "The Third Knuckle": room(rect(76, 8, 96, 60, 8), "stone", edge=fi), "The Fourth Knuckle": room(rect(99, 14, 118, 60, 8), "stone", edge=fi),
            "The Thumb": room(poly((112, 70), (138, 58), (144, 74), (134, 98), (112, 108)), "flag", edge=[("ip_crates", 3), ("ip_barrel_stack", 3)]), "_red": room(rect(60, 72, 90, 96, 6), "red", **_bare), "_c1": room(lobes((12, 92, 7, 6)), "flag", **_bare),
        },
        links=[([(78, 124), (78, 104)], 13, "flag"), ([(36, 90), (14, 92)], 5, "flag")],
        pools=[], floors={"flag": (PL + "cobble_road", .8), "stone": (CS + "cellar_flags", .66), "red": (PL + "cathedral_runner", .7)}, walls={"wall": (DW + "rock_wall", .5)}, glows=[("red", (255, 180, 120), 2.4, .16)],
        bosses=[(78, 116, "The Garrison of One"), (75, 82, "The Hand That Held")], final="The Hand That Held",
        dressing=[*grid(("ip_bed_bunk",), 4, (64, 92), (128, 142)), *each(4, ("ip_crates", 68, 122), ("ip_crates", 88, 122), ("stv_war_banner", 46, 66), ("stv_war_banner", 102, 66), ("stv_war_banner", 46, 102), ("stv_war_banner", 102, 102), ("orc_brazier", 58, 70), ("orc_brazier", 92, 70)), *each(5, ("pl_knight_statue", 40, 30), ("pl_knight_statue", 108, 30))],
        bits=[], chests=[(12, 92), (63, 16), (134, 72)],
    )
    # ============================================================================================ THE WEDDING
    we = [("dw_web_cocoon", 4), ("cs_flower_arch", 5), ("mg_flower_hedge", 3), ("web_tangle", 4), ("ip_candelabra", 4)]
    P[WEDDING] = dict(
        seed=1732,
        rooms={
            "The Door": room(rect(66, 138, 94, 160, 4), "silk", edge=[("ip_candelabra", 4), ("mg_flower_hedge", 3)]), "The Claw": room(poly((64, 60), (96, 60), (90, 34), (70, 34)), "silk", **_bare),
            "The Stone": room(poly((58, 40), (102, 40), (122, 24), (110, 8), (50, 8), (38, 24)), "gem", edge=[("cs_crystal_burst", 4), ("ip_candelabra", 4), ("dw_web_cocoon", 4)]),
            "The Groom's Side": room(lobes((25, 98, 17, 18)), "silk", edge=[("dw_web_cocoon", 4), ("dw_web_cocoon", 4), ("ip_bench", 2)]), "The Bride's Side": room(lobes((135, 98, 17, 18)), "silk", edge=[("ip_bench", 2), ("mg_flower_hedge", 3), ("dw_egg_sacs", 3)]),
            "_cake": room(lobes((80, 24, 14, 8)), "runner", **_bare), "_c1": room(lobes((12, 142, 7, 6)), "silk", **_bare), "_c2": room(lobes((148, 142, 7, 6)), "silk", **_bare),
        },
        links=[(_arc(80, 98, 55, 44, 0, 360, 40), 17, "silk"), (_arc(80, 98, 55, 44, 0, 360, 40), 7, "runner"), ([(80, 60), (80, 50)], 13, "silk"), ([(80, 146), (80, 140)], 13, "silk"), ([(38, 130), (16, 141)], 5, "silk"), ([(122, 130), (144, 141)], 5, "silk")],
        pools=[], floors={"silk": (DW + "web_floor", .95), "runner": (CS + "carpet_silver", .8), "gem": (CS + "amethyst_bed", .8)}, walls={"wall": (DW + "black_rock", .5)}, glows=[("gem", (210, 170, 255), 3.4, .28), ("runner", (235, 235, 255), 1.4, .08)],
        bosses=[(80, 50, "The Best Man, Who's Next"), (80, 22, "The First Husband")], final="The First Husband",
        dressing=[*ring("cs_flower_arch", 5, 80, 98, 55, 44, (60, 120, 200, 340)), *each(4, ("banquet_table", 62, 28), ("banquet_table", 98, 28)), *each(4, ("dw_web_cocoon", 22, 90), ("dw_web_cocoon", 30, 106), ("dw_web_cocoon", 18, 104))],
        bits=[], chests=[(12, 142), (148, 142), (116, 22)],
    )
    # ============================================================================================ THE HICCUP
    hi = [("rf_steam_vent", 4), ("st_pumice_pile", 3), ("rf_lava_stalagmite", 4), ("rf_steam_vent", 4)]
    P[HICCUP] = dict(
        seed=1733,
        rooms={"The Vent": room(lobes((130, 154, 10, 10)), "ash", edge=[]), "The Glass Gallery": room(poly((60, 112), (110, 104), (116, 124), (66, 134)), "glass", edge=[]), "The Blind Flue": room(lobes((26, 118, 13, 11), (20, 104, 9, 10)), "ash", edge=[]), "The Cinder Shelf": room(lobes((136, 74, 11, 13)), "ash", edge=[]), "The Chamber": room(lobes((72, 44, 42, 29), (44, 56, 15, 13), (102, 54, 15, 13)), "ash", edge=[]), "_crust": room(lobes((72, 42, 24, 15)), "hot", **_bare)},
        links=[([(130, 154), (130, 166)], 11, "ash"), ([(130, 150), (126, 136), (108, 118)], 11, "ash"), ([(68, 122), (36, 120)], 9, "ash"), ([(108, 110), (128, 96), (136, 80)], 9, "ash"), ([(82, 110), (80, 90), (74, 68)], 13, "ash"), ([(20, 100), (26, 78), (42, 62)], 7, "ash"), ([(132, 66), (118, 56)], 9, "ash")],
        pools=[(98, 32, 7, 5, 0), (48, 34, 6, 4, 0), (72, 42, 6, 4, 0)], water=(UF + "molten_crust", 1.0, UF + "hot_iron", .9), solid_pools=True,
        floors={"ash": (DW + "black_rock", 1.0), "glass": (DW + "black_glass", .9), "hot": (DW + "black_rock", .7)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("hot", (255, 120, 50), 6.0, .4), ("glass", (255, 170, 110), 1.8, .1)],
        bosses=[(127, 139, "The Geyser Under the Ridge"), (72, 54, "The Next Eruption")], final="The Next Eruption",
        dressing=[*each(4, ("rf_lava_stalagmite", 52, 66), ("rf_lava_stalagmite", 96, 62), ("rf_steam_vent", 74, 120), ("rf_steam_vent", 98, 114), ("rf_steam_vent", 24, 112), ("rf_lava_stalagmite", 138, 66)), *each(3, ("bbc_rubble", 124, 160), ("rf_fallen_pillar", 30, 124))], bits=[], chests=[(20, 100), (140, 78), (108, 48)],
    )
    # ============================================================================================ THE BURNED HERD
    he = [("dw_horse_skeleton", 4), ("nb_nine_banners", 5), ("bh_burnt_yurt", 5), ("orc_brazier", 4)]
    shoe = [(30, 146), (22, 116), (20, 84), (28, 54), (50, 32), (82, 24), (114, 32), (136, 54), (144, 84), (142, 116), (134, 142)]
    P[HERD] = dict(
        seed=1734,
        rooms={
            "The Near Heel": room(rect(14, 128, 50, 156, 6), "grass", edge=he), "The Toe": room(lobes((82, 26, 26, 17)), "burnt", edge=[("nb_nine_banners", 5), ("orc_brazier", 4)]), "The Far Heel": room(rect(110, 116, 154, 154, 9), "burnt", edge=he),
            "The Long Run": room(lobes((22, 86, 12, 26)), "grass", **_bare), "The Turn for Home": room(lobes((143, 84, 12, 26)), "burnt", **_bare), "_nail1": room(lobes((58, 74, 7, 6)), "burnt", **_bare), "_nail2": room(lobes((106, 74, 7, 6)), "burnt", **_bare),
        },
        links=[(shoe, 24, "grass"), (shoe, 9, "track"), ([(32, 78), (56, 74)], 5, "burnt"), ([(132, 78), (108, 74)], 5, "burnt")],
        pools=[], floors={"grass": (PL + "grass_ash", .95), "track": (NA + "mu_hoof_trail", .85), "burnt": (NA + "mu_pyre_ash", .9)}, walls={"wall": (DW + "black_rock", .5)}, glows=[("track", (255, 140, 70), 2.0, .14)],
        bosses=[(82, 26, "The Grey Mare, Still Smoking"), (132, 134, "The One They Were All Following")], final="The One They Were All Following",
        dressing=[*each(4, ("dw_horse_skeleton", 16, 100), ("dw_horse_skeleton", 40, 42), ("dw_horse_skeleton", 124, 42), ("dw_horse_skeleton", 150, 100), ("cv_saddle_pile", 20, 136), ("cv_saddle_pile", 14, 76), ("dw_horse_skeleton", 30, 64), ("dw_horse_skeleton", 132, 60)), *each(6, ("bh_burnt_yurt", 16, 112), ("bh_burnt_yurt", 60, 24), ("bh_burnt_yurt", 106, 24), ("bh_burnt_yurt", 149, 74)), *each(5, ("nb_nine_banners", 118, 124), ("nb_nine_banners", 146, 124), ("nb_nine_banners", 118, 146), ("nb_nine_banners", 146, 146))],
        bits=[("dw_bone_heap", 1)], chests=[(58, 74), (106, 74), (150, 138)],
    )
    # ============================================================================================ THE TOY SHOP
    to = [("ip_bookcase", 4), ("pl_darrowshire_doll", 2), ("ff_toy_bird", 2), ("ip_drawers", 3), ("ip_music_box", 2)]
    spring = [(70, 128), (70, 116), (96, 108), (44, 98), (96, 88), (44, 78), (70, 68)]
    P[TOYS] = dict(
        seed=1735,
        rooms={"The Shop Front": room(rect(24, 140, 72, 162, 3), "wood", edge=[]), "The Doll Room": room(rect(18, 90, 50, 114, 3), "rug", edge=[]), "The Paint Shop": room(rect(88, 112, 122, 134, 3), "painted", edge=[]), "The Long Bench": room(rect(66, 70, 134, 92, 3), "wood", edge=[]), "The Clockwork Room": room(rect(60, 18, 124, 54, 4), "spring", edge=[]), "_rug": room(rect(36, 146, 60, 158, 3), "rug", **_bare), "_bed": room(rect(82, 28, 102, 42, 2), "red", **_bare)},
        links=[([(48, 156), (48, 164)], 13, "wood"), ([(46, 146), (42, 126), (36, 108)], 11, "wood"), ([(34, 100), (36, 82), (58, 80), (76, 82)], 11, "wood"), ([(46, 104), (72, 110), (92, 122)], 9, "wood"), ([(108, 116), (108, 88)], 9, "wood"), ([(94, 76), (92, 50)], 13, "spring")],
        pools=[], floors={"wood": (CS + "inn_planks", .62), "painted": (CS + "glazed_tiles", .55), "red": (CS + "patchwork_rugs", .6), "rug": (CS + "patchwork_rugs", .46), "spring": (SK + "ab_iron_plates", .8)}, walls={"wall": (DW + "rock_wall", .45)},
        glows=[("red", (255, 200, 140), 2.4, .16), ("spring", (190, 210, 255), 1.6, .1)],
        bosses=[(42, 126, "The Doll Nobody Collected"), (92, 34, "The Toymaker's Masterpiece")], final="The Toymaker's Masterpiece",
        dressing=[*each(4, ("ip_bookcase", 30, 143), ("ip_bookcase", 66, 143), ("ip_bookcase", 24, 93), ("ip_bookcase", 34, 93), ("ip_bookcase", 44, 93), ("sk_giant_gear", 66, 24), ("sk_giant_gear", 118, 24), ("sk_giant_gear", 118, 48)), *each(3, ("ip_shop_counter", 62, 152), ("ip_desk", 76, 74), ("ip_desk", 92, 74), ("ip_desk", 124, 74), ("vot_training_dummy", 94, 116), ("vot_training_dummy", 116, 116), ("vot_training_dummy", 116, 130)), *each(2, ("ff_toy_bird", 100, 88), ("ip_music_box", 24, 110)), *each(4, ("ip_candelabra", 76, 26))],
        bits=[], chests=[(26, 106), (116, 124), (68, 46)],
    )
    # ============================================================================================ THE HAT
    ha = [("ip_wardrobe", 4), ("ip_candelabra", 4), ("cs_floating_books", 3), ("ip_drawers", 3)]
    P[HAT] = dict(
        seed=1736,
        rooms={"The Landing": room(rect(68, 148, 92, 162, 2), "silk", edge=[]), "The Library": room(rect(48, 92, 112, 126, 3), "silk", edge=[]), "The Bedchamber": room(rect(14, 94, 38, 118, 3), "band", edge=[]), "The Workshop": room(rect(122, 94, 146, 118, 3), "silk", edge=[]), "The Observatory": room(lobes((80, 44, 36, 30)), "star", edge=[]), "_circle": room(lobes((80, 44, 15, 13)), "gold", **_bare), "_hole": room(lobes((80, 44, 7, 6)), "band", **_bare)},
        links=[([(80, 154), (80, 164)], 13, "silk"), ([(80, 152), (80, 118)], 11, "silk"), ([(34, 106), (54, 106)], 9, "silk"), ([(106, 106), (126, 106)], 9, "silk"), ([(80, 100), (80, 62)], 13, "star"), ([(26, 98), (30, 76), (52, 58)], 7, "star"), ([(134, 98), (130, 76), (108, 58)], 7, "star")],
        pools=[], floors={"silk": (CS + "violet_flagstones", .6), "band": (PL + "cathedral_runner", .6), "star": (CS + "star_tiles", .58), "gold": (CS + "star_tiles", .85)}, walls={"wall": (SK + "sk_storm_rock", .35)}, glows=[("star", (170, 170, 255), 2.4, .14), ("gold", (190, 190, 255), 3.0, .2)],
        bosses=[(80, 137, "The Archmage's Familiar"), (80, 44, "What Was Reaching Back")], final="What Was Reaching Back",
        dressing=[*grid("ip_bookcase", 4, (54, 64, 96, 106), (97,)), *each(5, ("cs_orrery", 56, 34), ("cs_orrery", 104, 34)), *each(3, ("cs_floating_books", 60, 118), ("cs_floating_books", 100, 118), ("ip_washstand", 20, 98), ("ip_trunk", 33, 98)), *each(4, ("ip_wardrobe", 18, 112), ("ip_desk", 134, 98), ("ip_candelabra", 72, 152), ("ip_candelabra", 88, 152), ("cs_crystal_birdcage", 140, 112)), *each(4, ("ip_candelabra", 62, 58), ("ip_candelabra", 98, 58))],
        bits=[], chests=[(28, 112), (128, 112), (104, 46)],
    )
    # ============================================================================================ THE FIRST SNOWFLAKE
    sn = [("ashx_icicle_pillar", 5), ("ud_ice_stalagmites", 4), ("ps_snow_boulder", 3), ("ashx_ice_stalagmites", 4)]
    arms, twigs, tips = [], [], {}
    for i, a in enumerate((90, 30, 150, 210, 330, 270)):
        at = lambda r, d=0, a=a: (round(82 + r * math.cos(math.radians(a)) - d * math.sin(math.radians(a))), round(82 + r * .92 * math.sin(math.radians(a)) + d * math.cos(math.radians(a))))  # noqa: E731
        arms.append(([at(12), at(66)], 13, "ice"))
        if i:
            twigs += [([at(38), at(54, 18)], 8, "ice"), ([at(38), at(54, -18)], 8, "ice")]
            tips[f"_t{i}"] = room(lobes((*at(66), 10, 8)), "ice", **_bare)
    P[FLAKE] = dict(
        seed=1737,
        rooms={"The South Arm": room(lobes((82, 146, 17, 13)), "snow", edge=sn), "The Middle": room(lobes((82, 82, 27, 23)), "ice", edge=sn), "The North Arm": room(lobes((82, 20, 12, 10)), "snow", edge=sn), **tips, "_heart": room(lobes((82, 82, 13, 11)), "blue", **_bare)},
        links=arms + twigs, pools=[],
        floors={"snow": (CL + "snow_wind", .72), "ice": (CL + "river_ice", .72), "blue": (CL + "glacier_ice", .82)}, walls={"wall": (CL + "glacier_wall", .42)}, glows=[("blue", (170, 215, 255), 4.0, .3), ("ice", (170, 210, 255), 1.2, .08)],
        bosses=[(82, 116, "The Snowman, Nine Thousand Years Old"), (82, 80, "The First Winter")], final="The First Winter",
        dressing=[*ring("ashx_icicle_pillar", 5, 82, 82, 21, 17, (0, 60, 120, 180, 240, 300)), *each(3, ("ps_snow_boulder", 72, 150), ("ps_snow_boulder", 94, 142))],
        bits=[], chests=[(82, 18), (138, 52), (26, 112)],
    )
    # ============================================================================================ THE BROKEN HEART
    hr = [("cs_flower_arch", 5), ("sk_bellflowers", 3), ("mg_flower_hedge", 3), ("sk_vine_column", 6), ("cv_giant_flower", 4)]
    P[HEART] = dict(
        seed=1738,
        rooms={
            "The Tip": room(poly((66, 130), (98, 130), (92, 156), (72, 156)), "moss", edge=[("mg_flower_hedge", 3), ("sk_bellflowers", 3)]),
            "The Half That Was His": room(poly((72, 134), (28, 96), (10, 62), (14, 32), (34, 16), (58, 18), (70, 32), (62, 52), (76, 70), (62, 94), (76, 116)), "moss", edge=hr),
            "The Half That Was Hers": room(poly((98, 124), (134, 96), (154, 62), (150, 32), (130, 16), (106, 18), (90, 34), (82, 54), (96, 72), (82, 96), (94, 114)), "stone", edge=[("cs_crystal_dark", 4), ("ds_desert_spring", 4), ("sk_crystal_dim", 4)]),
            "_his": room(lobes((36, 48, 15, 11)), "petal", **_bare), "_hers": room(lobes((122, 50, 17, 13)), "dark", **_bare), "_c1": room(lobes((14, 122, 7, 6)), "moss", **_bare), "_c2": room(lobes((150, 122, 7, 6)), "stone", **_bare),
        },
        links=[([(56, 30), (84, 34), (108, 32)], 11, "moss"), ([(34, 104), (16, 120)], 5, "moss"), ([(130, 102), (148, 120)], 5, "stone")],
        pools=[(28, 72, 7, 5, 0), (136, 74, 6, 4, 0)], water=(CS + "pebble_stream", .8, CS + "violet_pool", .7), solid_pools=0.8,
        floors={"moss": (FE + "moss", .8), "petal": (MG + "petal_carpet", .9), "stone": (CS + "violet_rubble", .72), "dark": (CS + "amethyst_gravel", .72)}, walls={"wall": (DW + "root_soil", .5)}, glows=[("petal", (255, 180, 210), 2.6, .2), ("dark", (200, 140, 255), 3.0, .26)],
        bosses=[(82, 126, "The Flower That Grew Anyway"), (122, 50, "Grief, Wearing Her Face")], final="Grief, Wearing Her Face",
        dressing=[*ring("sk_bellflowers", 3, 36, 48, 18, 14, (0, 60, 120, 180, 240, 300)), *each(5, ("cs_flower_arch", 50, 90), ("sk_vine_column", 24, 34))],
        bits=[], chests=[(14, 122), (150, 122), (140, 34)],
    )
    return P


SW, OE, OH = "Soldier Who Never Heard", "Orders, Eleven Years Old", "Hound at the Foot of the Bed"
GB, UW_, FG = "Guest on the Bride's Side", "Usher With a List", "Bridesmaid, Eight Legs"
BJ, AS, HRK = "Burst of Flame", "Ember From Below", "Rising Slag"
HS, HBY, HF = "Horse Made of Smoke", "Herder Who Went Back for Them", "Horsefly the Size of a Dog"
WS, SB, ST = "Wind-Up Soldier", "Unfinished Bear", "Loose Clockwork"
DV, CA, GA = "White Dove, Hollow-Eyed", "Torn Page", "Echo of an Apprentice"
KS, DR, IM = "Kharad Who Sat Down for a Minute", "Draught From Under the Door", "Ice With a Grudge"
SL, LN, VW = "Stone That Was Fond of Him", "Little Light With No Keeper", "Vine That Won't Let Go"
TRASH = {
    FIST: [(78, 142, (SW, SW, OE, SW)), (44, 88, (SW, OE, OH, SW)), (106, 88, (OH, SW, OH, OE)), (40, 40, (SW, SW, OE, OH)), (63, 34, (OE, OE, SW, SW)), (86, 34, (OH, SW, SW, OE)), (108, 40, (SW, OE, SW, OH, SW))],
    WEDDING: [(80, 144, (UW_, GB, GB, FG)), (36, 120, (GB, FG, GB, UW_)), (124, 120, (FG, FG, GB, UW_)), (28, 94, (GB, UW_, GB, FG)), (132, 94, (UW_, FG, GB, GB)), (46, 66, (FG, GB, FG, UW_)), (114, 66, (GB, GB, UW_, FG, FG))],
    HICCUP: [(130, 156, (BJ, AS, BJ, HRK)), (98, 118, (AS, BJ, HRK, AS)), (72, 122, (HRK, BJ, AS, BJ)), (26, 114, (BJ, BJ, HRK, AS)), (136, 76, (AS, HRK, AS, BJ)), (80, 86, (HRK, AS, BJ, AS)), (44, 56, (BJ, AS, HRK, BJ, AS))],
    HERD: [(28, 134, (HBY, HS, HF, HF)), (22, 104, (HS, HS, HBY, HS)), (24, 66, (HF, HS, HF, HBY)), (52, 32, (HS, HBY, HS, HS)), (112, 32, (HS, HF, HS, HBY)), (142, 66, (HBY, HBY, HS, HF)), (144, 100, (HS, HS, HF, HBY, HS))],
    TOYS: [(56, 152, (WS, WS, SB, ST)), (32, 102, (ST, WS, WS, SB)), (44, 82, (SB, ST, WS, WS)), (104, 124, (ST, ST, WS, SB)), (78, 82, (WS, ST, SB, WS)), (122, 82, (SB, WS, ST, WS)), (92, 60, (ST, SB, WS, ST, WS))],
    HAT: [(80, 158, (DV, CA, DV, GA)), (68, 112, (CA, CA, DV, GA)), (96, 110, (DV, GA, DV, CA)), (26, 106, (GA, CA, GA, DV)), (134, 106, (CA, DV, CA, GA)), (80, 78, (GA, DV, CA, DV)), (60, 40, (CA, GA, CA, DV, GA))],
    FLAKE: [(82, 140, (IM, DR, IM, DR)), (112, 96, (DR, KS, IM, DR)), (52, 96, (KS, IM, DR, IM)), (128, 108, (IM, IM, KS, DR)), (36, 108, (DR, DR, IM, KS)), (128, 58, (KS, KS, IM, DR)), (36, 58, (IM, DR, KS, IM)), (82, 36, (KS, IM, KS, DR, IM))],
    HEART: [(56, 104, (VW, LN, VW, SL)), (34, 82, (LN, VW, LN, SL)), (30, 34, (SL, VW, LN, VW)), (72, 32, (SL, SL, VW, LN)), (134, 82, (SL, LN, SL, VW)), (108, 98, (LN, SL, VW, SL, LN))],
}
SHADES = {FIST: .2, WEDDING: .18, HICCUP: .2, HERD: .2, TOYS: .16, HAT: .16, FLAKE: .06, HEART: .12}
