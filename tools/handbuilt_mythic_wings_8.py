"""
Hand-built: the eighth eight mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.
Places, every one of them, and none of them the shape of a thing (Kyle, 25 Dec 2026: "Avoid gag maps. This is still a serious rpg").

ABOVE THE LAST STEP (170x178), Jintha'Alor. The bare summit past where they'd built to, and the ring of stones that was up there first.
    The Scree (1 Tazul)    The Ridge    Two Ledges    The Ring of Stones (2 the Wind)
THE WHITE ROOST (176x178), the Stair Under the Stair. Ledges round the drop, white with nine hundred years of feathers.
    The Crack    The Low Ledge (1 the Bird)    The Long Ledge    The Broken Arch    The Nest (2 the Long Way Down)
THE CHAPEL OF STUBS (160x178), the Dipping House. Every kobold's got a candle, and this is where they bring what's left of it.
    The Porch    The Nave (1 Sister Wane)    Two Aisles    The Crossing    The Apse (2 the Dark Between the Candles)
THE LOWER STORE (172x176), the Last Lamp. Six store rooms on a crooked passage, and Orrin's own room at the end of it.
    The Hatch (1 the Apprentice)    The Passage    Six Stores    Orrin's Room (2 the Watch-Book)
THE STRUCK GALLERY (150x178), the Hall of Sorting. Alcove after alcove, and there's a plinth in each, and there's nothing on any of them.
    The Door (1 what was crossed out)    The Gallery    Eight Alcoves    The Ledger Room, flooded with ink (2 the word)
THE NURSERY (176x178), the Royal Hive. There's always one more cell, and it's always got somebody in it.
    The Way In (1 the Governess)    Six cells    The Middle One (2 the Princess)
THE EIGHTH TOMB (160x178), the Founders' Deep. The one they bricked up.
    The Mason's Cut (1 the Notary)    The Antechamber    The Ambulatory    The Vault (2 the Eighth Founder)
THE CARAVANSERAI (176x178), Tin Tamat. The inn at the end of the salt road, with the dune in through the roof.
    The Gate (1 the Caravan Master)    The Arcade, four sides of it    The Court    The Well (2 the Dune)    The Stables
"""
import math

from tools.cave_kit import lobes, poly, rect, room
from tools.handbuilt_mythic_wings_4 import _arc, _line

KITE, FEATHER, CHAPEL, SPECS = "Jintha'Alor: Above the Last Step", "The Stair Under the Stair: The White Roost", "The Dipping House: The Chapel of Stubs", "The Last Lamp: The Lower Store"
BLOT, NEXT, SEAL, ROAD = "The Hall of Sorting: The Struck Gallery", "The Royal Hive: The Nursery", "The Founders' Deep: The Eighth Tomb", "Tin Tamat: The Caravanserai"
FLOORS = (KITE, FEATHER, CHAPEL, SPECS, BLOT, NEXT, SEAL, ROAD)
OUTSIDE = {
    "Jintha'Alor": ("Jintha'Alor", (172, 9), (172, 14)),
    "The Stair Under the Stair": ("The Stair Under the Stair", (108, 6), (108, 11)),
    "The Dipping House": ("The Dipping House", (170, 97), (170, 102)),
    "The Last Lamp": ("The Last Lamp", (159, 26), (159, 31)),
    "The Hall of Sorting": ("The Hall of Sorting", (156, 12), (156, 17)),
    "The Royal Hive": ("The Royal Hive", (78, 130), (78, 135)),
    "The Founders' Deep": ("The Founders' Deep", (118, 16), (118, 21)),
    "Tin Tamat": ("Tin Tamat", (149, 14), (149, 19)),
}
SLUG = {KITE: "laststep", FEATHER: "roost", CHAPEL: "stubchapel", SPECS: "lowerstore", BLOT: "struckgallery", NEXT: "nursery", SEAL: "eighthtomb", ROAD: "caravanserai"}
SIZE = {KITE: (170, 178), FEATHER: (176, 178), CHAPEL: (160, 178), SPECS: (172, 176), BLOT: (150, 178), NEXT: (176, 178), SEAL: (160, 178), ROAD: (176, 178)}
DOOR = {KITE: (30, 177), FEATHER: (28, 177), CHAPEL: (80, 177), SPECS: (28, 175), BLOT: (75, 177), NEXT: (88, 177), SEAL: (80, 177), ROAD: (88, 177)}
START = {KITE: (30, 169), FEATHER: (28, 169), CHAPEL: (80, 169), SPECS: (28, 167), BLOT: (75, 169), NEXT: (88, 169), SEAL: (80, 169), ROAD: (88, 169)}
DESC = {
    KITE: "The stair stops. There's the last stone, and it's still wet, and past it there's only the mountain. It's bare rock up here, and it's cold enough to hurt. Somebody's gone on ahead of you, on his hands and knees.",
    FEATHER: "It's quiet, and it's white. There are ledges all the way round the drop, and they're a foot deep in feathers. Nobody's ever been pushed off this side of it. Something shifts its weight in the dark up there, and a little more comes floating down.",
    CHAPEL: "It's a chapel, and it's all wax, and there isn't a sound in it. There's a little stub on every step and every ledge, and each one's got a name scratched in the side. They're all still lit. There's a place at the far end where they aren't.",
    SPECS: "It's a store, cut out of the rock, with a passage that goes one way and then the other. There are doors all along it. There's a lantern moving about down at the far end, very slowly, and somebody's talking to himself.",
    BLOT: "It's a long gallery with an alcove every few yards. There's a plinth in each one, with a brass plate, and there's a line ruled through what's on the plate. The floor's wet. It's ink, and it's coming from under the door at the end.",
    NEXT: "There's a cell, and there's another cell, and they're all the same, and they're all warm. There's one in the middle that hasn't got a way in from here. Something's tapping on the inside of it, very nicely.",
    SEAL: "They'd bricked it up, and they'd plastered over the bricks. It's a tomb, and it's a better one than any of the seven upstairs. There's marble, and there's gold on the ceiling. There's no name on it anywhere.",
    ROAD: "It's an inn, with a great square court to it, and forty arches. The sand's come in through the roof and stopped halfway across the floor. The lamps are lit. There are packs laid out along the wall, all roped up, ready for the morning.",
}
CS, SK, FE, KW, SN, CL = "caelora/ground/cs_", "sky/ground/", "feralas/ground/fe_", "tallows/ground/kw_", "southern_needles/materials/", "cold_lands/ground/cl_"
DW, PL = "deadwind/ground/dw_", "plaguelands/ground/pl_"
_bare = dict(edge=[], bits=[])


def _hex(cx, cy, r):
    return poly(*[(cx + r * math.cos(math.radians(60 * i)), cy + r * .92 * math.sin(math.radians(60 * i))) for i in range(6)])


def _out(cx, cy, r, deg, squash=.92):
    return (round(cx + r * math.cos(math.radians(deg))), round(cy + r * squash * math.sin(math.radians(deg))))


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ ABOVE THE LAST STEP
    P[KITE] = dict(
        seed=1881,
        rooms={"The Scree": room(lobes((30, 160, 11, 9), (40, 150, 10, 8)), "scree", edge=[]), "The Ridge": room(lobes((62, 112, 15, 11), (78, 102, 13, 10)), "rock", edge=[]), "The West Ledge": room(lobes((34, 92, 14, 9), (24, 84, 9, 8)), "snow", edge=[]), "The East Ledge": room(lobes((130, 104, 16, 10), (142, 94, 10, 10)), "snow", edge=[]),
               "The Ring of Stones": room(lobes((98, 44, 34, 28), (80, 34, 16, 13), (120, 54, 15, 13)), "snow", edge=[]), "_worn": room(lobes((98, 44, 18, 14)), "rock", **_bare), "_mid": room(lobes((98, 44, 7, 6)), "scree", **_bare)},
        links=[([(30, 160), (30, 172)], 11, "scree"), ([(40, 150), (54, 142), (46, 128), (58, 116)], 11, "rock"), ([(58, 110), (44, 98)], 9, "rock"), ([(82, 104), (104, 108), (124, 104)], 9, "rock"), ([(80, 100), (92, 86), (88, 72), (94, 60)], 13, "rock"), ([(138, 92), (138, 76), (122, 62)], 7, "scree"), ([(26, 82), (34, 62), (62, 44), (80, 40)], 7, "scree")],
        pools=[], floors={"rock": (CL + "scree_snow", .8), "scree": (CL + "lichen_rock_snow", .8), "snow": (CL + "snow_wind", .92)}, walls={"wall": (CL + "river_ice", .3)}, glows=[("snow", (215, 230, 255), 1.8, .1)],
        bosses=[(48, 134, "Tazul, Who Kept On Climbing"), (98, 44, "The Wind at the Top of It")], final="The Wind at the Top of It",
        dressing=[*ring(("sk_rock_pillar", "sk_rock_pillar", "sk_broken_column"), 7, 98, 44, 26, 20, (20, 60, 120, 160, 200, 235, 305, 340)), *each(4, ("sn_cairn", 40, 144), ("ps_snow_boulder", 66, 106), ("ps_snow_boulder", 134, 108), ("sn_cairn", 28, 94)), *each(3, ("sn_rope_coil", 36, 156), ("mu_bone_scatter", 100, 104), ("ps_snow_boulder", 86, 74))], bits=[], chests=[(22, 84), (146, 92), (76, 30)],
    )
    # ============================================================================================ THE WHITE ROOST
    P[FEATHER] = dict(
        seed=1882,
        rooms={"The Crack": room(lobes((28, 162, 8, 9)), "stone", edge=[]), "The Low Ledge": room(lobes((36, 112, 13, 12), (30, 98, 11, 10)), "down", edge=[]), "The Long Ledge": room(lobes((60, 34, 15, 11), (44, 48, 12, 11)), "down", edge=[]), "The Broken Arch": room(lobes((146, 62, 12, 11), (152, 78, 10, 11)), "stone", edge=[]), "The Fledging Stone": room(lobes((120, 140, 16, 10), (136, 130, 11, 9)), "down", edge=[]),
               "The Nest": room(lobes((92, 84, 24, 20), (82, 76, 12, 11), (104, 92, 12, 11)), "straw", edge=[]), "_soft": room(lobes((92, 84, 14, 11)), "down", **_bare)},
        links=[([(28, 162), (28, 172)], 11, "stone"), ([(28, 158), (24, 140), (34, 126), (36, 112)], 11, "stone"), (_arc(92, 86, 60, 54, 172, 268, 18), 9, "down"), (_arc(92, 86, 60, 54, 268, 352, 18), 9, "stone"), (_arc(92, 86, 58, 54, 0, 62, 14), 9, "stone"), ([(112, 136), (100, 118), (94, 98)], 9, "straw")],
        pools=[], floors={"stone": (KW + "limestone", .8), "down": (KW + "white_grass", .82), "straw": (KW + "root_soil", 1.2)}, walls={"wall": (DW + "rock_wall", .22)}, glows=[("down", (225, 235, 255), 2.6, .16)],
        bosses=[(30, 134, "The Bird That Came Back for It"), (92, 84, "The Long Way Down")], final="The Long Way Down",
        dressing=[*each(5, ("fe_hippogryph_nest", 28, 94), ("sk_column_nest", 58, 30), ("st_harpy_nest", 122, 142), ("st_harpy_nest", 42, 46)), *each(4, ("dw_bone_nest", 78, 74), ("dw_bone_heap", 106, 94), ("sk_fallen_column", 146, 58), ("broken_column", 154, 72)), *each(3, ("fe_bone_pile", 40, 108), ("cs_bird_nest", 134, 128), ("fe_bone_pile", 100, 70), ("den_eggshell_pile", 84, 94))], bits=[], chests=[(24, 98), (62, 32), (154, 80)],
    )
    # ============================================================================================ THE CHAPEL OF STUBS
    P[CHAPEL] = dict(
        seed=1883,
        rooms={"The Porch": room(rect(66, 154, 94, 168, 3), "stone", edge=[]), "The Nave": room(rect(64, 74, 96, 134, 2), "stone", edge=[]), "The West Aisle": room(rect(38, 84, 54, 134, 3), "wax", edge=[]), "The East Aisle": room(rect(106, 84, 122, 134, 3), "wax", edge=[]),
               "The Crossing": room(rect(22, 54, 138, 76, 4), "stone", edge=[]), "The Apse": room(lobes((80, 28, 22, 19)), "dark", edge=[]), "_run": room(rect(76, 58, 84, 166, 0), "runner", **_bare),
               "_w1": room(lobes((28, 64, 5, 7)), "lit", **_bare), "_w2": room(lobes((132, 64, 5, 7)), "lit", **_bare), **{f"_l{s}{y}": room(lobes((x, y, 3, 3)), "lit", **_bare) for s, x in (("a", 41), ("b", 119)) for y in (90, 104, 118, 131)}},
        links=[([(80, 160), (80, 172)], 13, "stone"), ([(80, 158), (80, 128)], 13, "stone"), *[([(50, y), (68, y)], 7, "wax") for y in (92, 110, 128)], *[([(92, y), (110, y)], 7, "wax") for y in (92, 110, 128)], ([(46, 90), (44, 70)], 9, "wax"), ([(114, 90), (116, 70)], 9, "wax"), ([(80, 60), (80, 38)], 13, "dark")],
        pools=[], floors={"stone": (KW + "wax_earth", .9), "wax": (KW + "wax_cream", .84), "lit": (KW + "wax_honey", 1.1), "runner": (PL + "cathedral_runner", .8), "dark": (DW + "black_glass", .55)}, walls={"wall": (KW + "wax_soot", .5)}, glows=[("lit", (255, 190, 90), 8.0, .6), ("wax", (255, 220, 160), 2.4, .16), ("runner", (255, 180, 120), 1.4, .06)],
        bosses=[(80, 142, "Sister Wane, Who Reads the Names"), (80, 28, "The Dark Between the Candles")], final="The Dark Between the Candles",
        dressing=[*grid(("kw_stub_shelf", "kw_wax_stumps"), 4, (41, 119), (88, 101, 114, 127)), *grid("ip_bench", 2, (70, 90), (96, 108, 120)), *each(6, ("kw_great_candle", 28, 60), ("kw_great_candle", 132, 60)), *each(6, ("kw_great_candle_dead", 66, 24), ("kw_great_candle_dead", 94, 24)), *each(4, ("kw_snuffer_stand", 72, 62), ("kw_candle_rack", 88, 62), ("kw_wax_table", 80, 17), ("kw_wax_stumps", 50, 64), ("kw_wax_stumps", 110, 64))], bits=[], chests=[(28, 66), (132, 66), (46, 130)],
    )
    # ============================================================================================ THE LOWER STORE
    P[SPECS] = dict(
        seed=1884,
        rooms={"The Hatch": room(rect(20, 156, 36, 168, 2), "stone", edge=[]), "The Oil Store": room(rect(46, 126, 72, 144, 2), "boards", edge=[]), "The Rope Store": room(rect(8, 96, 26, 118, 2), "boards", edge=[]), "The Dry Store": room(rect(58, 84, 86, 100, 2), "boards", edge=[]), "The Cheese Store": room(rect(14, 52, 40, 72, 2), "boards", edge=[]), "The Glass Store": room(rect(108, 104, 134, 124, 2), "boards", edge=[]), "The Locked Store": room(rect(136, 66, 160, 86, 2), "boards", edge=[]),
               "Orrin's Room": room(rect(90, 20, 138, 50, 4), "rug", edge=[]), "_desk": room(rect(108, 30, 122, 38, 1), "lit", **_bare)},
        links=[([(28, 162), (28, 172)], 11, "stone"), ([(28, 160), (30, 140), (40, 120), (42, 98), (50, 78), (70, 66), (96, 72), (114, 86), (124, 78), (120, 60), (114, 44)], 11, "stone"), ([(32, 136), (52, 136)], 7, "stone"), ([(40, 108), (20, 108)], 7, "stone"), ([(42, 96), (64, 92)], 7, "stone"), ([(52, 74), (34, 62)], 7, "stone"), ([(116, 84), (120, 110)], 7, "stone"), ([(120, 76), (142, 76)], 7, "stone")],
        pools=[], floors={"stone": (KW + "limestone", .66), "boards": (KW + "wax_planks", .8), "rug": (PL + "cathedral_runner", .62), "lit": (KW + "wax_planks", .9)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("lit", (190, 215, 255), 6.0, .4), ("boards", (255, 210, 150), 1.6, .08)],
        bosses=[(28, 148, "Orrin's Apprentice, Still Looking"), (114, 36, "The Watch-Book of the Last Night")], final="The Watch-Book of the Last Night",
        dressing=[*each(4, ("kw_oil_barrels", 54, 131), ("kw_oil_barrels", 64, 139), ("kw_oil_barrels", 66, 130), ("kw_cheese_shelf", 20, 56), ("kw_cheese_shelf", 33, 56), ("kw_wool_heap", 20, 68), ("cs_tarp_crates", 65, 88), ("crate_stack", 79, 88), ("cs_tarp_crates", 78, 96), ("kw_lamp_pile", 114, 108), ("kw_lamp_lens", 128, 108), ("kw_lamp_pile", 113, 120), ("crate_stack", 142, 70), ("cs_tarp_crates", 155, 80)), *each(3, ("sn_rope_coil", 12, 100), ("sn_rope_coil", 21, 100), ("kw_knot_rope", 13, 114), ("ip_trunk", 145, 82)), *each(4, ("ip_desk", 115, 27), ("bbc_bookshelf", 97, 25), ("bbc_bookshelf", 130, 25), ("kw_coat_line", 97, 44)), *each(3, ("ip_washstand", 132, 44))], bits=[], chests=[(16, 104), (152, 74), (126, 116)],
    )
    # ============================================================================================ THE STRUCK GALLERY
    P[BLOT] = dict(
        seed=1885,
        rooms={"The Door": room(rect(64, 158, 86, 168, 2), "marble", edge=[]), "The Gallery": room(rect(65, 72, 85, 136, 2), "marble", edge=[]), **{f"_a{s}{i}": room(rect(*(((38, y - 7, 54, y + 7)) if s == "w" else ((96, y - 7, 112, y + 7))), 5), "grid", **_bare) for s in "we" for i, y in enumerate((82, 100, 118, 134))},
               "The Ledger Room": room(lobes((75, 38, 34, 27)), "marble", edge=[]), "The Ink": room(lobes((75, 36, 23, 17), (66, 44, 12, 10), (86, 30, 12, 9)), "ink", **_bare), "_run1": room(lobes((75, 62, 4, 12), (73, 82, 3, 12), (76, 100, 2, 9)), "ink", **_bare)},
        links=[([(75, 162), (75, 172)], 13, "marble"), ([(75, 162), (75, 130)], 13, "marble"), *[([(46, y), (70, y)], 7, "marble") for y in (82, 100, 118, 134)], *[([(80, y), (104, y)], 7, "marble") for y in (82, 100, 118, 134)], ([(75, 80), (75, 50)], 13, "marble")],
        pools=[], floors={"marble": (CS + "silver_marble", .72), "grid": (CS + "marble_grid", .8), "ink": (DW + "black_glass", .62)}, walls={"wall": (CS + "marble_grid", .26)}, glows=[("ink", (120, 140, 255), 3.0, .16), ("grid", (220, 235, 255), 2.4, .14)],
        bosses=[(75, 147, "Everything That Was Crossed Out"), (75, 36, "The Word That Was Never Put Down")], final="The Word That Was Never Put Down",
        dressing=[*grid("cs_transport_plinth", 4, (43, 107), (80, 98, 116, 132)), *each(5, ("ab_knight_statue", 69, 160), ("ab_knight_statue", 81, 160), ("sm_stone_column", 50, 28), ("sm_stone_column", 100, 28), ("sm_stone_column", 50, 50), ("sm_stone_column", 100, 50)), *each(4, ("dh_book_stand", 75, 20))], bits=[], chests=[(44, 82), (106, 118), (52, 32)],
    )
    # ============================================================================================ THE NEXT ONE
    c = (88, 70)
    cells = [_out(*c, 50, a) for a in (90, 150, 210, 270, 330, 30)]
    P[NEXT] = dict(
        seed=1886,
        rooms={"The Way In": room(lobes((88, 162, 10, 8)), "comb", edge=[]), "The Middle One": room(_hex(*c, 21), "royal", edge=[]), "The First Cell": room(_hex(*cells[0], 22), "comb", edge=[]), "The Second Cell": room(_hex(*cells[1], 22), "comb", edge=[]), "The Third Cell": room(_hex(*cells[2], 22), "comb", edge=[]), "The Fourth Cell": room(_hex(*cells[3], 22), "comb", edge=[]), "The Fifth Cell": room(_hex(*cells[4], 22), "comb", edge=[]), "The Sixth Cell": room(_hex(*cells[5], 22), "comb", edge=[]),
               **{f"_h{i}": room(_hex(x, y, 11), "honey", **_bare) for i, (x, y) in enumerate(cells)}, "_bed": room(_hex(*c, 11), "bed", **_bare)},
        links=[([(88, 162), (88, 172)], 11, "comb"), ([(88, 160), (88, 120)], 11, "comb"), *[([cells[i], cells[(i + 1) % 6]], 9, "comb") for i in range(6)], ([cells[3], c], 9, "royal")],
        pools=[], floors={"comb": (KW + "wax_earth", 1.1), "honey": (KW + "wax_honey", .95), "royal": (SK + "ae_gold_floor", .6), "bed": (KW + "wax_cream", .82)}, walls={"wall": (KW + "wax_soot", .5)}, glows=[("honey", (255, 180, 70), 4.0, .28), ("royal", (255, 225, 140), 3.0, .12), ("bed", (255, 235, 190), 3.0, .12)],
        bosses=[(88, 142, "The Governess"), (88, 70, "The Princess, Ever So Pleased to Meet You")], final="The Princess, Ever So Pleased to Meet You",
        dressing=[*each(4, ("cs_mite_eggs", 40, 52), ("cs_mite_eggs", 136, 90), ("ek_egg_sacs", 38, 88), ("ek_egg_sacs", 138, 48), ("dw_egg_sacs", 80, 22), ("cs_mite_eggs", 97, 114)), *each(5, ("resin_pillar", 34, 40), ("resin_pillar", 142, 100), ("resin_pillar", 34, 100), ("resin_pillar", 142, 40)), *each(3, ("den_eggshell_pile", 92, 26), ("den_eggshell_pile", 48, 98))], bits=[], chests=[cells[2], cells[4], cells[1]],
    )
    # ============================================================================================ THE EIGHTH TOMB
    P[SEAL] = dict(
        seed=1887,
        rooms={"The Mason's Cut": room(lobes((80, 162, 9, 8)), "rough", edge=[]), "The Antechamber": room(rect(54, 112, 106, 132, 3), "marble", edge=[]), "The Vault": room(lobes((80, 56, 20, 18)), "gold", edge=[]), "The Weeping Side": room(rect(20, 114, 40, 130, 3), "blue", edge=[]), "The Sons' Side": room(rect(120, 114, 140, 130, 3), "blue", edge=[]),
               **{f"_n{i}": room(lobes((*_out(80, 56, 53, a), 7, 7)), "blue", **_bare) for i, a in enumerate((-180, -141, -103, -77, -39, 0))}, "_slab": room(rect(75, 50, 85, 62, 1), "marble", **_bare)},
        links=[([(80, 162), (80, 172)], 11, "rough"), ([(80, 160), (78, 146), (80, 126)], 9, "rough"), ([(58, 122), (32, 122)], 7, "marble"), ([(102, 122), (128, 122)], 7, "marble"), (_arc(80, 56, 42, 38, 0, 360, 40), 11, "marble"), ([(80, 118), (80, 92)], 13, "marble"), ([(80, 20), (80, 48)], 9, "gold"), *[([_out(80, 56, 42, a), _out(80, 56, 53, a)], 7, "marble") for a in (-180, -141, -103, -77, -39, 0)]],
        pools=[], floors={"rough": (KW + "limestone", .7), "marble": (PL + "uther_marble", .74), "gold": (SK + "ae_gold_floor", .56), "blue": (SK + "ab_blue_carpet", .6)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("gold", (255, 220, 140), 3.4, .2), ("blue", (150, 180, 255), 2.4, .16)],
        bosses=[(79, 144, "The Notary, Witnessing"), (80, 56, "The Eighth Founder")], final="The Eighth Founder",
        dressing=[*[("sarcophagus", x, y, 4, "core") for x, y in [_out(80, 56, 54, a) for a in (-141, -103, -77, -39)]], *each(4, ("sarcophagus", 26, 118), ("sarcophagus", 36, 118), ("sarcophagus", 126, 118), ("sarcophagus", 134, 118), ("ae_candelabra", 66, 46), ("ae_candelabra", 94, 46), ("ae_candelabra", 66, 66), ("ae_candelabra", 94, 66)), *each(6, ("dh_founder_statue", 60, 116), ("dh_founder_statue", 100, 116)), *each(3, ("bbc_rubble", 85, 154), ("bbc_rubble", 74, 164), ("ip_desk", 70, 128))], bits=[], chests=[(30, 124), (130, 124), (28, 56)],
    )
    # ============================================================================================ THE CARAVANSERAI
    P[ROAD] = dict(
        seed=1888,
        rooms={"The Gate": room(rect(76, 152, 100, 168, 2), "stone", edge=[]), "The South Arcade": room(rect(30, 122, 146, 136, 2), "stone", edge=[]), "The North Arcade": room(rect(30, 22, 146, 36, 2), "stone", edge=[]), "The West Arcade": room(rect(30, 22, 44, 136, 2), "stone", edge=[]), "The Stables": room(rect(132, 22, 146, 136, 2), "stone", edge=[]),
               "The Court": room(lobes((92, 74, 30, 28), (76, 92, 16, 13), (108, 60, 15, 14)), "dune", edge=[]), "The Well": room(lobes((90, 76, 9, 8)), "salt", **_bare), "_drift1": room(lobes((52, 30, 14, 9), (40, 44, 9, 12)), "dune", **_bare), "_drift2": room(lobes((138, 100, 9, 16)), "dune", **_bare), "_tower1": room(lobes((30, 22, 11, 10)), "stone", **_bare), "_tower2": room(lobes((146, 22, 11, 10)), "stone", **_bare), "_tower3": room(lobes((30, 136, 11, 10)), "stone", **_bare), "_tower4": room(lobes((146, 136, 11, 10)), "stone", **_bare)},
        links=[([(88, 160), (88, 172)], 13, "stone"), ([(88, 158), (88, 128)], 13, "stone"), ([(38, 80), (72, 80)], 9, "dune"), ([(138, 58), (108, 62)], 9, "dune"), ([(92, 28), (94, 54)], 9, "dune")],
        pools=[], floors={"stone": (CS + "sandstone_paving", .8), "dune": (CS + "gold_sand", .86), "salt": (KW + "limestone", .95)}, walls={"wall": (CS + "gold_sand", .34)}, glows=[("salt", (220, 235, 255), 3.0, .12), ("dune", (255, 215, 140), 1.6, .08)],
        bosses=[(88, 143, "The Caravan Master, Waiting for Morning"), (90, 72, "The Dune That Came Down")], final="The Dune That Came Down",
        dressing=[*grid(("si_salt_stack", "si_camel_saddle", "si_salt_stack", "si_water_skins"), 3, (52, 64, 112, 124), (125,)), *each(4, ("si_salt_sledge", 34, 60), ("si_rug_cushions", 38, 108), ("si_rug_cushions", 70, 29), ("si_tea_fire", 84, 28), ("si_rug_cushions", 112, 28), ("si_camel_resting", 141, 48), ("si_camel_resting", 137, 116), ("si_salt_sledge", 142, 88)), *each(6, ("si_desert_well", 90, 60)), *each(5, ("si_date_palm", 72, 96), ("si_date_palm", 112, 52)), *each(3, ("si_salt_stack", 80, 156), ("si_water_skins", 96, 156))], bits=[], chests=[(30, 22), (146, 136), (120, 50)],
    )
    return P


GU, SO, KN = "Storm-Riding Gull", "Loose Wind", "Breath of the Mountain"
BA, MI, PR = "Drift of Feathers", "Roost Mite", "Updraft With a Voice in It"
CR, DR, GE = "Stub With a Name on It", "Wax Pilgrim", "Smoke That's Lost Its Candle"
SM, SQ, FL = "Spilled Lamp Oil", "Cracked Lens", "Store-Room Moth"
DB, FT, CM = "Drip Off the Nib", "Line Through a Name", "Hook of Wet Ink"
NU, FS, LA = "Hive Nursemaid", "Nursery Footguard", "Sister Who Wasn't Chosen"
PN, CL_, RB = "Bound Clause", "Clerk to the Dead", "Seal-Wax Servant"
LG, HU, FE_ = "Drover Under the Sand", "Salt-Dried Kodo", "Lamp Nobody's Trimmed"
TRASH = {
    KITE: [(38, 152, (SO, GU, SO, KN)), (62, 112, (GU, SO, KN, GU)), (34, 92, (KN, KN, SO, GU)), (128, 104, (SO, GU, GU, KN)), (90, 78, (GU, KN, SO, SO)), (138, 80, (KN, SO, GU, KN)), (54, 48, (SO, GU, KN, SO, GU))],
    FEATHER: [(28, 160, (MI, BA, PR, MI)), (36, 108, (BA, MI, MI, PR)), (46, 48, (PR, BA, MI, BA)), (92, 32, (MI, PR, BA, MI)), (146, 60, (BA, BA, PR, MI)), (148, 104, (PR, MI, BA, PR)), (120, 138, (MI, BA, PR, MI, BA))],
    CHAPEL: [(80, 162, (DR, CR, DR, GE)), (80, 116, (CR, DR, CR, GE)), (46, 118, (DR, CR, GE, CR)), (114, 118, (GE, GE, DR, CR)), (80, 88, (CR, DR, CR, GE)), (44, 64, (DR, GE, CR, DR)), (116, 64, (GE, CR, DR, GE, CR))],
    SPECS: [(58, 136, (SM, FL, SM, SQ)), (41, 110, (FL, SQ, SM, FL)), (72, 92, (SM, SM, SQ, FL)), (54, 76, (SQ, FL, FL, SM)), (96, 72, (FL, SM, SQ, FL)), (120, 112, (SQ, SQ, SM, FL)), (122, 64, (SM, FL, SQ, SM, FL))],
    BLOT: [(75, 162, (DB, CM, DB, FT)), (75, 122, (FT, DB, CM, CM)), (46, 118, (CM, FT, DB, DB)), (104, 100, (DB, CM, FT, DB)), (75, 100, (FT, FT, CM, DB)), (46, 82, (CM, DB, DB, FT)), (75, 78, (DB, FT, CM, DB, CM))],
    NEXT: [(88, 160, (FS, NU, FS, LA)), (88, 114, (NU, FS, LA, FS)), (45, 92, (LA, NU, FS, NU)), (131, 92, (FS, LA, NU, FS)), (45, 48, (NU, NU, LA, FS)), (131, 48, (LA, FS, FS, NU)), (88, 28, (FS, LA, NU, FS, LA))],
    SEAL: [(80, 160, (CL_, RB, CL_, PN)), (64, 122, (RB, PN, CL_, RB)), (98, 122, (PN, CL_, RB, PN)), (80, 98, (CL_, RB, PN, CL_)), (38, 56, (RB, RB, CL_, PN)), (122, 56, (PN, CL_, RB, RB)), (80, 20, (CL_, PN, RB, CL_, RB))],
    ROAD: [(88, 160, (LG, FE_, LG, LG)), (56, 129, (HU, LG, FE_, LG)), (120, 129, (LG, HU, FE_, LG)), (37, 88, (LG, FE_, LG, HU)), (139, 78, (HU, FE_, HU, LG)), (62, 29, (FE_, LG, LG, FE_)), (112, 29, (LG, HU, FE_, LG, FE_))],
}
SHADES = {KITE: .06, FEATHER: .16, CHAPEL: .12, SPECS: .16, BLOT: .1, NEXT: .16, SEAL: .12, ROAD: .1}
