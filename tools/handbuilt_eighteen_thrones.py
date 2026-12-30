"""
Hand-built THE EIGHTEEN THRONES, tier 2's large raid (docs/eighteen_thrones_raid.md, docs/place_standard.md).

Five maps. What you'd tell a friend about each:

  THE EIGHTEEN THRONES     it's the hall behind the doors. There are eighteen hooks with eighteen coats on, and the statue at the end of it turns its head.
  THE LOW THRONES          one hall's a harbor, and one's raining, and one's a marsh, and in the last there's dinner on the table.
  THE HIGH THRONES         there's a wood in there with every tree in a different month, and a floor with the weather underneath, and somebody's walked a ring in the snow for eight hundred years.
  THE LIT THRONES          a forge, and a room that's so bright you can't see the walls, and the end of the chain.
  THE LAST THRONE          a floor that's got stars in it, and then the broken edge of the crown, with eighteen chairs, and nobody in them.

HARD CONTRACTS (world/portal_manager.py, data/raids/raids.json "doors")
  Kongsfall, at the top of the High Steps (171, 30) <-> the Eighteen Thrones (88, 0), arrive (88, 6)
  the Eighteen Thrones, along the bottom: (24, 195) <-> Low (98, 0)   (66, 195) <-> High (95, 0)   (110, 195) <-> Lit (90, 0)   (152, 195) <-> Last (85, 0)
THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, contours, lobes, petals, poly, rect, room
from tools.handbuilt_himmelhval import _edges, _line, _many, _oval, _rings, _round, _sinew

HALL, LOW, HIGH, LIT, LAST = "The Eighteen Thrones", "The Eighteen Thrones: The Low Thrones", "The Eighteen Thrones: The High Thrones", "The Eighteen Thrones: The Lit Thrones", "The Eighteen Thrones: The Last Throne"
FLOORS = (HALL, LOW, HIGH, LIT, LAST)
REGION = "Kongsfall"
ET, TH, CV, KH, AE = "assets/tiles/thunvald/baked_thrones_", "thunvald/th_", "caverns/ground/cv_g1_", "sky/ground/kh_", "sky/ground/ae_"
P = "core"
DESC = {
    HALL: "The doors shut behind you, and they do it very politely. It's a hall. There are eighteen hooks on the wall, as high as a house, and there's a coat on every one. There's dust on the coats. There isn't any on the floor.",
    LOW: "You can smell the sea, and rain, and mud, and somebody's dinner. He'd each of them had a hall built to look like home. They were only going to be here for a night.",
    HIGH: "There's a leaf comes by. There's thunder somewhere under the floor. Farther in it's snowing, indoors, and nobody's ever swept it up.",
    LIT: "It's hot on the one side of your face, and it's bright on the other. From right at the end there's a creak, and it doesn't stop. That's a chain with something pulling on it.",
    LAST: "There's nothing left of the palace past here. There's a floor with the stars in it. You go a bit farther, and you look again, and it isn't a floor.",
}
SKY = {"sky": ("moonglade/ground/mg_night_sky", .62), "cloud": (TH + "dusk_cloud", .34)}


def _void(w, h, *rows):
    return contours("sky", rows or [(w * .05, h * .94, 9, 2.4), (w * .95, h * .04, 9, 2.4), (w * .04, h * .06, 8, 2.2), (w * .96, h * .96, 8, 2.2)], [("cloud", 1.0)], .22, 4, jag=.2)


# ------------------------------------------------------------------------------------------------- the hall behind the doors
P_HALL = dict(
    region=REGION, slug="thrones_hall", baked=ET + "hall", seed=4101, size=(176, 196), door=(88, 0), start=(88, 6), more_doors=[(24, 195), (66, 195), (110, 195), (152, 195)], desc=DESC[HALL],
    rooms={
        "_under_a": room(rect(0, 0, 175, 195), "sky", "wall", []),
        "_under_ledge": room(poly((62, 0), (114, 0), (120, 90), (134, 104), (170, 150), (170, 195), (6, 195), (6, 150), (42, 104), (56, 90)), "stone", "wall", []),
        "The Coat Hooks": room(poly((70, 0), (106, 0), (112, 10), (112, 24), (64, 24), (64, 10)), "marble", "wall"),
        "The Long Hall": room(rect(66, 24, 110, 84), "marble", "wall"),
        "Vemund's Door": room(poly((64, 84), (112, 84), (120, 94), (120, 112), (108, 122), (68, 122), (56, 112), (56, 94)), "white", "wall"),
        "The Round of Crowns": room(lobes((88, 158, 40, 26)), "gold", "wall"), "_round2": room(lobes((88, 158, 26, 17)), "white", "wall", []),
        "The Four Halls": room(poly((14, 172), (162, 172), (162, 188), (14, 188)), "marble", "wall"),
    },
    links=[([(88, 6), (88, 0)], 11, "marble"), ([(88, 20), (88, 90)], 15, "marble"), ([(88, 116), (88, 142)], 13, "marble"), ([(24, 180), (24, 195)], 9, "marble"), ([(66, 180), (66, 195)], 9, "marble"), ([(110, 180), (110, 195)], 9, "marble"), ([(152, 180), (152, 195)], 9, "marble")],
    floors={**SKY, "stone": ("sky/ground/ab_gold_black_marble", .52), "marble": ("caelora/ground/cs_marble_grid", .84), "white": (KH + "white_marble_clean", .92), "gold": (AE + "palace_marble", .90), "rug": ("sky/ground/ab_blue_carpet", .92), "gild": (AE + "bronze_floor", .98), "ring": (TH + "basalt", .54)},
    walls={"wall": ("sky/ground/ab_gold_black_marble", .80)}, solid_floors=("sky", "stone"),
    floor_shapes={**_void(176, 196), "runner": ("rug", _many(_line(88, 2, 88, 88, 3.6))), "kerb": ("gild", _many(_line(83.6, 2, 83.6, 88, .5), _line(92.4, 2, 92.4, 88, .5))),
                  "v": ("gild", _rings(88, 104, 24, 15, 5, 3, .7)), "crowns": ("gild", _rings(88, 158, 35, 22.6, 6, 3, .8)),
                  "eighteen": ("ring", _many(*[_oval(88 + math.cos(i * math.pi / 9) * 30, 158 + math.sin(i * math.pi / 9) * 19.4, 2.2, 1.7) for i in range(18)]))},
    glows=[("gold", (255, 214, 130), 5.0, .10), ("marble", (200, 214, 255), 5.0, .04)], bosses=[(88, 104, "Vemund, the Marble King")], final="Vemund, the Marble King", chests=[(66, 116), (110, 116)],
    packs=[(60, [(88, 30, "Footman of the Eighteen"), (84, 27, "Footman of the Eighteen"), (92, 27, "Footman of the Eighteen"), (88, 34, "Lady of the Long Wait")]),
           (60, [(76, 50, "Marble Courtier"), (72, 47, "Marble Courtier"), (80, 47, "Lady of the Long Wait"), (76, 54, "Footman of the Eighteen")]),
           (60, [(100, 58, "Tapestry Lion"), (96, 55, "Tapestry Lion"), (104, 55, "Footman of the Eighteen")]),
           (60, [(88, 76, "Halberdier of the Long Hall"), (84, 73, "Marble Courtier"), (92, 73, "Marble Courtier"), (88, 80, "Lady of the Long Wait")]),
           (60, [(60, 158, "Halberdier of the Long Hall"), (56, 155, "Footman of the Eighteen"), (64, 155, "Footman of the Eighteen"), (60, 162, "Tapestry Lion")]),
           (60, [(116, 158, "Halberdier of the Long Hall"), (112, 155, "Marble Courtier"), (120, 155, "Tapestry Lion"), (116, 162, "Lady of the Long Wait")])],
    edge=[("et_banner", 7), ("kh_brazier", 5)], bits=[],
    dressing=[("et_throne_marble", 88, 100, 14, P), *_round(88, 105, 13.6, 9.2, [("kh_brazier", 5), ("et_statue", 8), ("et_statue_lady", 8), ("et_statue_lady", 8), ("et_statue", 8), ("kh_brazier", 5)], (0, 180)),
              *[(("et_statue", "et_statue_lady")[i % 2], x, y, 9, P) for x in (69, 107) for i, y in enumerate(range(34, 84, 12))], *[("et_banner", x, y, 8, P) for x in (69, 107) for y in range(40, 80, 12)],
              *[("kh_brazier", round(88 + math.cos(a) * 35), round(159 + math.sin(a) * 22), 5, P) for a in (.45, 1.1, 2.04, 2.7, 3.6, 4.2, 5.2, 5.8)],
              ("et_eighteen_chairs", 88, 153, 11, P), *[(f"et_coat_{i % 4 + 1}", x, y, 7, P) for i, (x, y) in enumerate(((67, 9), (73, 6), (79, 6), (97, 6), (103, 6), (109, 9), (66, 20), (110, 20)))], ("et_banner", 42, 178, 8, P), ("et_banner", 88, 180, 8, P), ("et_banner", 134, 178, 8, P)])

# ------------------------------------------------------------------------------------------------- the Low Thrones
P_LOW = dict(
    region=REGION, slug="thrones_low", baked=ET + "low", seed=4111, size=(200, 196), door=(98, 0), start=(98, 6), desc=DESC[LOW],
    rooms={
        "_under_a": room(rect(0, 0, 199, 195), "sky", "wall", []),
        "_under_ledge": room(poly((78, 0), (118, 0), (186, 20), (194, 90), (190, 176), (150, 190), (30, 190), (8, 150), (8, 40), (30, 14)), "stone", "wall", []),
        "The Bottom of the Stairs": room(lobes((98, 13, 16, 11)), "marble", "wall"),
        "Sigvat's Harbor": room(lobes((46, 54, 32, 24)), "quay", "wall"), "_quay2": room(lobes((46, 54, 20, 14)), "planks", "wall", []),
        "Sverker's Court": room(poly((126, 30), (172, 30), (182, 42), (182, 66), (172, 78), (126, 78), (116, 66), (116, 42)), "wet", "wall"),
        "Arnbjorn's Mire": room(lobes((148, 136, 34, 26), (170, 120, 16, 13)), "moss", "wall"),
        "Roald's Table": room(poly((18, 112), (88, 112), (94, 122), (94, 156), (84, 166), (22, 166), (14, 156), (14, 122)), "boards", "wall"),
    },
    links=[([(98, 6), (98, 0)], 9, "marble"), ([(92, 16), (66, 34), (52, 44)], 9, "marble"), ([(66, 58), (98, 60), (124, 56)], 9, "marble"), ([(152, 74), (156, 96), (150, 118)], 9, "marble"), ([(122, 138), (90, 138)], 9, "boards")],
    pools=[(26, 62, 9, 6, 0), (68, 66, 8, 5, 0), (30, 40, 7, 4.5, 0), (128, 148, 8, 5, 0), (172, 142, 7, 5, 0), (142, 156, 7, 4, 0)], water=("azshara/ground/az_drowned_mosaic", .80, "feralas/ground/fe_sea_mid", .60),
    floors={**SKY, "stone": ("sky/ground/ab_gold_black_marble", .52), "marble": ("caelora/ground/cs_marble_grid", .78), "quay": (TH + "pebble_beach", .92), "planks": (TH + "tarred_planks", .80), "wet": ("caelora/ground/cs_silver_marble", .72), "moss": (TH + "root_moss", .84), "boards": (CV + "02", 1.0),
            "straw": (TH + "stubble", .96), "ring": (TH + "iron_plates", .70), "drain": ("azshara/ground/az_drowned_mosaic", .92), "gild": (AE + "bronze_floor", .92), "bog": (TH + "peat_bog", .52), "rug": (TH + "gold_grass", .92)},
    walls={"wall": ("sky/ground/ab_gold_black_marble", .80)}, solid_floors=("sky", "stone"),
    floor_shapes={**_void(200, 196), "h": ("ring", _rings(46, 54, 21, 15, 4, 2, .8)), "drains": ("drain", _many(_oval(149, 54, 20, 14), )), "dr2": ("gild", _rings(149, 54, 22, 16, 5, 2, .7)),
                  "bogs": ("bog", _many(_oval(130, 128, 8, 5), _oval(164, 154, 9, 5), _oval(170, 118, 7, 5))), "path": ("ring", _oval(148, 137, 17, 12, .8)), "strawring": ("straw", _oval(52, 140, 26, 17)), "r2": ("gild", _rings(52, 140, 28, 19, 5, 2, .7))},
    glows=[("wet", (130, 220, 230), 5.0, .08), ("boards", (255, 200, 110), 5.0, .12), ("moss", (190, 240, 120), 5.0, .07), ("pool", (90, 190, 220), 3.0, .16)],
    bosses=[(46, 54, "Sigvat, the Drowned King"), (149, 54, "Sverker, the Weeping King"), (148, 136, "Arnbjorn, the Mire King"), (52, 140, "Roald, the Harvest King")], final="Roald, the Harvest King", chests=[(176, 70), (22, 118)],
    packs=[(60, [(74, 28, "Drowned Harbormaster"), (70, 25, "Drowned Harbormaster"), (78, 25, "Rain-Sodden Mourner")]),
           (60, [(98, 60, "Drowned Harbormaster"), (94, 57, "Rain-Sodden Mourner"), (102, 57, "Rain-Sodden Mourner"), (98, 64, "Drowned Harbormaster")]),
           (60, [(126, 44, "Rain-Sodden Mourner"), (122, 41, "Rain-Sodden Mourner"), (130, 41, "Rain-Sodden Mourner"), (126, 48, "Bog Candle")]),
           (60, [(156, 96, "Mire Ox"), (152, 93, "Bog Candle"), (160, 93, "Bog Candle")]),
           (60, [(172, 124, "Bog Candle"), (168, 121, "Bog Candle"), (176, 121, "Bog Candle"), (172, 128, "Bog Candle")]),
           (60, [(106, 138, "Mire Ox"), (110, 135, "Straw Reaper"), (110, 141, "Straw Reaper")]),
           (60, [(84, 150, "Straw Reaper"), (80, 147, "Straw Reaper"), (88, 147, "Straw Reaper"), (84, 154, "Drowned Harbormaster")])],
    edge=[("kh_brazier", 5), ("et_banner", 7)], bits=[],
    dressing=[("et_throne_harbor", 46, 50, 14, P), *_round(46, 55, 14, 9.6, [("th_great_anchor", 6), ("bs_barrel_cluster", 4), ("kf_mooring_post", 5), ("kf_mooring_post", 5), ("bs_crate_stack", 4), ("th_great_anchor", 6)], (0, 90)),
              ("lf_fallen_longship", 24, 44, 9, P), ("sot_ship_great", 66, 74, 11, False), ("bs_rope_coil", 60, 42, 3, P), ("kf_mooring_post", 34, 72, 5, P),
              ("et_throne_rain", 149, 50, 14, P), *_round(149, 55, 14.6, 10, [("et_statue_lady", 8), ("ps_bog_lantern_post", 5), ("et_statue_lady", 8), ("et_statue_lady", 8), ("ps_bog_lantern_post", 5), ("et_statue_lady", 8)], (90, 180, 270)),
              ("et_throne_mire", 148, 132, 14, P), *_round(148, 137, 14.6, 10, [("cv_giant_toadstools", 5), ("dw_dead_tree", 7), ("ps_bog_lantern_post", 5), ("cv_giant_toadstools", 5), ("dw_dead_tree", 7), ("ps_bog_lantern_post", 5)], (0, 270)),
              ("dw_dead_tree", 178, 114, 8, P), ("dw_dead_tree", 124, 154, 8, P), ("asp_ferns", 160, 158, 3, P), ("asp_ferns", 134, 118, 3, P), ("asp_ferns", 180, 134, 3, P),
              ("et_throne_harvest", 52, 136, 14, P), *_round(52, 141, 15, 10, [("cs_wheat_stook", 5), ("th_barrel_and_mug", 4), ("cs_wheat_stook", 5), ("cs_wheat_stook", 5), ("th_barrel_and_mug", 4), ("cs_wheat_stook", 5)], (90, 180)),
              ("et_long_table", 28, 126, 7, P), ("et_long_table", 28, 158, 7, P), ("et_long_table", 76, 126, 7, P), ("et_long_table", 62, 161, 7, P), ("cs_wheat_stook", 18, 142, 5, P), ("cs_wheat_stook", 90, 126, 5, P), ("th_fire_pit", 42, 160, 4, P)])

# ------------------------------------------------------------------------------------------------- the High Thrones
_YEAR = [("asp_ferns", 3), ("mg_silver_birch", 10)]
P_HIGH = dict(
    region=REGION, slug="thrones_high", baked=ET + "high", seed=4121, size=(192, 200), door=(95, 0), start=(95, 6), desc=DESC[HIGH],
    rooms={
        "_under_a": room(rect(0, 0, 191, 199), "sky", "wall", []),
        "_under_ledge": room(poly((74, 0), (116, 0), (150, 14), (160, 60), (150, 90), (186, 118), (184, 184), (150, 196), (96, 190), (84, 160), (20, 150), (8, 120), (24, 92), (34, 50), (44, 16)), "stone", "wall", []),
        "The First of the Trees": room(lobes((95, 13, 17, 11)), "spring", "wall"),
        "Eirvind's Wood": room(lobes((95, 56, 44, 30), (64, 40, 20, 15), (128, 40, 20, 15)), "summer", "wall"), "_w_autumn": room(lobes((122, 62, 20, 20)), "autumn", "wall", []), "_w_winter": room(lobes((66, 64, 18, 17)), "bare", "wall", []),
        "_w_round": room(lobes((95, 58, 17, 12)), "autumn", "wall", []),
        "Hrodgar's Floor": room(poly((28, 100), (66, 100), (78, 112), (78, 134), (66, 146), (28, 146), (16, 134), (16, 112)), "slab", "wall"),
        "_storm": room(lobes((47, 123, 19, 13)), "storm", "wall", []),
        "Thorkel's Ring": room(lobes((136, 150, 42, 34)), "snow", "wall"), "_trod": room(lobes((136, 150, 30, 23)), "trod", "wall", []), "_mid": room(lobes((136, 150, 24, 17)), "snow", "wall", []),
    },
    links=[([(95, 6), (95, 0)], 9, "spring"), ([(95, 18), (95, 40)], 11, "spring"), ([(72, 74), (58, 90), (50, 106)], 9, "bare"), ([(72, 130), (96, 140), (110, 146)], 9, "snow")],
    floors={**SKY, "stone": ("sky/ground/ab_gold_black_marble", .52), "spring": ("sky/ground/sk_skyflower_meadow", .86), "summer": (TH + "clover", .84), "autumn": ("frontier_town/ground/ft_autumn_leaves", 1.0) , "bare": ("cold_lands/ground/cl_fallen_leaves", .84),
            "slab": (TH + "studded_slabs", .70), "snow": (TH + "packed_snow", .92), "trod": ("cold_lands/ground/cl_snow_trampled", .84), "storm": ("underforge/ground/uf_storm_void", 1.0), "gild": (AE + "bronze_floor", .80), "ring": (TH + "iron_plates", .70), "ice": (TH + "glacier_ice", .90)},
    walls={"wall": ("sky/ground/ab_gold_black_marble", .80)}, solid_floors=("sky", "stone"),
    floor_shapes={**_void(192, 200), "under": ("storm", _many(*[_sinew(47, 123, 47 + math.cos(a) * 28, 123 + math.sin(a) * 21, 1.4, 2.4, 1.6) for a in (.3, 1.2, 2.1, 3.0, 3.9, 4.8, 5.7)])),
                  "floor": ("gild", _rings(47, 123, 23, 16.4, 5, 2, .8)), "w": ("ring", _oval(95, 58, 17, 12, .5)), "iced": ("ice", _many(_oval(116, 134, 6, 4), _oval(158, 168, 7, 4), _oval(160, 132, 5, 3)))},
    glows=[("storm", (150, 140, 255), 5.0, .40), ("slab", (150, 140, 255), 4.0, .10), ("snow", (200, 224, 255), 5.0, .06), ("autumn", (255, 180, 90), 5.0, .06)],
    bosses=[(95, 58, "Eirvind Hartsblood"), (47, 123, "Hrodgar Stormcrown"), (136, 150, "Thorkel, the Winter King")], final="Thorkel, the Winter King", chests=[(138, 36), (170, 164)],
    packs=[(60, [(95, 26, "Stag of Four Seasons"), (91, 23, "Huntress of the Red Wood"), (99, 23, "Huntress of the Red Wood")]),
           (60, [(62, 40, "White Owl of the Watch"), (58, 37, "Huntress of the Red Wood"), (66, 37, "Huntress of the Red Wood"), (62, 44, "Stag of Four Seasons")]),
           (60, [(130, 42, "Stag of Four Seasons"), (126, 39, "Stag of Four Seasons"), (134, 39, "White Owl of the Watch")]),
           (60, [(60, 86, "Stormcrown Lancer"), (56, 83, "White Owl of the Watch"), (64, 83, "White Owl of the Watch")]),
           (60, [(24, 116, "Stormcrown Lancer"), (22, 112, "Stormcrown Lancer")]),
           (60, [(94, 139, "Straggler From the Ring"), (90, 136, "Straggler From the Ring"), (98, 136, "Straggler From the Ring"), (94, 143, "White Owl of the Watch")]),
           (60, [(136, 125, "Straggler From the Ring"), (132, 122, "Straggler From the Ring"), (140, 122, "Straggler From the Ring"), (136, 129, "Stormcrown Lancer")])],
    edge=[("kh_brazier", 5), ("asp_ferns", 3)], bits=[],
    dressing=[("et_throne_wood", 95, 54, 14, P), *_round(95, 59, 15, 10.4, [("mg_silver_birch", 10), ("asp_ferns", 3), ("mg_silver_birch", 10), ("dw_dead_tree", 9), ("asp_ferns", 3), ("mg_silver_birch", 10)], (0, 230)),
              *[("mg_silver_birch", x, y, 11, P) for x, y in ((56, 34), (72, 32), (120, 32), (136, 32), (84, 34), (108, 34), (146, 46), (48, 48))], *[("dw_dead_tree", x, y, 9, P) for x, y in ((56, 60), (62, 76), (52, 68), (74, 80))],
              *[("asp_ferns", x, y, 3, P) for x, y in ((86, 14), (104, 14), (86, 24), (104, 24), (112, 76), (130, 72))],
              ("et_throne_storm", 47, 119, 14, P), *_round(47, 124, 15, 10.4, [("vy_lightning_spire", 9), ("uf_lightning_rod", 8), ("vy_lightning_spire", 9), ("vy_lightning_spire", 9), ("uf_lightning_rod", 8), ("vy_lightning_spire", 9)], (0, 110)),
              ("et_throne_winter", 136, 146, 14, P), *_round(136, 151, 14.6, 10, [("ps_snow_pines", 9), ("dw_gravestone", 3), ("ps_snow_pines", 9), ("ps_snow_pines", 9), ("dw_gravestone", 3), ("ps_snow_pines", 9)], (0, 180, 270)),
              *[("ps_snow_pines", x, y, 10, P) for x, y in ((104, 164), (168, 134), (172, 152), (152, 178), (120, 178), (112, 126), (160, 124))], ("th_fire_pit", 104, 152, 4, P)])

# ------------------------------------------------------------------------------------------------- the Lit Thrones
P_LIT = dict(
    region=REGION, slug="thrones_lit", baked=ET + "lit", seed=4131, size=(186, 196), door=(90, 0), start=(90, 6), desc=DESC[LIT],
    rooms={
        "_under_a": room(rect(0, 0, 185, 195), "sky", "wall", []),
        "_under_ledge": room(poly((70, 0), (110, 0), (168, 20), (178, 60), (170, 96), (150, 112), (150, 184), (140, 193), (38, 193), (28, 184), (28, 112), (10, 96), (6, 50), (18, 20)), "stone", "wall", []),
        "Out of the Cold": room(lobes((90, 13, 16, 11)), "marble", "wall"),
        "Haldan's Forge": room(poly((22, 32), (64, 32), (74, 44), (74, 72), (64, 84), (22, 84), (12, 72), (12, 44)), "slab", "wall"), "_hot": room(lobes((22, 58, 6, 12), (64, 58, 6, 12)), "hot", "wall", []),
        "Aurvald's Hall": room(lobes((134, 58, 36, 27)), "gold", "wall"), "_bright": room(lobes((134, 58, 22, 15)), "white", "wall", []),
        "The Hauling Gallery": room(poly((66, 92), (114, 92), (114, 108), (66, 108)), "plates", "wall"),
        "Vardulf's Wall": room(poly((38, 112), (142, 112), (142, 180), (128, 188), (52, 188), (38, 180)), "plates", "wall"), "_wall2": room(poly((62, 130), (118, 130), (126, 142), (126, 164), (116, 174), (64, 174), (54, 164), (54, 142)), "slab", "wall", []),
    },
    links=[([(90, 6), (90, 0)], 9, "marble"), ([(84, 16), (64, 28), (50, 40)], 9, "marble"), ([(70, 58), (100, 58)], 11, "marble"), ([(118, 78), (104, 96)], 9, "marble"), ([(50, 82), (74, 98)], 9, "plates"), ([(90, 104), (90, 140)], 13, "plates")],
    floors={**SKY, "stone": ("sky/ground/ab_gold_black_marble", .52), "marble": ("caelora/ground/cs_marble_grid", .78), "slab": (TH + "studded_slabs", .62), "hot": (TH + "lava_crust", 1.0), "gold": (KH + "gold_marble", 1.0), "white": ("caelora/ground/cs_sun_mosaic", .92), "plates": (TH + "iron_plates", .74),
            "gild": (AE + "bronze_floor", 1.08), "band": (TH + "iron_plates", .52), "rut": (TH + "basalt", .30), "ash": (TH + "ember_ash", .74)},
    walls={"wall": ("sky/ground/ab_gold_black_marble", .80)}, solid_floors=("sky", "stone"),
    floor_shapes={**_void(186, 196), "ash": ("ash", _oval(43, 58, 17, 12)), "f": ("band", _rings(43, 58, 19, 14, 4, 2, .8)), **petals("sun", 134, 58, 30, 21, [("gild", 1.0), ("gold", .92), ("gild", .72), ("white", .64)], 9, .14),
                  "ruts": ("rut", _many(_line(90, 112, 90, 188, 2.2), _line(76, 116, 82, 186, .9), _line(104, 116, 98, 186, .9))), "v": ("band", _rings(90, 154, 26, 17, 5, 2, .9))},
    glows=[("hot", (255, 120, 40), 5.0, .55), ("white", (255, 236, 180), 8.0, .34), ("gold", (255, 220, 150), 5.0, .14), ("slab", (255, 150, 80), 4.0, .06)],
    bosses=[(43, 58, "Haldan Emberhand"), (134, 58, "Aurvald, Light of Lysby"), (90, 154, "Vardulf Chainbearer")], final="Vardulf Chainbearer", chests=[(18, 78), (132, 178)],
    packs=[(60, [(66, 26, "Emberhand Smith"), (62, 23, "Wax Chamberlain"), (70, 23, "Lamp That Won't Go Out")]),
           (60, [(86, 58, "Lamp That Won't Go Out"), (82, 55, "Wax Chamberlain"), (90, 55, "Wax Chamberlain"), (86, 62, "Lamp That Won't Go Out")]),
           (60, [(112, 46, "Lamp That Won't Go Out"), (108, 43, "Lamp That Won't Go Out"), (116, 43, "Lamp That Won't Go Out")]),
           (60, [(58, 90, "Emberhand Smith"), (54, 87, "Loose Length of Chain"), (62, 87, "Loose Length of Chain")]),
           (60, [(90, 100, "Hauler of the Fourth Chain"), (86, 97, "Hauler of the Fourth Chain"), (94, 97, "Hauler of the Fourth Chain"), (90, 104, "Loose Length of Chain")]),
           (60, [(52, 126, "Hauler of the Fourth Chain"), (48, 123, "Hauler of the Fourth Chain"), (56, 123, "Loose Length of Chain"), (52, 130, "Emberhand Smith")]),
           (60, [(128, 126, "Loose Length of Chain"), (124, 123, "Loose Length of Chain"), (132, 123, "Loose Length of Chain"), (128, 130, "Hauler of the Fourth Chain")])],
    edge=[("kh_brazier", 5), ("et_banner", 7)], bits=[],
    dressing=[("et_throne_forge", 43, 54, 14, P), *_round(43, 59, 14, 9.6, [("di_brazier", 5), ("ab_crucible", 5), ("cs_chain_pile", 4), ("th_chain_link", 5), ("ab_crucible", 5), ("di_brazier", 5)], (0, 90)), ("th_smithy", 24, 42, 9, P), ("di_crucible", 62, 78, 5, P), ("di_forge_anvil", 26, 78, 4, P),
              ("et_throne_lamps", 134, 54, 14, P), *_round(134, 59, 16, 11, [("ps_elven_lamp_post", 8), ("kh_lantern", 6), ("ps_elven_lamp_post", 8), ("ps_elven_lamp_post", 8), ("kh_lantern", 6), ("ps_elven_lamp_post", 8)], (210, 270)),
              *[("ps_elven_lamp_post", round(134 + math.cos(a) * 31), round(59 + math.sin(a) * 22), 9, P) for a in (.1, .6, 1.1, 1.6, 4.4, 4.9, 5.4, 5.9)],
              ("et_throne_chain", 90, 148, 15, P), *_round(90, 155, 15.4, 10.6, [("th_chain_bollard", 5), ("cs_chain_pile", 4), ("th_chain_link", 6), ("th_chain_link", 6), ("cs_chain_pile", 4), ("th_chain_bollard", 5)], (0, 180)),
              ("hv_wall_chain", 44, 118, 11, P), ("hv_wall_chain", 136, 118, 11, P), ("th_chain_link", 44, 170, 7, P), ("th_chain_link", 136, 160, 7, P), ("hv_barrel_winch", 48, 150, 7, P), ("hv_barrel_winch", 132, 146, 7, P), ("hv_wall_chain", 72, 92, 9, P), ("hv_wall_chain", 108, 92, 9, P)])

# ------------------------------------------------------------------------------------------------- the Last Throne
P_LAST = dict(
    region=REGION, slug="thrones_last", baked=ET + "last", seed=4141, size=(176, 180), door=(85, 0), start=(85, 6), desc=DESC[LAST],
    rooms={
        "_under_a": room(rect(0, 0, 175, 179), "sky", "wall", []),
        "_under_ledge": room(poly((66, 0), (104, 0), (120, 28), (122, 80), (150, 100), (166, 130), (150, 160), (120, 170), (56, 172), (24, 162), (6, 132), (22, 100), (50, 80), (50, 28)), "stone", "wall", []),
        "Where the Walls Stop": room(lobes((85, 14, 15, 12)), "marble", "wall"),
        "Nobody's Hall": room(lobes((85, 56, 30, 21)), "stars", "wall"),
        "The Broken Edge": room(poly((38, 104), (132, 104), (154, 118), (158, 134), (144, 154), (118, 162), (58, 164), (32, 156), (14, 136), (20, 118)), "gold", "wall"), "_oath": room(lobes((86, 134, 28, 18)), "white", "wall", []),
    },
    links=[([(85, 6), (85, 0)], 9, "marble"), ([(85, 20), (85, 42)], 9, "marble"), ([(85, 70), (85, 116)], 11, "marble")],
    floors={**SKY, "stone": ("sky/ground/ab_gold_black_marble", .52), "marble": ("caelora/ground/cs_marble_grid", .70), "stars": ("moonglade/ground/mg_night_sky", 1.05), "gold": (AE + "palace_marble", .84), "white": ("caelora/ground/cs_star_marble", .92), "gild": (AE + "bronze_floor", .98), "crack": (TH + "basalt", .22), "band": (TH + "iron_plates", .56)},
    walls={"wall": ("sky/ground/ab_gold_black_marble", .80)}, solid_floors=("sky", "stone"),
    floor_shapes={**_void(176, 180), "n": ("gild", _oval(85, 56, 25, 17, .7)), "o": ("gild", _rings(86, 134, 24, 15.6, 5, 3, .8)), "eighteen": ("band", _many(*[_oval(86 + math.cos(i * math.pi / 9) * 36, 134 + math.sin(i * math.pi / 9) * 22, 2.4, 1.8) for i in range(18)])),
                  "cracks": ("crack", _many(_sinew(86, 134, 40, 158, 1.4, 2.0, 1.4), _sinew(86, 134, 140, 152, 1.4, 2.0, 1.2), _sinew(86, 134, 24, 128, 1.2, 1.6, 1.0), _sinew(86, 134, 152, 124, 1.2, 1.8, 1.4)))},
    glows=[("stars", (150, 130, 255), 6.0, .24), ("white", (190, 200, 255), 6.0, .16), ("gold", (255, 214, 130), 5.0, .08)], bosses=[(85, 56, "Nobody's King"), (86, 134, "The Oath of Eighteen")], final="The Oath of Eighteen", chests=[(62, 62), (146, 132)],
    packs=[(60, [(85, 28, "Guard in a Coat of Stars"), (81, 25, "Promise With Nobody In It"), (89, 25, "Promise With Nobody In It")]),
           (60, [(85, 90, "Weigher of Oaths"), (81, 87, "One of Eighteen Voices"), (89, 87, "One of Eighteen Voices"), (85, 94, "Splinter of the Crown")]),
           (60, [(48, 116, "Guard in a Coat of Stars"), (44, 113, "Splinter of the Crown"), (52, 113, "Splinter of the Crown"), (48, 120, "Promise With Nobody In It")]),
           (60, [(126, 116, "Guard in a Coat of Stars"), (122, 113, "One of Eighteen Voices"), (130, 113, "One of Eighteen Voices"), (126, 120, "Weigher of Oaths")])],
    edge=[("kh_brazier", 5)], bits=[],
    dressing=[("et_throne_stars", 85, 52, 13, P), *_round(85, 57, 14, 9.4, [("sk_lantern_pillar", 7), ("cs_crystal_lantern", 6), ("sk_lantern_pillar", 7), ("sk_lantern_pillar", 7), ("cs_crystal_lantern", 6), ("sk_lantern_pillar", 7)], (0, 180)),
              ("et_eighteen_chairs", 86, 128, 17, P), *_round(86, 135, 17, 11.4, [("th_chain_link", 6), ("kh_brazier", 6), ("cs_chain_pile", 4), ("cs_chain_pile", 4), ("kh_brazier", 6), ("th_chain_link", 6)], (0,)),
              ("et_banner", 40, 110, 8, P), ("et_banner", 132, 110, 8, P), ("hv_wall_chain", 28, 138, 11, P), ("hv_wall_chain", 146, 142, 11, P), ("et_statue", 66, 108, 9, P), ("et_statue", 106, 108, 9, P), ("di_rubble", 44, 152, 4, P), ("di_rubble", 126, 156, 4, P), ("di_rubble", 150, 124, 4, P)])

PLANS = {HALL: P_HALL, LOW: P_LOW, HIGH: P_HIGH, LIT: P_LIT, LAST: P_LAST}
KIT = CaveKit("eighteen_thrones", PLANS)
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = {n: [spots for _lvl, spots in p["packs"]] for n, p in PLANS.items()}
build, generate = KIT.build, KIT.generate


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)
