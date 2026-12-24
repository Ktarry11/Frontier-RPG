"""
Hand-built: Moonglade's three dungeons (docs/moonglade_deeps.md). Kyle, 18 Nov 2026: "One will be a corrupted druid one, the second will
be emerald dream style, third will be under lake".

What's waking is one thing seen from three sides. Long before the lake had a name, the elves caught the moon's reflection, drowned it and
locked it in. The Other Moon is awake now. Everybody who's asleep nearby is dreaming of the door it wants to come out by.

THE BARROW DENS (200x186, 58-60). The sleepers got up in the night, dragged their beds out of the wards and built a door with them. It's a fan:
every ward has a track worn in the floor by the beds, and every track goes the same way.
    The Turf Door ........... south, the way in
    The First Dormitory ..... south                         1 Warden Thornwake
    Mother Bristle's Hollow . south-west                    2 Mother Bristle
    The Ward of Nineteen .... south-east                    3 The Nineteen
    The Bed Yard ............ the middle                    4 Old Hollin
    The Night Ward .......... north-west                    5 The Night Nurse
    Duskmantle's Cell ....... north-east                    6 Selwyn Duskmantle
    The Threshold ........... north                         7 The Door
THE EMPTY GLADE (200x184, 58-60), through the Dreaming Arch. It's Moonglade back to front with nobody in it, and where the lake should be there's a hole
full of stars. The lake's up above you. It's a ring, so there's always another way round, and one way out into the middle.
    The Wrong Shore ......... south, the way in
    The Moved Path .......... south-west                    1 The Long Way Round
    The Other Nighthaven .... west                          2 Ysolde, Warden of Nobody
    Nobody's Garden ......... north-west                    3 Nobody's Garden
    The Lake's Place ........ the island in the middle      4 The Lake, Overhead
    The Quiet Longhouse ..... east                          5 The Man Who Went Back to Sleep
    The Sleeping Grove ...... north-east                    6 Keeper Remulos, Asleep
    The Moon's Pillow ....... north                         7 The Moon's Dream of Itself
THE DROWNED MOON (60 only), down the island's stair, two floors. The elves built the first floor to the shape of the thing they were locking up:
each hall's a phase of the moon, filling as you go down.
    The New Moon ............ south-west, the way in        1 The Stair-Keeper
    The Crescent ............ north-west                    2 High Priestess Ilsaveth
    The Half ................ north                         3 The Mirror-Wright
    The Fish Lock ........... the middle                    4 The Fish That Listened
    The Gibbous Hall ........ north-east                    5 The Tide Engine
    The Way to Full ......... south-east, and the way down
THE DROWNED MOON: THE FULL. One round floor, and it's the moon's own face.
    The Dark Side ........... south, where you land         6 The Moon's Guest
    The Full ................ all the rest of it            7 The Other Moon

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_moonglade_deeps
HARD CONTRACTS (world/portal_manager.py): DOOR and START below, one door each, and STAIR between the Drowned Moon's floors.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

DENS, GLADE, MOON, FULL = "The Barrow Dens", "The Empty Glade", "The Drowned Moon", "The Drowned Moon: The Full"
FLOORS = DUNGEONS = (DENS, GLADE, MOON, FULL)
REGION = {f: "Moonglade" for f in FLOORS}
SLUG = {DENS: "moonglade_dens", GLADE: "moonglade_empty", MOON: "moonglade_drowned", FULL: "moonglade_full"}
LEVELS = {DENS: (58, 60), GLADE: (58, 60), MOON: (60, 60), FULL: (60, 60)}
DOOR = {DENS: (100, 185), GLADE: (100, 183), MOON: (34, 175), FULL: (92, 183)}
START = {DENS: (100, 178), GLADE: (100, 176), MOON: (34, 168), FULL: (92, 176)}
SIZE = {DENS: (200, 186), GLADE: (200, 184), MOON: (216, 176), FULL: (184, 184)}
#: the stair between the Drowned Moon's floors: where it is, and where you stand coming back up it
STAIR, STAIR_BACK = (186, 150), (186, 143)
DESC = {
    DENS: "The wards are full of empty beds, and then they're just empty. Something heavy's been dragged along the floor, over and over, and all the "
          "marks go the same way. Somewhere ahead of you, somebody's hammering in his sleep.",
    GLADE: "It's Moonglade the wrong way round, and there's nobody in it. The kettle's on in every house. Where the lake ought to be there's a hole "
           "with stars at the bottom, and it's raining very gently, upward.",
    MOON: "The stair's dry. The lake's held off by nothing you can see, and there are fish looking in. The first hall's quite dark, and the next "
          "one has a thin bright edge to it, like something opening an eye.",
    FULL: "The floor's white and cold and it curves away from you. It isn't a floor. There are chains as thick as a house going down into it, and most "
          "of them are broken.",
}
MG, FE, DM, AZ, WT, CS = ("moonglade/ground/mg_", "feralas/ground/fe_", "dire_maul/ground/dm_", "azshara/ground/az_", "worldtree/ground/wt_",
                          "caelora/ground/cs_")
_bare = dict(edge=[], bits=[])


def ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def rows(props, h, xs, ys, how="core"):
    props = (props,) if isinstance(props, str) else props
    out = []
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            p = props[(i + j) % len(props)]
            if p:
                out.append((p, x, y, h, how))
    return out


def track(x0, y0, x1, y1, w=3.4):
    """The mark the beds left, from one place to the next."""
    far = math.hypot(x1 - x0, y1 - y0)
    nx, ny = (y1 - y0) / far, -(x1 - x0) / far
    n = max(3, int(far / 4))
    left, right = [], []
    for i in range(n + 1):                              # nobody drags a bed in a straight line
        t = i / n
        sway, wide = 1.1 * math.sin(i * 1.7 + x0), w / 2 * (.75 + .3 * math.sin(i * 2.3 + y0))
        x, y = x0 + (x1 - x0) * t + nx * sway, y0 + (y1 - y0) * t + ny * sway
        left.append((round(x + nx * wide, 2), round(y + ny * wide, 2)))
        right.append((round(x - nx * wide, 2), round(y - ny * wide, 2)))
    return poly(*left, *right[::-1])


def arc(cx, cy, r, a0, a1, step=8):
    return [(round(cx + r * math.cos(math.radians(a)), 1), round(cy + r * math.sin(math.radians(a)), 1))
            for a in range(a0, a1 + (1 if a1 > a0 else -1), step if a1 > a0 else -step)]


# ================================================================================================ THE BARROW DENS
_ROOTS = [("mg_glow_mushroom_ring", 3), ("ash_root_curtain", 5), ("mg_fern", 3), ("mg_silver_mushrooms", 3), ("mg_mossy_log", 3)]
_WARD = [("md_bed_left", 3), ("ash_travel_trunks", 2), ("mg_dream_cot", 3), ("mw_letter_bedroll", 2), ("md_bed_askew", 3), ("ash_moon_lantern", 4)]
_COTS = ("mg_dream_cot", None, "md_bed_askew", None, None, "md_bed_left")
PLANS = {DENS: dict(
    seed=1401,
    rooms={
        "The Turf Door": room(lobes((100, 170, 22, 12), (86, 162, 11, 8), (114, 162, 11, 8)), "earth", edge=_ROOTS),
        "The First Dormitory": room(rect(66, 124, 134, 152, 5), "flags", edge=_WARD),
        "Mother Bristle's Hollow": room(lobes((36, 134, 27, 20), (24, 118, 14, 12)), "litter",
                                        edge=[("mg_berry_bush", 3), ("mg_mossy_log", 3), ("mg_fern", 3), ("ash_root_curtain", 5), ("mg_shore_boulders", 4)]),
        "The Ward of Nineteen": room(lobes((164, 134, 27, 20), (177, 118, 14, 12)), "boards", edge=[("ash_moon_lantern", 4), ("md_bed_left", 3), ("ash_travel_trunks", 2)]),
        "The Bed Yard": room(rect(70, 76, 130, 108, 9), "boards", edge=[("ash_log_pile", 3), ("md_bed_pile", 6), ("mg_woodpile", 3), ("md_bed_askew", 3)]),
        "The Night Ward": room(rect(14, 64, 60, 100, 6), "ward", edge=[("mg_dream_cot", 3), ("dm_candelabrum", 3), ("md_bed_left", 3), ("mg_moon_lilies", 2)]),
        "Duskmantle's Cell": room(lobes((166, 84, 27, 20), (178, 70, 13, 11)), "moss", edge=[("mg_nightbloom", 2), ("ash_moon_rune_stone", 4), ("mg_moon_crystals", 3), ("mg_star_flowers", 2)]),
        "The Threshold": room(lobes((100, 36, 46, 22), (100, 22, 27, 14)), "moss", edge=[("md_bed_pile", 6), ("mg_moon_crystals", 3), ("md_bed_askew", 3), ("mg_glow_mushroom_ring", 3)]),
        "_d1": room(track(84, 150, 99, 108), "track", **_bare), "_d2": room(track(118, 150, 101, 108), "track", **_bare),
        "_d3": room(track(46, 142, 34, 112), "track", **_bare), "_d4": room(track(34, 100, 48, 66), "track", **_bare),
        "_d5": room(track(152, 140, 166, 112), "track", **_bare), "_d6": room(track(166, 102, 154, 68), "track", **_bare),
        "_d7": room(track(62, 48, 96, 26, 4.4), "track", **_bare), "_d8": room(track(138, 48, 104, 26, 4.4), "track", **_bare),
        "_d9": room(track(73, 90, 98, 100), "track", **_bare), "_d10": room(track(127, 90, 102, 100), "track", **_bare),
        "_the light it lets in": room(lobes((100, 25, 15, 8)), "moon", **_bare),
        "_c1": room(lobes((12, 150, 7, 7)), "earth", **_bare), "_c2": room(lobes((188, 150, 7, 7)), "earth", **_bare),
        "_c3": room(lobes((100, 60, 9, 5)), "earth", **_bare),
    },
    links=[([(100, 160), (100, 150)], 13, "earth"), ([(68, 138), (54, 136)], 10, "track"), ([(132, 138), (146, 136)], 10, "track"),
           ([(100, 126), (100, 106)], 11, "track"), ([(32, 112), (34, 98)], 10, "track"), ([(168, 112), (166, 100)], 10, "track"),
           ([(58, 84), (74, 92)], 9, "track"), ([(142, 86), (126, 92)], 9, "track"), ([(46, 68), (56, 54), (66, 44)], 11, "track"),
           ([(156, 70), (144, 54), (134, 44)], 11, "track"), ([(20, 142), (13, 148)], 6, "earth"), ([(182, 142), (187, 148)], 6, "earth"),
           ([(100, 80), (100, 60)], 6, "earth")],
    floors={"earth": (MG + "barrow_earth", 1.0), "flags": (MG + "barrow_flags", .95), "litter": (MG + "dew_litter", .8), "boards": (WT + "heartwood_floor", .62),
            "ward": (MG + "pale_stone", .74), "moss": (MG + "glow_moss", .85), "track": (MG + "root_earth", .72), "moon": (MG + "silver_meadow", 1.25)},
    walls={"wall": (MG + "root_floor", .5)},
    glows=[("moon", (205, 225, 255), 5.0, .46), ("moss", (120, 170, 230), 1.6, .10)],
    bosses=[(100, 137, "Warden Thornwake"), (38, 132, "Mother Bristle"), (164, 134, "The Nineteen"), (100, 90, "Old Hollin"), (36, 82, "The Night Nurse"),
            (164, 84, "Selwyn Duskmantle"), (100, 30, "The Door")], final="The Door",
    dressing=[("md_bed_door", 100, 14, 13, "wall"), *rows(_COTS, 3, (76, 86, 114, 124), (131, 147)),
              ("md_bed_pile", 80, 85, 7, "core"), ("md_bed_pile", 120, 85, 7, "core"), ("ash_sawbuck", 90, 100, 3, "core"), ("ash_sawbuck", 112, 100, 3, "core"),
              ("ash_log_pile", 78, 102, 3, "core"), ("ash_moon_lantern", 90, 80, 4, "core"), ("ash_moon_lantern", 110, 80, 4, "core"),
              *rows("mg_dream_cot", 3, (24, 48), (72, 82, 92)), ("dm_candelabrum", 36, 72, 3, "core"),
              ("dm_candelabrum", 30, 94, 3, "core"), ("dm_candelabrum", 42, 94, 3, "core"),
              ("ash_sleeping_nightsaber", 22, 116, 3, "core"), ("mg_ancient_oak", 24, 134, 8, "core"), ("mg_antlers", 46, 146, 2, "core"),
              *ring("mg_moonstone", 5, 165, 84, 15, 11, (20, 90, 160, 215, 325)), ("mg_twisted_tree", 180, 70, 7, "core"),
              ("mw_letter_bedroll", 152, 126, 2, "core"), ("mw_letter_bedroll", 176, 126, 2, "core"), ("mw_letter_bedroll", 150, 144, 2, "core"),
              ("mw_letter_bedroll", 178, 144, 2, "core"), ("moj_bedrolls", 180, 116, 3, "core"),
              ("md_bed_pile", 74, 28, 7, "core"), ("md_bed_pile", 126, 28, 7, "core"), ("md_bed_pile", 66, 40, 6, "core"), ("md_bed_pile", 134, 40, 6, "core"),
              ("mg_moon_lantern", 86, 168, 4, "core"), ("mg_moon_lantern", 114, 168, 4, "core"), ("mg_warden_post", 92, 158, 4, "core")],
    bits=[("mg_star_flowers", 1), ("mg_fern", 1)], chests=[(12, 150), (188, 150), (100, 60), (22, 112), (180, 114)],
)}

# ================================================================================================ THE EMPTY GLADE
_WOOD = [("mg_violet_tree", 8), ("mg_flower_hedge", 3), ("mg_blossom_tree", 7), ("mg_lupins", 2), ("mg_silver_birch", 7), ("mg_gold_flowers", 2)]
_GRNS = [("mg_willow", 8), ("mg_gold_flowers", 2), ("fe_dream_sapling", 6), ("mg_lupins", 2)]
PLANS[GLADE] = dict(
    seed=1402,
    rooms={
        "_under_sky": room(lobes((100, 94, 52, 41)), "sky", **_bare),
        "The Wrong Shore": room(lobes((100, 160, 27, 15), (120, 152, 14, 10)), "grass", edge=_WOOD),
        "The Moved Path": room(lobes((46, 144, 27, 16), (62, 152, 14, 9)), "grass", edge=_WOOD),
        "The Other Nighthaven": room(lobes((27, 98, 21, 31)), "clover", edge=[("mg_flower_hedge", 3), ("ash_moon_lantern", 4), ("mg_rain_barrel", 3), ("mg_lupins", 2)]),
        "Nobody's Garden": room(lobes((46, 44, 28, 19), (30, 36, 13, 11)), "flowers", edge=[("mg_garden_beds", 4), ("mg_flower_hedge", 3), ("fe_dream_flowers", 2), ("mg_blossom_tree", 7)]),
        "The Quiet Longhouse": room(lobes((173, 98, 21, 31)), "clover", edge=[("mg_flower_hedge", 3), ("mg_bench_shelter", 4), ("mg_woodpile", 3), ("mg_lupins", 2)]),
        "The Shore Nobody Walks": room(lobes((154, 144, 27, 16)), "grass", edge=_GRNS),
        "The Sleeping Grove": room(lobes((154, 44, 28, 19), (170, 36, 13, 11)), "grass", edge=_GRNS),
        "The Moon's Pillow": room(lobes((100, 26, 33, 17)), "petals", edge=[("mg_moon_lilies", 2), ("mg_silver_birch", 7), ("mg_star_flowers", 2), ("mg_blossom_tree", 7)]),
        "The Lake's Place": room(lobes((100, 94, 17, 12)), "bed", edge=[("mg_reed_bed", 3), ("mg_sunken_stone", 3)]),
        # the paths, that go where they like
        "_p1": room(poly((36, 150), (52, 138), (66, 146), (64, 151), (52, 144), (40, 154)), "path", **_bare),
        "_p2": room(poly((24, 74), (30, 74), (34, 96), (28, 122), (22, 122), (28, 96)), "path", **_bare),
        "_p3": room(poly((170, 74), (176, 74), (172, 96), (178, 122), (172, 122), (166, 96)), "path", **_bare),
        "_p4": room(poly((92, 170), (96, 170), (90, 156), (100, 146), (97, 143), (84, 156)), "path", **_bare),
        "_the moon on the floor": room(lobes((100, 24, 13, 8)), "moon", **_bare),
        "_c1": room(lobes((8, 58, 6, 6)), "grass", **_bare), "_c2": room(lobes((192, 58, 6, 6)), "grass", **_bare),
    },
    links=[([(80, 154), (66, 150)], 12, "grass"), ([(36, 134), (30, 122)], 13, "grass"), ([(28, 72), (38, 58)], 13, "clover"), ([(68, 38), (76, 32)], 12, "flowers"),
           ([(124, 152), (138, 148)], 12, "grass"), ([(164, 134), (170, 122)], 13, "grass"), ([(172, 72), (162, 58)], 13, "clover"), ([(132, 38), (124, 32)], 12, "grass"),
           ([(100, 148), (100, 102)], 8, "bed"), ([(20, 72), (9, 60)], 6, "grass"), ([(180, 72), (191, 60)], 6, "grass")],
    solid_floors=("sky",),
    floors={"sky": (MG + "night_sky", .72), "grass": (MG + "grass", .98), "clover": (MG + "clover", .95), "flowers": (MG + "dream_flowers", .95), "petals": (MG + "petal_carpet", .95),
            "bed": (MG + "lake_moonstone", 1.0), "path": (MG + "footpath", 1.05), "moon": (MG + "silver_meadow", 1.25)},
    walls={"wall": (MG + "deep_shade", .8)},
    glows=[("moon", (225, 235, 255), 5.0, .44), ("bed", (140, 210, 255), 2.4, .20), ("sky", (110, 130, 230), 2.0, .07)],
    bosses=[(48, 145, "The Long Way Round"), (28, 98, "Ysolde, Warden of Nobody"), (46, 46, "Nobody's Garden"), (100, 93, "The Lake, Overhead"),
            (172, 98, "The Man Who Went Back to Sleep"), (154, 46, "Keeper Remulos, Asleep"), (100, 27, "The Moon's Dream of Itself")],
    final="The Moon's Dream of Itself",
    dressing=[("mg_elf_house", 16, 86, 9, "core"), ("mg_elf_cottage", 38, 82, 8, "core"), ("mg_elf_inn", 14, 112, 9, "core"), ("mg_elf_house", 40, 116, 8, "core"),
              ("mg_wakened_longhouse", 182, 84, 10, "core"), ("mg_cabin", 162, 82, 7, "core"), ("mg_memory_wall", 184, 112, 5, "core"), ("mg_infirmary", 162, 118, 7, "core"),
              ("mg_shrine_of_remulos", 168, 34, 11, "core"), ("mg_moonwell", 142, 36, 5, "core"), *ring("mg_moonstone", 5, 100, 26, 24, 12, (0, 30, 150, 180, 212, 328)),
              ("mg_great_moonwell", 100, 16, 7, "wall"), ("mg_dreaming_arch", 100, 166, 9, "core"), ("mg_garden_beds", 34, 50, 4, "core"), ("mg_garden_beds", 58, 38, 4, "core"),
              ("mg_garden_beds", 36, 38, 4, "core"), ("fe_garden_bed", 58, 52, 3, "core"), ("mg_dream_motes", 48, 32, 3, "core"),
              ("ash_signpost", 40, 136, 4, "core"), ("ash_signpost", 56, 136, 4, "core"), ("ash_signpost", 60, 156, 4, "core"), ("ash_signpost", 34, 150, 4, "core"),
              ("mg_pier", 146, 134, 5, "core"), ("mg_dream_cot", 170, 106, 3, "core"), ("mg_dream_motes", 176, 102, 3, "core"),
              ("mg_reed_bed", 90, 88, 3, "core"), ("mg_reed_bed", 111, 88, 3, "core"), ("mg_sunken_stone", 88, 98, 3, "core"), ("mg_sunken_stone", 113, 98, 3, "core"),
              *[(p, x, y, h, "wall") for p, x, y, h in (("mg_lily_cluster", 74, 90, 3), ("mg_lily_cluster", 126, 80, 3), ("mg_lily_cluster", 118, 116, 3), ("mg_lily_cluster", 78, 114, 3))]],
    bits=[("mg_star_flowers", 1), ("mg_gold_flowers", 1), ("mg_white_rabbits", 1)], chests=[(8, 58), (192, 58), (28, 34), (174, 34), (166, 150)],
)

# ================================================================================================ THE DROWNED MOON
_HALL = [("dm_column_w", 5), ("dm_lamp_w", 4), ("ash_moon_sigil_stone", 4), ("dm_column_r", 4)]
_CX, _CY = 50, 82
PLANS[MOON] = dict(
    seed=1403,
    rooms={
        "The New Moon": room(lobes((34, 146, 24, 21)), "dark", edge=[("ash_moon_sigil_stone", 4), ("dm_column_r", 4), ("dm_lamp_r", 4)]),
        # a crescent: the outside of one circle and the inside of another
        "The Crescent": room(poly(*arc(_CX, _CY, 34, 100, 310), *arc(_CX + 17, _CY - 1, 26, 292, 116)), "pale", **_bare),
        "The Half": room(poly((104, 16), (104, 80), *arc(104, 48, 32, 90, 270)), "marble", wall="wall", **_bare),
        "_its dark half": room(poly((104, 20), (104, 76), *arc(104, 48, 28, 88, -88)), "dark", **_bare),
        "The Gibbous Hall": room(lobes((168, 62, 34, 30)), "marble", edge=_HALL),
        "_its edge": room(poly(*arc(168, 62, 33, 120, 240), *arc(186, 62, 38, 216, 144)), "dark", **_bare),
        "The Fish Lock": room(rect(78, 104, 138, 142, 7), "mosaic", edge=[("dm_lamp_w", 4), ("az_drowned_obelisk", 5), ("dm_column_r", 4), ("az_barnacle_statue", 5)]),
        "The Way to Full": room(lobes((184, 136, 22, 19)), "pale", edge=_HALL),
        "_the stair": room(lobes((186, 150, 7, 5)), "dark", **_bare),
        "_c1": room(lobes((10, 118, 6, 6)), "dark", **_bare), "_c2": room(lobes((206, 104, 6, 6)), "dark", **_bare), "_c3": room(lobes((108, 158, 8, 6)), "mosaic", **_bare),
    },
    links=[([(34, 128), (38, 110)], 11, "dark"), ([(66, 52), (78, 44)], 10, "pale"), ([(130, 50), (140, 56)], 11, "marble"), ([(46, 112), (80, 122)], 9, "mosaic"),
           ([(136, 120), (164, 132)], 9, "mosaic"), ([(172, 88), (180, 120)], 11, "marble"), ([(18, 132), (11, 120)], 6, "dark"),
           ([(198, 80), (205, 102)], 6, "dark"), ([(108, 140), (108, 156)], 6, "mosaic")],
    pools=[(108, 122, 13, 8, 0), (84, 108, 4, 3, 0), (132, 138, 4, 3, 0)], water=(MG + "lake_ripple", .75, MG + "lake_deepest", .8), solid_pools=0.8,
    floors={"dark": (MG + "moon_flags", .52), "pale": (MG + "pale_stone", 1.0), "marble": (CS + "silver_marble", .74), "mosaic": (AZ + "moon_mosaic", .74)},
    walls={"wall": (MG + "lake_deep", .5)}, more_doors=[STAIR],
    glows=[("pale", (200, 220, 255), 3.0, .22), ("marble", (200, 220, 255), 2.4, .16), ("pool", (120, 180, 255), 2.4, .3)],
    bosses=[(34, 144, "The Stair-Keeper"), (24, 82, "High Priestess Ilsaveth"), (100, 48, "The Mirror-Wright"), (108, 134, "The Fish That Listened"), (168, 62, "The Tide Engine")],
    final="The Tide Engine",
    dressing=[*[(p, round(x), round(y), 5, "core") for p, (x, y) in zip(("dm_column_w", "ash_elune_statue") * 4, arc(_CX, _CY, 30.5, 120, 296, 25))],
              *[("dm_lamp_w", round(x), round(y), 4, "core") for (x, y) in arc(_CX, _CY, 30.5, 132, 290, 50)],
              ("ash_elune_statue", 82, 34, 6, "core"), ("dm_lamp_w", 78, 62, 4, "core"), ("dm_orrery", 90, 28, 5, "core"), ("dm_orrery", 90, 70, 5, "core"),
              *rows("dm_column_w", 5, (112,), (26, 38, 62, 74)), *rows("az_arcane_crystal", 4, (126,), (34, 64)), ("dm_lamp_r", 120, 26, 4, "core"), ("dm_lamp_r", 120, 72, 4, "core"),
              *ring("md_chain_anchor", 4, 168, 62, 21, 17, (35, 145, 215, 325)), ("dm_fountain_w", 168, 42, 5, "core"), ("az_mana_tower", 192, 66, 7, "core"),
              ("ash_moon_lantern", 24, 158, 4, "core"), ("ash_moon_lantern", 44, 158, 4, "core"), ("ash_overgrown_steps", 34, 130, 4, "wall"),
              ("ash_elune_statue", 172, 130, 6, "core"), ("ash_elune_statue", 198, 130, 6, "core"), ("dm_pylon_live", 176, 148, 4, "core"), ("dm_pylon_live", 196, 148, 4, "core"),
              ("mg_lily_cluster", 104, 119, 3, "wall"), ("mg_lily_cluster", 113, 124, 3, "wall")],
    bits=[("mg_moonstone_ring", 1), ("mg_silver_mushrooms", 1)], chests=[(10, 118), (206, 104), (108, 158), (98, 22), (182, 80)],
)
PLANS[FULL] = dict(
    seed=1404,
    rooms={
        "The Dark Side": room(lobes((92, 162, 30, 17)), "dark", edge=[("dm_column_r", 4), ("az_drowned_obelisk", 5), ("ash_moon_sigil_stone", 4), ("dm_lamp_r", 4)]),
        "The Full": room(lobes((92, 78, 66, 60)), "moon", edge=[]),
        "_the bright of it": room(lobes((92, 72, 26, 22)), "bright", **_bare),
        "_sea1": room(lobes((52, 58, 17, 12), (62, 68, 11, 8)), "sea", **_bare), "_sea2": room(lobes((126, 96, 19, 12), (136, 84, 10, 9)), "sea", **_bare),
        "_sea3": room(lobes((70, 116, 15, 9)), "sea", **_bare), "_sea4": room(lobes((116, 38, 15, 8)), "sea", **_bare),
        "_c1": room(lobes((10, 30, 6, 6)), "dark", **_bare), "_c2": room(lobes((174, 30, 6, 6)), "dark", **_bare),
    },
    links=[([(92, 148), (92, 132)], 13, "dark"), ([(12, 34), (40, 48)], 6, "dark"), ([(172, 34), (144, 48)], 6, "dark")],
    pools=[(42, 86, 9, 7, 0), (138, 60, 8, 6, 0), (100, 118, 7, 5, 0), (72, 34, 7, 5, 0), (128, 116, 6, 5, 0)], water=(MG + "black_pool", .7, MG + "black_pool", .4), solid_pools=0.85,
    floors={"dark": (MG + "moon_flags", .5), "moon": (MG + "moon_rock", .72), "bright": (MG + "moon_rock", .84), "sea": (MG + "moon_sea", 1.0)},
    walls={"wall": (MG + "lake_deepest", .5)},
    glows=[("bright", (215, 228, 255), 5.0, .16), ("moon", (190, 210, 255), 2.0, .05)],
    bosses=[(92, 158, "The Moon's Guest"), (92, 72, "The Other Moon")], final="The Other Moon",
    dressing=[*ring("md_chain_anchor", 6, 92, 78, 55, 48, (18, 50, 130, 162, 200, 235, 305, 340)), *ring("md_silver_chain", 9, 92, 76, 41, 34, (35, 145, 218, 322)),
              ("dm_lamp_w", 80, 134, 4, "core"), ("dm_lamp_w", 104, 134, 4, "core"), ("az_wreck_prow", 74, 158, 6, "core"), ("ash_elune_statue", 112, 156, 6, "core"),
              ("az_noble_statue", 118, 166, 5, "core")],
    bits=[("mg_moonstone_ring", 1)], chests=[(10, 30), (174, 30), (70, 162)],
)

# ------------------------------------------------------------------------------------------------ who's in them
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
SW, PR, LB, BS, WK = "Barefoot Druid", "Pillow Root", "Low Bear", "Bedside Shade", "Sleepwalking Wakened"
DH, ST, TR, DR, PT, ER = "Green Dream Hound", "Dreamt Stag", "Dreamt Treant", "Drowsing Drake", "Drifting Thought", "Empty Robe"
DS, DN, LW, MW, BE, PC = "Drowned Sentinel", "Drowned Novice", "Lock Warden", "Living Moonwater", "Blind Cave Eel", "Pale Crayfish"
TRASH = {
    DENS: [(58, 100, 160, (PR, SW, PR, SW)), (58, 82, 140, (SW, WK, SW, BS)), (58, 118, 140, (WK, SW, WK, PR)), (58, 58, 138, (LB, PR, LB, PR)),
           (59, 26, 118, (LB, LB, PR, LB)), (59, 144, 138, (WK, WK, BS, WK)), (59, 176, 118, (WK, SW, BS, WK)), (59, 100, 114, (SW, SW, BS, PR)),
           (59, 84, 96, (SW, WK, SW, WK)), (59, 116, 96, (WK, SW, WK, SW)), (59, 34, 102, (BS, PR, BS, SW)), (59, 166, 104, (SW, BS, SW, PR)),
           (60, 50, 72, (BS, BS, SW, BS)), (60, 148, 74, (SW, BS, SW, LB)), (60, 60, 48, (SW, WK, BS, SW, WK)), (60, 140, 48, (WK, SW, BS, WK, SW)),
           (60, 82, 38, (BS, SW, BS, PR)), (60, 118, 38, (BS, WK, BS, PR))],
    GLADE: [(58, 100, 158, (PT, ST, PT, ST)), (58, 122, 152, (DH, DH, ST, DH)), (58, 72, 152, (ER, PT, ER, TR)), (58, 32, 146, (TR, DH, TR, PT)),
            (59, 34, 126, (ER, ER, PT, ER)), (59, 24, 78, (ER, DH, ER, DR)), (59, 34, 62, (TR, TR, PT, TR)), (59, 62, 38, (DR, TR, PT, TR)),
            (58, 150, 142, (DH, ST, DH, ST)), (59, 166, 128, (ER, PT, ER, DH)), (59, 176, 76, (DH, ER, DH, PT)), (59, 164, 62, (ST, DR, ST, TR)),
            (59, 138, 42, (DR, DR, PT, DR)), (59, 100, 126, (PT, DR, PT, PT)), (60, 82, 30, (ER, DR, PT, ER, DR)), (60, 118, 30, (DR, ER, PT, DR, ER))],
    MOON: [(60, 36, 120, (DS, DN, DS, DN)), (60, 40, 106, (BE, PC, BE, PC)), (60, 20, 66, (DN, DS, DN, MW)), (60, 44, 53, (DS, LW, DS, DN)),
           (60, 80, 46, (LW, DN, LW, DN)), (60, 118, 48, (MW, MW, DN, MW)), (60, 62, 116, (PC, BE, PC, BE)), (60, 90, 134, (BE, MW, BE, PC)),
           (60, 128, 112, (PC, PC, MW, BE)), (60, 142, 58, (LW, DS, LW, MW)), (60, 176, 82, (LW, LW, DN, DS, LW)), (60, 154, 126, (BE, MW, PC, BE)),
           (60, 180, 124, (DS, LW, DN, DS)), (60, 186, 138, (DS, MW, DS, DN, LW))],
    FULL: [(60, 92, 140, (DS, LW, DN, DS, LW)), (60, 60, 98, (MW, MW, DN, MW)), (60, 124, 82, (LW, MW, DS, MW)), (60, 58, 46, (DN, DS, DN, DS, MW)),
           (60, 124, 46, (MW, LW, MW, DN)), (60, 92, 112, (DS, DN, LW, DS))],
}
EFFECTS = {
    DENS: dict(shade={"layer": "shade_cave_vignette", "strength": 0.24}, particles={"sprites": ["p_mote_arcane"], "count": 8, "size": 0.35, "fall": -2, "wind": 1, "sway": 8, "spin": 0}),
    GLADE: dict(particles={"sprites": ["p_mote_arcane"], "count": 16, "size": 0.4, "fall": -9, "wind": 1, "sway": 6, "spin": 0}),
    MOON: dict(shade={"layer": "shade_cave_vignette", "strength": 0.22}, particles={"sprites": ["p_mote_arcane"], "count": 7, "size": 0.3, "fall": -4, "wind": 0, "sway": 6, "spin": 0}),
}
EFFECTS[FULL] = EFFECTS[MOON]


def packs(name):
    """[(level, [(x, y, creature)])]"""
    return [(lvl, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (lvl, x, y, who) in TRASH[name]]


for _f, _p in PLANS.items():
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug=SLUG[_f],
              baked=f"assets/tiles/moonglade/baked_{SLUG[_f][10:]}", packs=packs(_f), effects=EFFECTS[_f])
    _p.setdefault("chests", [])
KIT = CaveKit("moonglade_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)


if __name__ == "__main__":
    for f in FLOORS:
        z = KIT.generate(f)
        print(f, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == f])
