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

FIST, WEDDING, HICCUP, HERD = "Stromgarde Keep: The Held Gate", "Widow's Lair: The Husbands' Gallery", "The Plume's Throat: The Rising Chamber", "The Black Ordu: The Burned Herd"
TOYS, HAT, FLAKE, HEART = "Stratholme: The Toymaker's Workshop", "Ambermill Tower: The Sealed Study", "Vorgrun Hall: Where Winter Started", "Maraudon: Zaetar's Grave"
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
SIZE = {FIST: (150, 178), WEDDING: (176, 160), HICCUP: (156, 172), HERD: (176, 160), TOYS: (156, 170), HAT: (160, 170), FLAKE: (170, 170), HEART: (170, 164)}
DOOR = {FIST: (120, 177), WEDDING: (24, 159), HICCUP: (130, 171), HERD: (24, 159), TOYS: (48, 169), HAT: (80, 169), FLAKE: (144, 169), HEART: (24, 163)}
START = {FIST: (120, 169), WEDDING: (24, 151), HICCUP: (130, 163), HERD: (24, 151), TOYS: (48, 161), HAT: (80, 161), FLAKE: (144, 161), HEART: (24, 155)}
DESC = {
    FIST: "There's a guardroom, and it's been swept. There are twelve helmets on twelve pegs. On the wall somebody's written, 'HOLD UNTIL RELIEVED,' and he's put the date under it, every day, and it goes all the way round the room and out of the door. There's a step on the stair behind you.",
    WEDDING: "It's a long gallery, curving away into the dark, and it's been hung with white silk from one end to the other. There's an alcove every few yards. There's a man in each of them, wrapped up to the chin, in his best coat. Somebody's combed their hair.",
    HICCUP: "It's the inside of the ridge, and it's the part that the fire hasn't got to yet. The walls are glass where it's been before. The floor lifts, about an inch, and it holds there, and then it goes down again. It's happening a bit more often than it was when you came in.",
    HERD: "It was a camp, and there were horse lines, and it's all burned. The ground's still warm. There's a dry river on the far side with hoofprints going down into it, thousands of them, and none coming out. There's a sound that you think is thunder, and it's coming round again.",
    TOYS: "There's a bell over the door, and it rings. The shelves are all full, and it takes you a moment to see that every one of them's been turned to face the street. There's a card on the counter that says, 'Back in five minutes.' It's in a child's writing.",
    HAT: "It's the study that isn't on the plan of the tower. There's a fire laid, and there's a book open, and it's ten years' worth of dusty. A white dove goes over your head without making any noise. In the room at the end there's a circle on the floor, and the middle of it's missing.",
    FLAKE: "It's so quiet that you can hear yourself blink. There's a hall, and there's a watchman's bench, and then the wall stops and there's snow. It's under a mountain, and there's a sky. There's a small light a long way out on the ice, and it's been snowing in the one place since before there was weather.",
    HEART: "It's a cave with a grave in it. There are flowers all over the mound, and nobody's ever watered them. The stone all round it's been pressed out of shape, by somebody's hands, and there are two long hollows in the floor where she knelt. The walls are wet. It tastes of salt.",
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
        rooms={"The Broken Stair": room(rect(106, 154, 132, 170, 2), "stone", edge=[]), "The Guardroom": room(rect(78, 112, 134, 136, 2), "stone", edge=[]), "The Bunk Room": room(rect(16, 116, 48, 140, 2), "wood", edge=[]), "The First Barricade": room(rect(36, 84, 112, 98, 2), "stone", edge=[]), "The Throne Undercroft": room(rect(26, 16, 124, 66, 4), "marble", edge=[]), "_dais": room(rect(54, 20, 96, 36, 2), "royal", **_bare)},
        links=[([(120, 162), (120, 172)], 13, "stone"), ([(120, 158), (118, 130)], 11, "stone"), ([(84, 126), (42, 128)], 9, "wood"), ([(100, 118), (100, 92)], 11, "stone"), ([(48, 90), (48, 58)], 13, "marble")],
        pools=[], floors={"stone": (CS + "sandstone_paving", .5), "wood": (CS + "library_wood", .56), "marble": (CS + "marble_grid", .55), "royal": (PL + "cathedral_runner", .62)}, walls={"wall": (DW + "rock_wall", .36)}, glows=[("royal", (255, 200, 140), 2.4, .14)],
        bosses=[(120, 144, "The Garrison of One"), (76, 40, "The Stone King of Arathor")], final="The Stone King of Arathor",
        dressing=[*each(3, ("md_bed_left", 22, 120), ("md_bed_left", 32, 120), ("md_bed_left", 42, 120), ("md_bed_left", 22, 134), ("md_bed_left", 32, 134), ("md_bed_pile", 66, 86), ("md_bed_pile", 78, 94), ("crate_stack", 60, 94), ("crate_stack", 84, 86)), *each(4, ("stv_arena_weapon_rack", 84, 116), ("stv_arena_weapon_rack", 128, 116), ("fe_statue_head", 106, 54), ("sk_toppled_statue", 40, 28), ("broken_column", 110, 28)), *each(6, ("sm_stone_column", 36, 56), ("sm_stone_column", 62, 56), ("sm_stone_column", 90, 56)), *each(5, ("dm_throne", 75, 23))], bits=[], chests=[(44, 134), (106, 92), (118, 22)],
    )
    # ============================================================================================ THE WEDDING
    we = [("dw_web_cocoon", 4), ("cs_flower_arch", 5), ("mg_flower_hedge", 3), ("web_tangle", 4), ("ip_candelabra", 4)]
    P[WEDDING] = dict(
        seed=1732,
        rooms={"The Threshold": room(lobes((24, 142, 10, 10)), "rock", edge=[]), **{f"_n{i}": room(lobes((x, y, 7, 6)), "silk", **_bare) for i, (x, y) in enumerate(((20, 74), (34, 46), (62, 26), (96, 20), (128, 30), (152, 52), (156, 82)))}, "The Hanging Garden": room(lobes((96, 124, 20, 13), (112, 116, 12, 10)), "silk", edge=[]), "The Marriage Bed": room(lobes((92, 76, 24, 19), (78, 70, 12, 11), (106, 82, 12, 11)), "silk", edge=[]), "_old": room(lobes((92, 76, 11, 8)), "rock", **_bare)},
        links=[([(24, 142), (24, 154)], 11, "rock"), ([(24, 140), (34, 122), (32, 104)], 11, "rock"), (_arc(92, 82, 60, 48, 168, 270, 16), 11, "rock"), (_arc(92, 82, 58, 48, 270, 378, 16), 11, "rock"), ([(20, 74), (32, 80)], 7, "silk"), ([(34, 46), (46, 56)], 7, "silk"), ([(62, 26), (68, 38)], 7, "silk"), ([(96, 20), (96, 34)], 7, "silk"), ([(128, 30), (122, 42)], 7, "silk"), ([(152, 52), (140, 60)], 7, "silk"), ([(156, 82), (148, 84)], 7, "silk"), ([(146, 98), (134, 114), (114, 120)], 11, "rock"), ([(94, 118), (92, 92)], 11, "silk")],
        pools=[], floors={"rock": (DW + "black_rock", .95), "silk": ("tallows/ground/kw_silver_moss", .8)}, walls={"wall": (DW + "rock_wall", .28)}, glows=[("silk", (220, 230, 255), 2.4, .14)],
        bosses=[(33, 114, "The Twelfth Suitor"), (92, 76, "The First Husband")], final="The First Husband",
        dressing=[*each(4, ("dw_web_cocoon", 19, 72), ("dw_web_cocoon", 33, 43), ("dw_web_cocoon", 61, 23), ("dw_web_cocoon", 97, 17), ("dw_web_cocoon", 130, 27), ("dw_web_cocoon", 155, 49), ("dw_web_cocoon", 160, 82)), *each(5, ("dw_web_mass", 88, 128), ("dw_web_mass", 114, 112), ("dw_web_mass", 74, 66), ("dw_web_mass", 110, 86)), *each(3, ("dw_egg_sacs", 106, 126), ("ip_trunk", 30, 144), ("dw_egg_sacs", 82, 84))], bits=[], chests=[(62, 28), (150, 54), (84, 120)],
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
        rooms={"The Broken Gate": room(lobes((24, 142, 11, 9)), "ash", edge=[]), "The Horse Lines": room(poly((18, 74), (66, 66), (72, 104), (22, 112)), "ash", edge=[]), "The Burned Camp": room(lobes((66, 32, 24, 14), (48, 36, 12, 10)), "ember", edge=[]), "The Foaling Pen": room(lobes((112, 128, 17, 11)), "grass", edge=[]), "The Dry River": room(poly((112, 20), (138, 14), (160, 40), (164, 84), (150, 108), (124, 102), (118, 70), (104, 44)), "sand", edge=[]), "_bed": room(poly((124, 28), (136, 26), (148, 52), (150, 86), (138, 92), (132, 62)), "pale", **_bare)},
        links=[([(24, 142), (24, 154)], 11, "ash"), ([(24, 140), (34, 124), (38, 104)], 11, "ash"), ([(52, 74), (54, 54), (60, 40)], 11, "ash"), ([(84, 32), (100, 28), (116, 32)], 11, "sand"), ([(66, 88), (92, 82), (122, 76)], 13, "ash"), ([(62, 100), (80, 118), (100, 126)], 9, "grass"), ([(124, 122), (138, 112), (140, 98)], 9, "grass")],
        pools=[], floors={"ash": (DW + "black_rock", 1.0), "ember": (UF + "molten_crust", .42), "grass": (NA + "mu_red_grass", .62), "sand": (CS + "gold_sand", .5), "pale": (CS + "gold_sand", .7)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("ember", (255, 120, 50), 4.0, .24), ("pale", (230, 220, 200), 2.0, .1)],
        bosses=[(33, 122, "The Grey Mare, Still Smoking"), (136, 56, "The One They Were All Following")], final="The One They Were All Following",
        dressing=[*each(4, ("bh_burnt_yurt", 52, 30), ("bh_burnt_yurt", 72, 28), ("bh_burnt_yurt", 82, 38), ("dw_horse_skeleton", 30, 82), ("dw_horse_skeleton", 46, 78), ("dw_horse_skeleton", 60, 98), ("dw_horse_skeleton", 146, 40), ("dw_horse_skeleton", 128, 92), ("nb_nine_banners", 62, 42)), *each(3, ("dw_bone_heap", 104, 130), ("dw_bone_heap", 156, 72), ("fe_bone_pile", 34, 100))], bits=[], chests=[(44, 36), (120, 132), (156, 94)],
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
        rooms={"The Small Door": room(rect(132, 148, 156, 162, 2), "stone", edge=[]), "The Watch Hall": room(rect(96, 104, 156, 128, 3), "stone", edge=[]), "The Singers' Bench": room(rect(140, 54, 160, 86, 3), "stone", edge=[]), "The Drift": room(lobes((50, 124, 26, 15), (30, 114, 14, 12)), "snow", edge=[]), "The Open Sky": room(lobes((70, 48, 44, 32), (42, 60, 16, 14), (100, 38, 16, 14)), "snow", edge=[]), "_ice": room(lobes((70, 48, 24, 17)), "ice", **_bare), "_first": room(lobes((70, 48, 7, 5)), "light", **_bare)},
        links=[([(144, 154), (144, 164)], 13, "stone"), ([(144, 152), (144, 122)], 11, "stone"), ([(150, 108), (150, 82)], 9, "stone"), ([(102, 116), (70, 122)], 11, "snow"), ([(110, 108), (104, 86), (88, 66)], 13, "snow"), ([(28, 106), (30, 84), (42, 66)], 9, "snow")],
        pools=[], floors={"stone": (CS + "marble_grid", .5), "snow": (CL + "snow_wind", .85), "ice": (CL + "river_ice", .95), "light": (CL + "river_ice", .9)}, walls={"wall": (CL + "river_ice", .24)}, glows=[("light", (220, 240, 255), 7.0, .26), ("ice", (190, 220, 255), 3.0, .16)],
        bosses=[(144, 138, "The Watcher in the Snow"), (70, 44, "The First Winter")], final="The First Winter",
        dressing=[*each(6, ("ashx_icicle_pillar", 104, 108), ("ashx_icicle_pillar", 128, 108), ("ashx_icicle_pillar", 44, 36), ("ashx_icicle_pillar", 98, 58)), *each(4, ("ps_snow_boulder", 40, 122), ("ps_snow_boulder", 62, 130), ("ps_snow_boulder", 90, 28), ("sm_stone_column", 146, 58), ("ip_bench", 154, 70), ("ip_bench", 154, 78))], bits=[], chests=[(154, 60), (26, 114), (108, 38)],
    )
    # ============================================================================================ THE BROKEN HEART
    hr = [("cs_flower_arch", 5), ("sk_bellflowers", 3), ("mg_flower_hedge", 3), ("sk_vine_column", 6), ("cv_giant_flower", 4)]
    P[HEART] = dict(
        seed=1738,
        rooms={"The Hand-Worn Door": room(lobes((24, 146, 10, 9)), "stone", edge=[]), "The Flower Bank": room(lobes((62, 108, 22, 14), (44, 100, 13, 11)), "flower", edge=[]), "The Weeping Wall": room(lobes((30, 48, 13, 18)), "stone", edge=[]), "The Kneeling Place": room(lobes((138, 126, 16, 12)), "stone", edge=[]), "The Grave": room(lobes((112, 58, 36, 27), (86, 48, 15, 13), (136, 72, 15, 13)), "moss", edge=[]), "_mound": room(lobes((112, 58, 17, 11)), "flower", **_bare)},
        links=[([(24, 146), (24, 158)], 11, "stone"), ([(24, 144), (34, 128), (48, 114)], 11, "stone"), ([(40, 94), (32, 76), (30, 60)], 9, "stone"), ([(36, 36), (58, 30), (84, 42)], 9, "moss"), ([(74, 100), (88, 86), (98, 72)], 13, "moss"), ([(80, 114), (104, 126), (126, 128)], 9, "stone"), ([(142, 116), (146, 98), (138, 82)], 9, "stone")],
        pools=[(28, 42, 5, 7, 0)], water=(DW + "black_pond", .7, DW + "black_pond", .5), solid_pools=0.7,
        floors={"stone": (FE + "marble_moss", .62), "moss": (FE + "moss", .72), "flower": (FE + "dream_flowers", .82)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("flower", (240, 220, 255), 3.0, .16)],
        bosses=[(37, 124, "The Flower That Grew Anyway"), (112, 60, "Grief, Wearing Her Face")], final="Grief, Wearing Her Face",
        dressing=[*each(4, ("fe_statue_head", 24, 58), ("cs_root_knot", 140, 52), ("cs_root_knot", 90, 70), ("fe_fallen_column", 132, 124), ("sk_broken_column", 146, 130), ("fe_fallen_column", 78, 104)), *each(5, ("cs_root_arch", 112, 40))], bits=[], chests=[(36, 40), (148, 120), (126, 40)],
    )
    return P


SW, OE, OH = "Soldier Who Never Heard", "Standing Orders", "Hound at the Foot of the Bed"
GB, UW_, FG = "Brood of the Widow", "Silk-Bound Suitor", "Veil-Spinner"
BJ, AS, HRK = "Burst of Flame", "Ember From Below", "Rising Slag"
HS, HBY, HF = "Horse Made of Smoke", "Herder Who Went Back for Them", "Carrion Fly"
WS, SB, ST = "Wind-Up Soldier", "Unfinished Bear", "Loose Clockwork"
DV, CA, GA = "White Dove, Hollow-Eyed", "Torn Page", "Echo of an Apprentice"
KS, DR, IM = "Kharad Frozen at His Post", "Breath of the First Winter", "Splinter of Old Ice"
SL, LN, VW = "Stone That Was Fond of Him", "Little Light With No Keeper", "Vine That Won't Let Go"
TRASH = {
    FIST: [(120, 162, (SW, SW, OE, SW)), (104, 122, (SW, OE, OH, SW)), (32, 128, (OH, SW, OH, OE)), (86, 126, (SW, SW, OE, OH)), (94, 90, (OE, OE, SW, SW)), (50, 88, (OH, SW, SW, OE)), (46, 54, (SW, OE, SW, OH, SW))],
    WEDDING: [(26, 144, (UW_, GB, GB, FG)), (36, 72, (GB, FG, GB, UW_)), (66, 42, (FG, FG, GB, UW_)), (106, 34, (GB, UW_, GB, FG)), (140, 60, (UW_, FG, GB, GB)), (138, 108, (FG, GB, FG, UW_)), (98, 124, (GB, GB, UW_, FG, FG))],
    HICCUP: [(130, 156, (BJ, AS, BJ, HRK)), (98, 118, (AS, BJ, HRK, AS)), (72, 122, (HRK, BJ, AS, BJ)), (26, 114, (BJ, BJ, HRK, AS)), (136, 76, (AS, HRK, AS, BJ)), (80, 86, (HRK, AS, BJ, AS)), (44, 56, (BJ, AS, HRK, BJ, AS))],
    HERD: [(24, 142, (HS, HBY, HS, HF)), (34, 88, (HBY, HS, HF, HBY)), (58, 84, (HF, HS, HBY, HS)), (62, 34, (HBY, HBY, HS, HF)), (112, 126, (HS, HF, HBY, HF)), (98, 80, (HF, HBY, HF, HS)), (150, 92, (HS, HBY, HF, HS, HBY))],
    TOYS: [(56, 152, (WS, WS, SB, ST)), (32, 102, (ST, WS, WS, SB)), (44, 82, (SB, ST, WS, WS)), (104, 124, (ST, ST, WS, SB)), (78, 82, (WS, ST, SB, WS)), (122, 82, (SB, WS, ST, WS)), (92, 60, (ST, SB, WS, ST, WS))],
    HAT: [(80, 158, (DV, CA, DV, GA)), (68, 112, (CA, CA, DV, GA)), (96, 110, (DV, GA, DV, CA)), (26, 106, (GA, CA, GA, DV)), (134, 106, (CA, DV, CA, GA)), (80, 78, (GA, DV, CA, DV)), (60, 40, (CA, GA, CA, DV, GA))],
    FLAKE: [(142, 154, (KS, DR, KS, IM)), (120, 116, (DR, KS, IM, DR)), (150, 72, (IM, KS, DR, KS)), (54, 122, (DR, DR, KS, IM)), (98, 92, (KS, IM, DR, IM)), (36, 82, (IM, DR, IM, KS)), (96, 42, (KS, DR, IM, KS, DR))],
    HEART: [(24, 144, (SL, LN, SL, VW)), (60, 108, (LN, SL, VW, LN)), (30, 60, (VW, SL, LN, SL)), (62, 32, (LN, LN, SL, VW)), (90, 84, (SL, VW, LN, VW)), (138, 124, (VW, LN, VW, SL)), (140, 96, (SL, LN, VW, SL, LN))],
}
SHADES = {FIST: .2, WEDDING: .18, HICCUP: .2, HERD: .2, TOYS: .16, HAT: .16, FLAKE: .06, HEART: .12}
