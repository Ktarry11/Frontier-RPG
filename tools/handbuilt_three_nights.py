"""
Hand-built THE THREE NIGHTS, the second T2 raid (docs/three_nights_raid.md, docs/place_standard.md).

Three maps, and each is the same country on a different night. What you'd tell a friend about each:

  THE FIRST NIGHT     every lamp in the place is lit, and there's a feast laid. You go in through a forge, over a causeway with a drop on both sides, and up the middle of the hall.
  NO LAMPS LIT        it's a street of ordinary houses with the windows out, and there's a hole where one was. Then there's a round yard with a dead lamp in it, and then there aren't any houses.
  THE LAST GROUND     there are eight bits of it left, and there's sky between them. Somebody's laid planks.

HARD CONTRACTS (world/portal_manager.py, data/raids/raids.json "doors")
  the Long Lodge <-> the First Night (24, 119), arrive (24, 113)
  the First Night (190, 119) <-> No Lamps Lit (95, 0), arrive (95, 6) or back at (190, 113)
  No Lamps Lit (95, 199) <-> the Last of the Ground (30, 183), arrive (30, 177) or back at (95, 193)
THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, contours, lobes, poly, rect, room
from tools.handbuilt_himmelhval import _edges, _line, _many, _oval, _rings, _round, _sinew

ONE, TWO, THREE = "The Three Nights", "The Three Nights: No Lamps Lit", "The Three Nights: The Last of the Ground"
FLOORS = (ONE, TWO, THREE)
REGION = "The Long Lodge"
HV, TH, CV = "assets/tiles/thunvald/baked_nights_", "thunvald/th_", "caverns/ground/cv_g1_"
P = "core"
DESC = {
    ONE: "It's a fine night. There's a lamp in every window for as far as you can see, and there's music, and a great deal of hammering. Everybody you can see is dressed up. Nobody will quite look at the forge.",
    TWO: "It's the same street. You'd know it anywhere. There aren't any lamps, and there never were, and the doors have all been pushed in from outside. A long way up, something enormous goes over, singing, and takes no notice of any of it.",
    THREE: "There isn't much of it left. What there is has a sky all round it, and underneath it too. The thunder doesn't stop. You realize after a while that it's in time.",
}

# ------------------------------------------------------------------------------------------------- the First Night
_ISLE1 = [(4, 60), (10, 34), (30, 22), (58, 22), (76, 36), (80, 56), (78, 76), (66, 94), (40, 118), (12, 118), (6, 92)]
_ISLE2 = [(138, 30), (158, 16), (190, 14), (208, 30), (212, 62), (208, 96), (202, 118), (178, 118), (150, 100), (138, 84)]
P_ONE = dict(
    region=REGION, slug="nights_one", baked=HV + "one", seed=3001, size=(216, 120), door=(24, 119), start=(24, 113), more_doors=[(190, 119)], desc=DESC[ONE],
    rooms={
        "_under_a_sky": room(rect(0, 0, 215, 119), "sky", "wall", []),
        "_under_b1": room(poly(*[(x, y + 3) for x, y in _ISLE1]), "cliff", "wall", []), "_under_b2": room(poly(*[(x, y + 3) for x, y in _ISLE2]), "cliff", "wall", []),
        "_under_b3": room(poly((70, 47), (146, 47), (146, 79), (70, 79)), "cliff", "wall", []),
        "The Lamplit Lane": room(poly((14, 92), (34, 92), (36, 118), (12, 118)), "road", "wall"),
        "_green1": room(poly((10, 58), (14, 38), (32, 27), (56, 27), (71, 39), (75, 58), (72, 76), (60, 90), (36, 112), (14, 112), (11, 90)), "turf", "wall", []),
        "The Forge Yard": room(poly((24, 40), (62, 40), (68, 52), (68, 68), (60, 78), (26, 78), (18, 68), (18, 52)), "slab", "wall"),
        "_hot": room(lobes((43, 46, 9, 4)), "hot", "wall", []),
        "The Causeway": room(rect(66, 53, 146, 71), "stone", "wall"),
        "The Champions' Round": room(lobes((108, 62, 19, 15)), "pale", "wall"),
        "The Oath Feast": room(poly((146, 26), (200, 26), (206, 36), (206, 88), (198, 98), (150, 98), (144, 88), (144, 36)), "wood", "wall"),
        "_dais": room(poly((160, 34), (190, 34), (194, 40), (194, 66), (186, 72), (164, 72), (156, 66), (156, 40)), "pale", "wall", []),
    },
    links=[([(24, 113), (24, 119)], 9, "road"), ([(24, 106), (26, 84), (34, 70)], 9, "road"), ([(60, 62), (90, 62)], 13, "stone"), ([(120, 62), (152, 62)], 13, "stone"), ([(190, 90), (190, 119)], 11, "wood")],
    floors={"sky": (TH + "dusk_sky", .78), "cloud": (TH + "dusk_cloud", .80), "cliff": (TH + "basalt", .34), "turf": (TH + "gold_grass", .50), "road": (CV + "06", .66), "slab": (TH + "studded_slabs", .54), "hot": (TH + "lava_crust", 1.0),
            "stone": (TH + "block_wall", .74), "pale": ("khaz_varun/ground/kh_gold_marble", .66), "wood": (CV + "02", 1.0), "rug": (TH + "red_clay", .70), "band": (TH + "iron_plates", .66), "gild": ("sky/ground/ae_bronze_floor", .86), "ash": (TH + "ember_ash", .72)},
    walls={"wall": (TH + "block_wall", .55)}, solid_floors=("sky", "cliff"),
    floor_shapes={**contours("sky", [(96, 14, 20, 3), (118, 22, 15, 2.6), (90, 100, 17, 3), (118, 108, 22, 3), (8, 10, 12, 2.6), (120, 34, 9, 2)], [("cloud", 1.0)], .22, 4, jag=.2), "ash": ("ash", _oval(43, 60, 17, 12)), "anvil": ("band", _rings(43, 60, 19, 14, 4, 2, .8)),
                  "round": ("gild", _rings(108, 62, 17, 13, 5, 3, .7)), "kerb": ("band", _many(_line(66, 54, 92, 54, .7), _line(66, 70, 92, 70, .7), _line(124, 54, 146, 54, .7), _line(124, 70, 146, 70, .7))),
                  "rug": ("rug", _line(140, 62, 162, 62, 3.4)), "dais": ("gild", _edges([(160, 34), (190, 34), (194, 40), (194, 66), (186, 72), (164, 72), (156, 66), (156, 40)], .8)), "star": ("gild", _rings(175, 55, 13, 10, 4, 2, .7))},
    glows=[("hot", (255, 130, 50), 4.0, .55), ("wood", (255, 190, 100), 5.0, .10), ("slab", (255, 150, 70), 4.0, .06)],
    bosses=[(43, 60, "Haldan, the Forge King"), (108, 62, "The Kings' Champions"), (175, 56, "High King Eystein")], final="High King Eystein", chests=[(14, 66), (201, 44)],
    packs=[(60, [(24, 98, "Oath-Night Hauler"), (20, 95, "Oath-Night Hauler"), (28, 95, "Oath-Night Hauler"), (24, 92, "Oath-Night Hauler")]),
           (60, [(56, 82, "Prentice of the First Link"), (52, 85, "Prentice of the First Link"), (60, 79, "Oath-Night Hauler"), (50, 80, "Oath-Night Hauler")]),
           (60, [(80, 62, "Second to the Champions"), (76, 59, "Prentice of the First Link"), (76, 65, "Oath-Night Hauler")]),
           (60, [(134, 62, "Second to the Champions"), (138, 58, "Guest at the Wrong Feast"), (138, 66, "Guest at the Wrong Feast"), (142, 62, "Kingsguard of the Feast")]),
           (60, [(152, 82, "Guest at the Wrong Feast"), (156, 85, "Guest at the Wrong Feast"), (160, 82, "Guest at the Wrong Feast"), (156, 79, "Kingsguard of the Feast")]),
           (60, [(190, 88, "Kingsguard of the Feast"), (186, 85, "Kingsguard of the Feast"), (194, 85, "Second to the Champions"), (190, 82, "Guest at the Wrong Feast")])],
    edge=[("kh_lantern", 5), ("th_crystal_torch", 5), ("th_barrel_and_mug", 3)], bits=[],
    dressing=[("tn_first_link", 43, 56, 13, P), *_round(43, 61, 12.5, 8.6, [("di_forge_anvil", 4), ("th_chain_link", 5), ("ab_crucible", 5), ("th_chain_bollard", 5), ("cs_chain_pile", 4), ("di_crucible", 5), ("th_chain_link", 5), ("di_brazier", 5)], (90, 200)),
              ("tn_champions_gate", 108, 59, 12, P), *_round(108, 63, 13, 9, [("kh_brazier", 5), ("th_shield_rack", 5), ("kh_brazier", 5), ("kh_brazier", 5), ("th_shield_rack", 5), ("kh_brazier", 5)], (90, 270)),
              ("tn_high_table", 175, 52, 13, P), *_round(175, 57, 13, 9, [("kh_lantern", 6), ("th_barrel_and_mug", 4), ("th_war_banner", 6), ("th_barrel_and_mug", 4), ("th_barrel_and_mug", 4), ("th_war_banner", 6), ("th_barrel_and_mug", 4), ("kh_lantern", 6)], (180, 270)),
              ("th_smithy", 28, 40, 9, P), ("th_longhouse", 58, 38, 9, P), ("th_cottage", 14, 86, 7, P), ("th_cottage", 40, 98, 7, P), ("kh_lantern", 17, 108, 5, P), ("kh_lantern", 32, 108, 5, P), ("th_tarred_logs", 20, 62, 4, P), ("th_giant_cart", 66, 48, 5, P),
              ("th_crystal_torch", 74, 55, 5, P), ("th_crystal_torch", 74, 71, 5, P), ("th_crystal_torch", 86, 55, 5, P), ("th_crystal_torch", 86, 71, 5, P), ("th_crystal_torch", 129, 55, 5, P), ("th_crystal_torch", 129, 71, 5, P), ("th_crystal_torch", 142, 55, 5, P), ("th_crystal_torch", 142, 71, 5, P),
              ("th_feast_table", 152, 48, 5, P), ("th_feast_table", 152, 76, 5, P), ("th_feast_table", 170, 82, 5, P), ("th_feast_table", 170, 93, 5, P), ("th_feast_table", 153, 93, 5, P), ("th_feast_table", 199, 60, 5, P), ("th_feast_table", 199, 74, 5, P), ("th_fire_pit", 180, 88, 5, P), ("th_gong", 151, 36, 6, P),
              ("kh_great_doors", 200, 34, 8, P), ("th_barrel_and_mug", 163, 92, 4, P), ("kh_lantern", 184, 110, 5, P), ("kh_lantern", 197, 110, 5, P), ("sot_ship_great", 104, 26, 12, False), ("th_longship", 100, 104, 8, False)])

# ------------------------------------------------------------------------------------------------- No Lamps Lit
P_TWO = dict(
    region=REGION, slug="nights_two", baked=HV + "two", seed=3011, size=(190, 200), door=(95, 0), start=(95, 6), more_doors=[(95, 199)], desc=DESC[TWO],
    rooms={
        "_under_a": room(rect(0, 0, 189, 199), "gloom", "wall", []),
        "_yards": room(poly((22, 12), (168, 12), (172, 72), (150, 84), (40, 84), (18, 72)), "garden", "wall", []),
        "Our Street": room(poly((84, 0), (106, 0), (106, 36), (84, 36)), "road", "wall"),
        "The Back Lane": room(poly((24, 26), (166, 26), (166, 40), (24, 40)), "mud", "wall"),
        "Where Number Nine Was": room(lobes((95, 56, 24, 17)), "road", "wall"),
        "The West Yards": room(lobes((36, 50, 14, 13)), "garden", "wall"), "The East Yards": room(lobes((154, 50, 14, 13)), "garden", "wall"),
        "The Lamp Court": room(poly((70, 96), (120, 96), (132, 108), (132, 126), (120, 138), (70, 138), (58, 126), (58, 108)), "slab", "wall"),
        "_court2": room(lobes((95, 117, 20, 14)), "pale", "wall", []),
        "The Moor": room(lobes((95, 174, 38, 19), (62, 166, 16, 12), (130, 168, 16, 12)), "moor", "wall"),
    },
    links=[([(95, 6), (95, 0)], 9, "road"), ([(95, 34), (95, 48)], 13, "road"), ([(36, 34), (36, 48)], 9, "mud"), ([(154, 34), (154, 48)], 9, "mud"), ([(36, 56), (52, 78), (66, 106)], 9, "mud"), ([(154, 56), (138, 78), (124, 106)], 9, "mud"),
           ([(95, 66), (95, 102)], 11, "road"), ([(95, 134), (95, 164)], 13, "mud"), ([(95, 184), (95, 199)], 11, "moor")],
    floors={"gloom": (TH + "peat_bog", .16), "garden": (TH + "silver_grass", .44), "road": (TH + "pebble_beach", 1.05), "mud": (TH + "rutted_path", .56), "slab": (TH + "block_wall", .52), "pale": (CV + "04", .44), "moor": (TH + "silver_grass", .52),
            "bog": (TH + "peat_bog", .40), "hole": (TH + "basalt", .10), "crack": (TH + "basalt", .22), "frost": (TH + "frost_soil", .46), "ring": (TH + "iron_plates", .44)},
    walls={"wall": (TH + "log_wall", .26)}, solid_floors=("gloom",),
    floor_shapes={"scrape": ("crack", _many(*[_sinew(x, 47, x + dx, 66 - abs(dx) / 3, 1.5, 1.2, .5) for x, dx in ((86, -9), (90, -6), (100, 5), (104, 9))])), "court": ("ring", _many(_rings(95, 117, 24, 17, 8, 2, .8), _oval(95, 117, 4, 3))),
                  "bogs": ("bog", _many(_oval(70, 180, 9, 5), _oval(124, 180, 10, 5), _oval(60, 164, 7, 4), _oval(134, 166, 7, 4))), "frost": ("frost", _oval(95, 170, 17, 11)), "frost2": ("ring", _oval(95, 170, 17, 11, .6))},
    glows=[("pale", (190, 150, 255), 4.0, .10)],
    bosses=[(95, 56, "Nidgrim, the House-Eater"), (95, 118, "Aurvald, the Lantern King"), (95, 170, "Morkvind, the Night Lord")], final="Morkvind, the Night Lord", chests=[(30, 58), (160, 58)],
    packs=[(60, [(95, 22, "Neighbor With the Lamp Out"), (91, 19, "Neighbor With the Lamp Out"), (99, 19, "Neighbor With the Lamp Out"), (95, 26, "Lamp-Sitter")]),
           (60, [(62, 33, "Gloom Hound"), (58, 30, "Gloom Hound"), (58, 36, "Gloom Hound"), (66, 33, "Gloom Hound")]),
           (60, [(128, 33, "Thing From Under the Stairs"), (132, 30, "Neighbor With the Lamp Out"), (132, 36, "Neighbor With the Lamp Out")]),
           (60, [(38, 48, "Cloud Whelp"), (34, 45, "Cloud Whelp"), (42, 45, "Cloud Whelp"), (38, 52, "Lamp-Sitter")]),
           (60, [(152, 48, "Lamp-Sitter"), (148, 45, "Lamp-Sitter"), (156, 45, "Gloom Hound"), (152, 52, "Gloom Hound")]),
           (60, [(95, 86, "Thing From Under the Stairs"), (91, 83, "Lamp-Sitter"), (99, 83, "Lamp-Sitter"), (95, 90, "Neighbor With the Lamp Out")]),
           (60, [(95, 148, "Thing From Under the Stairs"), (91, 145, "Gloom Hound"), (99, 145, "Gloom Hound"), (95, 152, "Cloud Whelp")])],
    edge=[("nor_dead_lamp", 4), ("dw_gravestone", 3), ("dw_dead_tree", 6)], bits=[],
    dressing=[("tn_missing_house", 95, 53, 11, P), *_round(95, 57, 13, 8.8, [("di_rubble", 4), ("nor_dead_lamp", 5), ("th_giant_cart", 5), ("di_rubble", 4), ("nor_dead_lamp", 5), ("di_rubble", 4)], (0, 180)),
              ("tn_dead_lamp", 95, 114, 13, P), *_round(95, 119, 13, 8.8, [("nor_dead_lamp", 6), ("dw_gravestone", 3), ("dw_gravestone", 3), ("nor_dead_lamp", 6)], (0, 180)), ("dw_iron_lamp", 68, 104, 6, P), ("dw_iron_lamp", 122, 104, 6, P), ("dw_iron_lamp", 68, 134, 6, P), ("dw_iron_lamp", 122, 134, 6, P),
              ("tn_night_tree", 95, 167, 15, P), *_round(95, 172, 13.5, 9, [("dw_gravestone", 3), ("dw_dead_tree", 7), ("dw_gravestone", 3), ("dw_gravestone", 3), ("dw_dead_tree", 7), ("dw_gravestone", 3)], (0, 180)),
              *[(n, x, y, h, P) for n, x, y, h in (("tn_house_a", 72, 22, 9), ("tn_house_b", 118, 22, 9), ("tn_house_c", 50, 22, 8), ("tn_house_a", 141, 22, 9), ("tn_house_b", 30, 22, 9), ("tn_house_c", 161, 22, 8), ("tn_house_c", 60, 52, 8), ("tn_house_a", 130, 52, 9),
                                                   ("tn_house_b", 26, 64, 9), ("tn_house_c", 165, 64, 8), ("tn_house_a", 66, 86, 9), ("tn_house_b", 124, 86, 9))],
              ("nor_dead_lamp", 84, 14, 5, P), ("nor_dead_lamp", 106, 14, 5, P), ("nor_dead_lamp", 84, 32, 5, P), ("nor_dead_lamp", 106, 32, 5, P), ("nor_dead_lamp", 46, 40, 5, P), ("nor_dead_lamp", 144, 40, 5, P), ("dw_dead_tree", 48, 62, 7, P), ("dw_dead_tree", 142, 62, 7, P),
              ("dw_dead_tree", 84, 154, 7, P), ("dw_dead_tree", 106, 158, 7, P), ("dw_dead_tree", 58, 172, 8, P), ("dw_dead_tree", 134, 174, 8, P), ("dw_crow_perch", 78, 186, 5, P), ("dw_crow_perch", 112, 186, 5, P), ("di_rubble", 102, 74, 4, P), ("th_barrel_and_mug", 87, 78, 3, P)])

# ------------------------------------------------------------------------------------------------- the Last of the Ground
_BITS = {"The Landing": ((30, 164, 17, 13),), "Half of a Market": ((72, 158, 17, 12), (80, 152, 10, 9)), "The Kitchen Garden": ((46, 122, 14, 11),), "Vigmar's Step": ((84, 104, 23, 17),), "The Last Wall": ((132, 122, 17, 12), (142, 116, 11, 10)),
         "A Bit of the Quay": ((166, 92, 14, 12),), "Nobody's Roof": ((112, 66, 13, 9),), "The Edge": ((158, 40, 32, 21), (136, 46, 15, 12))}
P_THREE = dict(
    region=REGION, slug="nights_three", baked=HV + "three", seed=3021, size=(204, 184), door=(30, 183), start=(30, 177), desc=DESC[THREE],
    rooms={
        "_under_a_sky": room(rect(0, 0, 203, 183), "sky", "wall", []),
        **{f"_under_b{i}": room(lobes(*[(x, y + 3, rx + 1.5, ry + 1.5) for x, y, rx, ry in q]), "cliff", "wall", []) for i, q in enumerate(_BITS.values())},
        **{f"_under_c{i}": room(lobes(q), "cliff", "wall", []) for i, q in enumerate(((112, 154, 6, 4), (18, 96, 7, 5), (60, 60, 8, 5), (30, 40, 6, 4), (190, 134, 7, 5), (92, 30, 6, 4), (180, 164, 5, 3)))},
        **{n: room(lobes(*q), f, "wall") for (n, q), f in zip(_BITS.items(), ("road", "slab", "turf", "step", "step", "wood", "wood", "turf"))},
        "_edge2": room(lobes((160, 38, 22, 14)), "scorched", "wall", []),
    },
    links=[([(30, 172), (30, 183)], 9, "road"), ([(40, 162), (66, 158)], 7, "plank"), ([(34, 156), (44, 126)], 7, "plank"), ([(76, 150), (82, 114)], 7, "plank"), ([(54, 118), (74, 108)], 7, "plank"), ([(98, 108), (126, 120)], 7, "plank"), ([(92, 94), (110, 70)], 7, "plank"),
           ([(144, 114), (162, 96)], 7, "plank"), ([(168, 84), (164, 54)], 7, "plank"), ([(118, 62), (136, 48)], 7, "plank")],
    floors={"sky": (TH + "dusk_sky", .46), "cloud": (TH + "dusk_cloud", .46), "cliff": (TH + "basalt", .30), "road": (TH + "pebble_beach", 1.05), "slab": (CV + "06", .72), "step": (TH + "block_wall", .74), "scorched": (TH + "basalt", .92), "turf": (TH + "silver_grass", .52), "wood": ("round_road/ground/rr_floorboards", .70),
            "plank": ("round_road/ground/rr_floorboards", .92), "crack": (TH + "basalt", .24), "bolt": (TH + "marble_sand", .96), "ring": (TH + "iron_plates", .60)},
    walls={"wall": (TH + "block_wall", .40)}, solid_floors=("sky", "cliff"),
    floor_shapes={**contours("sky", [(140, 150, 20, 3), (160, 158, 16, 2.6), (22, 66, 18, 3), (36, 74, 12, 2.4), (96, 12, 22, 3), (194, 74, 10, 2.6), (40, 26, 15, 2.6), (120, 172, 14, 2.4)], [("cloud", 1.0)], .22, 4, jag=.2), "step": ("ring", _rings(84, 104, 19, 14, 6, 2, .7)),
                  "cracks": ("crack", _many(_sinew(160, 38, 141, 29, 1.3, 1.6, 1.2), _sinew(160, 38, 150, 51, 1.2, 1.4, 1.0), _sinew(160, 38, 184, 33, 1.4, 1.8, 1.4), _sinew(172, 36, 181, 48, .9, 1.0, .8), _sinew(84, 104, 67, 94, 1.0, 1.4, 1.1), _sinew(84, 104, 74, 118, .9, 1.2, .9), _sinew(80, 150, 63, 160, .9, 1.4, 1.0))),
                  "scorch": ("ring", _rings(160, 39, 19, 12.6, 6, 2, .8))},
    glows=[("scorched", (150, 160, 255), 4.0, .14), ("sky", (130, 140, 255), 5.0, .05)], bosses=[(84, 104, "Vigmar, the Last Giant"), (160, 40, "Himmelhval, the Broken Chain")], final="Himmelhval, the Broken Chain", chests=[(174, 96), (68, 164)],
    packs=[(60, [(74, 156, "Rubble That Used to Be a Town"), (70, 153, "Rubble That Used to Be a Town"), (78, 153, "Rubble That Used to Be a Town"), (74, 160, "Harpooner Who Can't Stop")]),
           (60, [(46, 122, "Giant With Nowhere to Stand"), (42, 119, "Lightning Off Her Back"), (50, 119, "Lightning Off Her Back")]),
           (60, [(134, 120, "Harpooner Who Can't Stop"), (130, 117, "Harpooner Who Can't Stop"), (138, 117, "Lightning Off Her Back"), (134, 124, "Rubble That Used to Be a Town")]),
           (60, [(112, 66, "Echo of the Song"), (108, 64, "Echo of the Song"), (116, 64, "Lightning Off Her Back")]),
           (60, [(166, 90, "Giant With Nowhere to Stand"), (162, 87, "Echo of the Song"), (170, 87, "Harpooner Who Can't Stop"), (166, 94, "Lightning Off Her Back")])],
    edge=[("di_rubble", 3), ("nor_dead_lamp", 4)], bits=[],
    dressing=[("tn_last_step", 84, 101, 12, P), *_round(84, 105, 12.5, 8.8, [("di_rubble", 4), ("th_shield_rack", 5), ("th_war_banner", 6), ("di_rubble", 4), ("dw_gravestone", 3), ("dw_gravestone", 3)], (110, 180, 250)),
              ("tn_torn_chain", 160, 36, 14, P), *_round(160, 41, 14, 9.4, [("th_chain_link", 5), ("di_rubble", 4), ("cs_chain_pile", 4), ("th_chain_link", 5), ("di_rubble", 4), ("cs_chain_pile", 4)], (165, 262)),
              ("be_ruined_house", 22, 158, 8, P), ("bud_ruined_house", 38, 160, 7, P), ("th_market", 64, 154, 8, P), ("di_rubble", 86, 158, 4, P), ("ek_burnt_cottage", 38, 118, 7, P), ("th_barley_sheaf", 52, 126, 4, P), ("dw_dead_tree", 56, 120, 7, P),
              ("di_ruined_tower", 144, 112, 10, P), ("hv_harpoon_gun", 124, 118, 5, P), ("hv_harpoon_gun", 140, 126, 5, P), ("sot_hook_rack", 128, 128, 5, P), ("th_great_anchor", 160, 84, 6, P), ("th_chain_bollard", 174, 88, 5, P), ("bs_rope_coil", 172, 98, 3, P),
              ("dn_chimney_stone", 106, 62, 5, P), ("dn_chimney_stone", 120, 68, 5, P), ("dw_dead_tree", 184, 42, 8, P), ("dw_dead_tree", 134, 52, 7, P), ("be_ruined_tower", 112, 152, 9, False), ("dw_floating_rock", 60, 58, 7, False), ("bud_ruined_tower", 18, 94, 8, False), ("dw_floating_rock", 190, 132, 7, False)])

PLANS = {ONE: P_ONE, TWO: P_TWO, THREE: P_THREE}
KIT = CaveKit("three_nights", PLANS)
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = {n: [spots for _lvl, spots in p["packs"]] for n, p in PLANS.items()}
build, generate = KIT.build, KIT.generate


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)
