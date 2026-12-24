"""
Hand-built: the Caverns of Time's five dungeons (docs/caverns_of_time_brief.md). Level 60, heroic only, item level 69, seven bosses each.

THE MAKERS' YARD (220x200), in the Unfinished Hills. Whoever made the animals has gone home for the day. The place is one hand pressed into the clay: a
wrist, a palm and five fingers, and every fingertip is a bench where somebody was trying something. There are two ways round at the tips.
    The Wrist ............... south, the way in              1 The Offcut
    The Bench of Legs ....... the little finger, west        2 Legs, Assorted
    The Half-Pond ........... the ring finger                3 The Horse That Was Meant to Be a Fish
    The Colour Room ......... the middle finger, north       4 The Colour That Got Out
    The Kiln ................ the first finger               5 The Kiln, Still Hot
    The Palm ................ the middle                     6 The Wheel
    The Shelf at the End .... the thumb, east                7 The First Attempt
THE HOUR THAT STUCK, in the Stopped Sea, three floors of a lighthouse. It's the same room three times with the clock a bit further on: on the first floor
the supper's on the table, on the second the sea's come in, and on the last there's no glass in the windows. The lamp shaft's down the middle of all three.
    Ten Past ................ the ground floor               1 The Kettle, Just Boiling    2 Wren Adley, Who's Only Just Started
    Half Past ............... the next one up                3 The Boat Coming In          4 Wren Adley, Half an Hour Later
    One Minute To ........... the lamp room                  5 The Gull, the Window, the Glass    6 The Last Stroke    7 The Keeper of the Stuck Hour
THE FESTIVAL HOUSE (216x190), off the Moon Road. A nobleman's house on a party night, and every guest thinks that one of the others is ill.
    The Carriage Court ...... south, the way in
    The Receiving Hall ...... south                          1 The Doorman, Who Looked at Your Tongue
    The Supper Room ......... west                           2 The Cook Who Tasted Everything
    The Card Room ........... east                           3 The Lady With All the Red Cards
    The Long Gallery ........ north-west                     4 Doctor Maerel, Quite Well, Thank You
    The Glasshouse .......... north-east                     5 The Rose That Was Fed
    The Ballroom ............ the middle                     6 The Ninth Dance
    The Red Bedroom ......... north                          7 The Guest Who Brought It
THE NINTH GENERATION (210x196), in the Long Burning. A Legion academy: a yard with six rooms round it like the points of a star, and it's the week
of the exams.
    The Register ............ south, the way in              1 Sergeant Ruk, Who Takes the Register
    The Kitchens ............ south-west                     2 Mistress Vhal, School Dinners
    The Specimen Room ....... north-west                     3 The Skeleton From the Biology Cupboard
    The Games Field ......... south-east                     4 Mister Gort, Games
    The Reading Room ........ north-east                     5 Professor Nix, Dead Languages
    The Yard ................ the middle                     6 The Headmistress
    The Great Hall .......... north                          7 The Valedictorian
THE OLD DRAG, under Old Orgrimmar, two floors, each older than the last. The first floor is the street, still going up the hill with nobody on it, and
its shops are down the sides. The second is what was here before the street.
    The Buried Gate ......... south, the way in              1 The Street-Sweeper
    The Auction House ....... west                           2 The Auctioneer, Going Twice
    The Bank ................ the middle                     3 Whatever's in Box Eleven
    The Gladiators' Hall .... east                           4 The Champion Nobody Told
    The First Camp .......... the floor below, south         5 The First Smith
    The First Grave ......... west                           6 The First One They Buried
    The Ravine .............. north                          7 What the City Sat On

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_caverns_deeps
HARD CONTRACTS (world/portal_manager.py): DOOR and START below, and STAIRS between the floors.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

YARD, HOUR, HALF, MINUTE = "The Makers' Yard", "The Hour That Stuck", "The Hour That Stuck: Half Past", "The Hour That Stuck: One Minute To"
HOUSE, NINTH, DRAG, CAMP = "The Festival House", "The Ninth Generation", "The Old Drag", "The Old Drag: The First Camp"
FLOORS = DUNGEONS = (YARD, HOUR, HALF, MINUTE, HOUSE, NINTH, DRAG, CAMP)
#: the dungeon a floor belongs to
WHOLE = {YARD: YARD, HOUR: HOUR, HALF: HOUR, MINUTE: HOUR, HOUSE: HOUSE, NINTH: NINTH, DRAG: DRAG, CAMP: DRAG}
REGION = {YARD: "The Unfinished Hills", HOUR: "The Stopped Sea", HALF: "The Stopped Sea", MINUTE: "The Stopped Sea", HOUSE: "The Moon Road", NINTH: "The Long Burning",
          DRAG: "Under the Drag", CAMP: "Under the Drag"}
SLUG = {YARD: "yard", HOUR: "hour", HALF: "half", MINUTE: "minute", HOUSE: "house", NINTH: "ninth", DRAG: "drag", CAMP: "camp"}
LEVELS = {f: (60, 60) for f in FLOORS}
#: where a floor's door is outside, and where you stand when you come back out
OUTSIDE = {YARD: (176, 14), HOUR: (176, 146), HOUSE: (104, 20), NINTH: (142, 10), DRAG: (86, 134)}
DOOR = {YARD: (110, 199), HOUR: (86, 171), HALF: (86, 3), MINUTE: (3, 86), HOUSE: (108, 189), NINTH: (105, 195), DRAG: (100, 189), CAMP: (92, 179)}
START = {YARD: (110, 191), HOUR: (86, 163), HALF: (86, 11), MINUTE: (11, 86), HOUSE: (108, 181), NINTH: (105, 187), DRAG: (100, 181), CAMP: (92, 171)}
SIZE = {YARD: (220, 200), HOUR: (172, 172), HALF: (172, 172), MINUTE: (172, 172), HOUSE: (216, 190), NINTH: (210, 196), DRAG: (200, 190), CAMP: (184, 180)}
#: a short way out past each last boss, back to the same place outside: floor -> (the door, the link that reaches it)
FAST = {YARD: ((218, 112), [(204, 112), (218, 112)]), MINUTE: ((86, 170), [(86, 158), (86, 170)]), HOUSE: ((86, 2), [(86, 18), (86, 2)]), NINTH: ((82, 2), [(82, 20), (82, 2)]), CAMP: ((92, 2), [(92, 22), (92, 2)])}
#: the stairs up and down: (floor, where it is, the floor it goes to, where you stand coming back by it)
STAIRS = [(HOUR, (86, 8), HALF, (86, 15)), (HALF, (8, 86), MINUTE, (15, 86)), (DRAG, (84, 14), CAMP, (84, 22))]
DESC = {
    YARD: "It smells of wet clay in here. There are fingerprints on everything, and every one of them's as wide as you are. Somebody's left the lamps lit, and a coat on the "
          "hook, as if they'd only gone out for some air.",
    HOUR: "The door shuts behind you by itself. The table's laid, and there's steam coming off the kettle, and it isn't moving. Somebody upstairs says, \"Is that you?\" "
          "They said it before you'd opened the door.",
    HALF: "It's the same room. The table's in the same place, and the tide's in, and the chairs are floating. \"Is that you?\" says somebody upstairs.",
    MINUTE: "It's the same room again. There's no glass in it now, and no roof, and the light's come all the way in. Nobody says anything.",
    HOUSE: "There's music, and it's a little too fast. Forty people turn round to look at you, and every one of them takes half a step back. \"Are you feeling quite well?\" "
           "says somebody, very kindly, from behind a fan.",
    NINTH: "There's a bell, and a great many boots, and then it's quiet. It's got a motto over the door. It says, 'We Won.' Somebody's added, in smaller writing, 'So Now "
           "What.'",
    DRAG: "It's the Drag. You'd know that bend anywhere. The shops are all here, with their shutters down, and there's rock where the sky ought to be.",
    CAMP: "There's no street down here. There's a ring of stones, and a few tents, and red earth that nobody'd ever built on. This is where they stopped walking.",
}
MG, FE, DM, AZ, WT, CS = "moonglade/ground/mg_", "feralas/ground/fe_", "dire_maul/ground/dm_", "azshara/ground/az_", "worldtree/ground/wt_", "caelora/ground/cs_"
SK, UF, DW, PL, OG = "sky/ground/", "underforge/ground/uf_", "deadwind/ground/dw_", "plaguelands/ground/pl_", "orgrimmar_city/materials/vot_"
_bare = dict(edge=[], bits=[])


def ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    props = (prop,) if isinstance(prop, str) else prop
    return [(props[i % len(props)], round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for i, d in enumerate(degs)]


def grid(props, h, xs, ys, how="core"):
    props = (props,) if isinstance(props, str) else props
    return [(p, x, y, h, how) for j, y in enumerate(ys) for i, x in enumerate(xs) for p in (props[(i + j) % len(props)],) if p]


def each(h, *rows, how="core"):
    return [(p, x, y, h, how) for (p, x, y) in rows]


PLANS = {}
# ================================================================================================ THE MAKERS' YARD
_TOOLS = [("na_beam_stack", 3), ("sk_rock_pillar", 5), ("sk_rune_plate", 3), ("sk_crystal_gold", 3)]
PLANS[YARD] = dict(
    seed=1601,
    rooms={
        "The Wrist": room(lobes((110, 178, 20, 17), (110, 164, 17, 11)), "clay", edge=_TOOLS),
        "The Palm": room(lobes((108, 126, 40, 28), (102, 112, 33, 22)), "slip", edge=[("sk_rock_pillar", 5), ("na_beam_stack", 3), ("sk_dais", 3)]),
        "The Bench of Legs": room(lobes((48, 104, 21, 10), (26, 88, 17, 16)), "boards", edge=[("sk_rock_pillar", 5), ("na_beam_stack", 3), ("wt_stone_cairn", 3)]),
        "The Half-Pond": room(lobes((74, 74, 12, 20), (64, 44, 18, 18)), "sand", edge=[("az_coral_cluster", 3), ("stv_shells", 2), ("stv_driftwood", 3), ("az_giant_clam", 3)]),
        "The Colour Room": room(lobes((108, 66, 12, 24), (110, 30, 19, 19)), "white", edge=[("sk_crystal_slab", 4), ("sk_crystal_gold", 3), ("az_coral_cluster", 3)]),
        "The Kiln": room(lobes((142, 74, 12, 21), (156, 44, 18, 18)), "ash", edge=[("ff_cold_forge", 4), ("na_beam_stack", 3), ("sk_rock_pillar", 5)]),
        "The Shelf at the End": room(lobes((168, 132, 24, 12), (194, 112, 19, 20)), "stone", edge=[("sk_giant_head", 5), ("sk_rock_pillar", 5), ("sk_dormant_golem", 5)]),
        "_wheel": room(lobes((108, 124, 21, 15)), "wheel", **_bare), "_wheel's middle": room(lobes((108, 124, 9, 6)), "clay", **_bare),
        "_red": room(lobes((101, 24, 6, 5)), "red", **_bare), "_blue": room(lobes((119, 27, 6, 5)), "blue", **_bare), "_gold": room(lobes((110, 38, 6, 4)), "gold", **_bare),
        "_spill": room(poly((106, 40), (113, 40), (112, 58), (115, 78), (109, 90), (105, 76), (107, 58)), "blue", **_bare),
        "_embers": room(lobes((156, 40, 11, 9)), "embers", **_bare),
        "_c1": room(lobes((84, 176, 6, 6)), "clay", **_bare), "_c2": room(lobes((8, 110, 5, 5)), "boards", **_bare),
    },
    links=[([(110, 162), (110, 148)], 15, "clay"), ([(74, 116), (58, 106)], 11, "slip"), ([(86, 100), (76, 86)], 11, "slip"), ([(106, 96), (108, 82)], 11, "slip"),
           ([(130, 102), (140, 88)], 11, "slip"), ([(142, 132), (156, 132)], 12, "slip"), ([(34, 76), (46, 60), (52, 52)], 7, "clay"), ([(172, 54), (188, 72), (194, 96)], 7, "clay"),
           ([(94, 174), (86, 176)], 5, "clay"), ([(16, 98), (9, 108)], 5, "boards")],
    pools=[(58, 40, 8, 6, 0), (70, 56, 5, 4, 0)], water=(MG + "shallows_sand", 1.05, MG + "lake_mid", .95), solid_pools=0.7,
    floors={"clay": (WT + "red_clay", .74), "slip": (AZ + "honey_clay", 1.0), "boards": ("caverns/ground/cv_g1_20", 1.0), "sand": (MG + "sand", 1.0),
            "white": (SK + "sk_white_stone", .95), "ash": (UF + "hearth_ash", .95), "stone": (CS + "pool_stone", .95), "wheel": (SK + "kh_mineral_granite", .8),
            "red": (AZ + "crimson_brush", 1.0), "blue": (CS + "sapphire_dust", 1.0), "gold": (SK + "sk_gold_flowers", 1.0), "embers": (UF + "molten_crust", .95)},
    walls={"wall": (AZ + "dig_earth", .62)},
    glows=[("embers", (255, 130, 50), 6.0, .5), ("blue", (90, 150, 255), 2.4, .2), ("gold", (255, 220, 110), 2.4, .2), ("red", (255, 100, 90), 2.4, .16), ("slip", (255, 220, 170), 2.0, .07)],
    bosses=[(110, 172, "The Offcut"), (24, 88, "Legs, Assorted"), (68, 32, "The Horse That Was Meant to Be a Fish"), (110, 30, "The Colour That Got Out"), (156, 50, "The Kiln, Still Hot"),
            (108, 124, "The Wheel"), (196, 112, "The First Attempt")], final="The First Attempt",
    dressing=[*ring(("cv_great_hammer", "cv_spare_boulders"), 5, 108, 124, 33, 20, (30, 150, 212, 328)), *each(8, ("cv_great_chisel", 86, 112), ("ab_crane", 134, 140), ("ab_crane", 80, 138)),
              *each(4, ("sk_dais", 14, 84), ("cv_clay_shelf", 24, 76), ("sk_dais", 36, 82), ("cv_clay_animals", 26, 100)), *each(5, ("sk_rock_pillar", 58, 100), ("cv_spare_peak", 122, 184)),
              *each(4, ("az_coral_arch", 52, 54), ("stv_sea_fans", 78, 34), ("stv_turtle_shell", 74, 46), ("cv_river_coil", 56, 30)),
              *each(4, ("sk_mosaic_fragment", 98, 36), ("sk_mosaic_fragment", 124, 38), ("sk_obelisk", 96, 18), ("sk_obelisk", 124, 18)),
              *each(5, ("ff_cold_forge", 146, 32), ("ff_cold_forge", 168, 34), ("moj_forge", 146, 56), ("moj_forge", 168, 54)),
              *each(7, ("sk_dormant_golem", 184, 108), ("sk_dormant_golem", 208, 104), ("cv_half_bear", 190, 98)), *each(5, ("sk_dormant_golem", 206, 122), ("sk_giant_stair", 180, 122), ("sk_giant_head", 160, 126)),
              *each(4, ("cv_clay_animals", 16, 94), ("cv_clay_shelf", 44, 106), ("fe_statue_head", 188, 118), ("ash_elf_statue_head", 200, 120), ("na_drafting_table", 104, 172), ("na_tool_table", 118, 178), ("na_tool_table", 86, 128), ("cv_plumb_frame", 132, 122))],
    bits=[("sk_mosaic_fragment", 1)], chests=[(84, 176), (8, 110), (66, 64), (164, 34), (206, 114)],
)


# ================================================================================================ THE HOUR THAT STUCK
def _tower(seed, floor, chamber, wall, extra_rooms, pools, glows, dressing, bosses, final, wide=False, **more):
    """One floor of the lighthouse: a round room with the lamp shaft down the middle, and four chambers where the quarters of a clock are."""
    c = 86
    rooms = {
        "_under_floor": room(lobes((c, c, 47, 45)), floor, **_bare),
        "The Round Room": room(lobes((c, c, 47, 45)), floor, edge=[("stv_barrel_stack_orc", 3), ("pw_drying_net", 3), ("stv_cargo_net", 3), ("stv_buoy", 3)]),
        "_shaft": room(lobes((c, c, 13, 12)), "shaft", **_bare),
        "The Boat Door": room(lobes((c, 154, 18, 12)), chamber, edge=[("stv_rowboat", 4), ("stv_anchor", 3), ("stv_cargo_net", 3)]),
        "The Kitchen": room(rect(138, 72, 166, 100, 5), chamber, edge=[("stv_barrel_stack_orc", 3), ("mw_letter_bedroll", 2), ("stv_cargo_net", 3)]),
        "The Landing": room(lobes((c, 18, 18, 12)), chamber, edge=[("stv_buoy", 3), ("stv_barrel_stack_orc", 3)]),
        "The Keeper's Room": room(rect(6, 72, 34, 100, 5), chamber, edge=[("ash_travel_trunks", 2), ("stv_ships_bell", 3), ("stv_barrel_stack_orc", 3)]),
        **extra_rooms}
    p = dict(seed=seed, rooms=rooms, links=[([(c, 144), (c, 128)], 13, chamber), ([(140, c), (130, c)], 13, chamber), ([(c, 28), (c, 44)], 13, chamber), ([(32, c), (42, c)], 13, chamber)],
             solid_floors=("shaft",), pools=pools, water=(AZ + "sea_shallow", .9, AZ + "sea_deep", .8), solid_pools=0.0,
             floors={"boards": (AZ + "plank_walk", .95), "wet": (SK + "sk_deck_planks", .8), "bare": (SK + "sk_white_stone", .84), "stone": (SK + "sk_temple_flags", .85), "drowned": (AZ + "wet_marble", .85),
                     "gold": (SK + "sk_cloud_gold", .86), "shaft": (SK + "sk_cloud_sun", .8), "foam": (AZ + "storm_surf", .95), "sill": (SK + "sk_deck_pale", 1.0)},
             walls={"wall": wall}, glows=[("shaft", (255, 214, 130), 8.0, .4), *glows], dressing=dressing, bosses=bosses, final=final,
             bits=[("stv_shells", 1)] if floor != "boards" else [], **more)
    return p


def _hands(deg, h=5):
    """The clock's two hands, laid out across the floor in rope and driftwood, further round on every floor."""
    return [("stv_broken_mast", round(86 + 27 * math.cos(math.radians(deg))), round(86 + 25 * math.sin(math.radians(deg))), h, "core")]


_TABLE = [("dm_banquet_w", 152, 80, 5, "core"), ("sw_harbour_lamp", 144, 94, 5, "core"), ("sw_harbour_lamp", 14, 78, 5, "core"), ("mg_dream_cot", 14, 94, 3, "core"), ("ash_travel_trunks", 26, 78, 2, "core")]
#: the round room's furniture: the same things in the same places, three times
_HOME = [("bs_mess_table", 62, 74, 4), ("bs_armchair", 54, 80, 3), ("bs_bookshelf", 60, 52, 5), ("bs_chart_table", 112, 74, 4), ("bs_globe_stand", 122, 78, 3), ("cs_lens_telescope", 118, 92, 4), ("dm_stopped_clock", 100, 56, 5),
         ("dm_stopped_clock", 72, 56, 5), ("bs_captains_desk", 110, 100, 4), ("bs_crate_stack", 58, 98, 4), ("fish_crates_traps", 66, 108, 4), ("bs_crate_stack", 104, 112, 4), ("bs_bookshelf", 114, 54, 5), ("bs_loot_crate", 74, 116, 3)]


def _home(dx=0, dy=0, without=()):
    return [(p, x + (dx if i % 2 else -dx), y + (dy if i % 3 else -dy), h, "core") for i, (p, x, y, h) in enumerate(_HOME) if p not in without]


PLANS[HOUR] = _tower(1611, "boards", "stone", (SK + "sk_cabin_wall", .7), {"_c1": room(lobes((128, 142, 6, 6)), "stone", **_bare)}, [], [],
                     [*_TABLE, *_home(), ("bs_captains_bunk", 20, 78, 4, "core"), *_hands(-30), *ring("sk_sky_chain", 5, 86, 86, 19, 18, (45, 135, 225, 315)), *each(4, ("stv_ships_bell", 70, 148), ("stv_rowboat", 100, 158), ("sw_harbour_lamp", 76, 122), ("sw_harbour_lamp", 96, 122)),
                      *each(4, ("sw_harbour_lamp", 74, 24), ("sw_harbour_lamp", 98, 24), ("pw_drying_net", 54, 66), ("stv_cargo_net", 118, 108))],
                     [(152, 90, "The Kettle, Just Boiling"), (86, 34, "Wren Adley, Who's Only Just Started")], "Wren Adley, Who's Only Just Started",
                     chests=[(128, 142), (22, 90)])
PLANS[HOUR]["links"].append(([(112, 124), (127, 140)], 5, "stone"))
PLANS[HALF] = _tower(1612, "wet", "drowned", (SK + "sk_cabin_wall", .52), {"_c1": room(lobes((44, 30, 6, 6)), "drowned", **_bare), "_wash": room(lobes((86, 150, 15, 9), (86, 128, 11, 14)), "foam", **_bare)},
                     [(108, 112, 10, 7, 0), (58, 66, 8, 6, 0), (150, 94, 8, 5, 0), (20, 92, 7, 5, 0), (94, 152, 5, 4, 0), (112, 66, 7, 5, 0)], [("pool", (120, 200, 220), 2.0, .16)],
                     [*[(p, x + 3, y + (3 if i % 2 else -2), h, how) for i, (p, x, y, h, how) in enumerate(_TABLE)], *_home(3, 2, ("fish_crates_traps",)), *_hands(90, 6), *ring("sk_sky_chain", 5, 86, 86, 19, 18, (45, 135, 225, 315)),
                      *each(6, ("az_wreck_prow", 74, 152)), *each(4, ("stv_rowboat", 60, 110), ("stv_buoy", 104, 116), ("stv_driftwood", 126, 74), ("stv_fish_bones", 46, 92))],
                     [(88, 152, "The Boat Coming In"), (152, 86, "Wren Adley, Half an Hour Later")], "Wren Adley, Half an Hour Later", chests=[(44, 30), (162, 80)])
PLANS[HALF]["links"].append(([(60, 48), (45, 32)], 5, "drowned"))
PLANS[MINUTE] = _tower(1613, "bare", "sill", (SK + "sk_cloud_gold", .95), {"_sun": room(lobes((86, 86, 24, 22)), "gold", **_bare), "_shaft2": room(lobes((86, 86, 13, 12)), "shaft", **_bare)}, [], [("gold", (255, 224, 150), 3.0, .08)],
                       [*_home(5, 4, ("bs_mess_table", "bs_armchair", "bs_loot_crate", "fish_crates_traps")), *_hands(150, 6), *ring("sk_sky_chain", 6, 86, 86, 30, 28, (20, 70, 110, 160, 200, 250, 290, 340)),
                        *each(5, ("stv_broken_mast", 78, 156), ("sk_obelisk", 144, 78), ("sk_obelisk", 144, 96), ("stv_ships_bell", 160, 86), ("mg_dream_cot", 22, 76), ("dm_banquet_w", 74, 14))],
                       [(86, 152, "The Gull, the Window, the Glass"), (152, 86, "The Last Stroke"), (86, 116, "The Keeper of the Stuck Hour")], "The Keeper of the Stuck Hour", chests=[(102, 14), (98, 160)])

# ================================================================================================ THE FESTIVAL HOUSE
_FINE = [("dm_column_w", 5), ("dm_candelabrum", 3), ("dm_column_w", 5), ("ash_moon_lantern", 4)]
PLANS[HOUSE] = dict(
    seed=1621,
    rooms={
        "The Carriage Court": room(rect(74, 156, 142, 186, 9), "gravel", edge=[("mg_flower_hedge", 3), ("ash_moon_lantern", 4), ("mg_flower_hedge", 3), ("dm_fountain_w", 4)]),
        "The Receiving Hall": room(rect(88, 122, 128, 148, 4), "marble", edge=_FINE),
        "The Supper Room": room(rect(14, 98, 62, 132, 6), "parquet", edge=[("dm_candelabrum", 3), ("dm_column_w", 5), ("dm_bench_w", 3)]),
        "The Card Room": room(rect(154, 98, 202, 132, 6), "carpet", edge=[("dm_candelabrum", 3), ("dm_bench_w", 3), ("dm_column_w", 5)]),
        "The Long Gallery": room(rect(12, 24, 40, 84, 5), "blue", edge=[("ash_elune_statue", 5), ("dm_candelabrum", 3), ("dm_column_w", 5)]),
        "The Glasshouse": room(lobes((180, 56, 25, 22), (180, 80, 13, 9)), "soil", edge=[("mg_garden_beds", 4), ("mg_moon_lilies", 2), ("mg_flower_hedge", 3), ("mg_moon_lilies", 2)]),
        "The Ballroom": room(rect(70, 60, 146, 112, 16), "checker", edge=_FINE),
        "The Red Bedroom": room(rect(74, 10, 142, 46, 9), "red", edge=[("dm_candelabrum", 3), ("cv_court_roses", 5), ("dm_column_r", 5)]),
        "_runner": room(rect(103, 116, 113, 186), "carpet", **_bare), "_dance floor": room(lobes((108, 86, 24, 17)), "star", **_bare),
        "_path": room(poly((174, 40), (184, 40), (186, 58), (181, 84), (176, 84), (179, 58)), "gravel", **_bare),
        "_bed's rug": room(lobes((108, 24, 20, 9)), "blood", **_bare),
        "_c1": room(lobes((58, 176, 6, 6)), "gravel", **_bare), "_c2": room(rect(198, 86, 208, 94), "carpet", **_bare),
    },
    links=[([(108, 160), (108, 144)], 13, "marble"), ([(108, 126), (108, 108)], 14, "marble"), ([(92, 134), (74, 128), (58, 122)], 9, "marble"), ([(124, 134), (142, 128), (158, 122)], 9, "marble"),
           ([(28, 102), (26, 80)], 10, "parquet"), ([(188, 102), (182, 84)], 10, "carpet"), ([(36, 34), (58, 26), (78, 26)], 9, "blue"), ([(168, 42), (152, 28), (138, 26)], 9, "gravel"),
           ([(108, 64), (108, 42)], 12, "checker"), ([(58, 106), (74, 96)], 8, "parquet"), ([(158, 106), (142, 96)], 8, "carpet"), ([(78, 174), (60, 176)], 5, "gravel"), ([(196, 102), (202, 92)], 6, "carpet")],
    floors={"gravel": (DM + "path_w", .85), "marble": (DM + "marble_w", .82), "parquet": (DM + "herringbone", .85), "carpet": (DM + "carpet_w", .7), "blue": (CS + "carpet_silver", .8), "soil": (DM + "soil_w", .9),
            "checker": (DM + "checker_w", .8), "star": (CS + "star_marble", .6), "red": (DM + "marble_r", .62), "blood": ("caverns/ground/cv_g2_33", 1.0)},
    walls={"wall": (DM + "wall_w", .62)},
    glows=[("star", (200, 215, 255), 3.0, .2), ("blood", (255, 70, 80), 4.0, .28), ("soil", (150, 230, 190), 1.6, .08)],
    bosses=[(108, 136, "The Doorman, Who Looked at Your Tongue"), (38, 112, "The Cook Who Tasted Everything"), (178, 114, "The Lady With All the Red Cards"), (26, 42, "Doctor Maerel, Quite Well, Thank You"),
            (180, 54, "The Rose That Was Fed"), (108, 86, "The Ninth Dance"), (108, 28, "The Guest Who Brought It")], final="The Guest Who Brought It",
    dressing=[*each(5, ("dm_banquet_w", 26, 122), ("dm_banquet_w", 50, 122), ("dm_banquet_w", 26, 106), ("dm_banquet_w", 50, 106)), *each(4, ("dm_banquet_w", 168, 106), ("dm_banquet_w", 190, 106), ("dm_banquet_w", 168, 124), ("dm_banquet_w", 190, 124)),
              *each(4, ("dm_harp", 80, 72), ("dm_orrery", 136, 72)), *each(5, ("dm_fountain_w", 88, 170), ("dm_fountain_w", 128, 170)), *ring("ash_moon_lantern", 4, 108, 86, 30, 21, (35, 145, 215, 325)),
              *grid(("mg_garden_beds", None), 4, (164, 196), (46, 58, 68)), *each(7, ("dm_glasshouse_w", 180, 38)), *each(5, ("ash_elune_statue", 18, 30), ("ash_elune_statue", 34, 60), ("ash_elune_statue", 18, 74)),
              *each(7, ("cv_court_throne", 108, 16)), *each(5, ("cv_court_mirror", 88, 16), ("cv_court_mirror", 128, 16)), *each(3, ("dm_candelabrum", 94, 32), ("dm_candelabrum", 122, 32), ("dm_candelabrum", 98, 128), ("dm_candelabrum", 118, 128)),
              *each(8, ("cv_pavilion", 86, 180), ("cv_pavilion", 130, 180)),
              *each(4, ("dm_chair", 20, 116), ("dm_chair", 32, 116), ("dm_chair", 44, 116), ("dm_chair", 56, 116), ("ab_banquet_table", 38, 104), ("dm_bookcase", 18, 44), ("dm_bookcase", 34, 34), ("dm_reading_desk", 26, 56), ("dw_exam_table", 20, 62)),
              *each(4, ("dm_chair", 162, 112), ("dm_chair", 174, 112), ("dm_chair", 186, 118), ("dm_chair", 196, 112), ("dm_stopped_clock", 160, 104), ("dm_stopped_clock", 198, 124), ("bs_armchair", 92, 24), ("bs_armchair", 124, 24), ("bs_captains_bunk", 84, 40), ("bs_captains_bunk", 132, 40)),
              *each(5, ("dm_stopped_clock", 94, 126), ("dm_stopped_clock", 122, 126), ("dm_bookcase", 80, 98), ("dm_bookcase", 136, 98))],
    bits=[], chests=[(58, 176), (202, 90), (18, 52), (134, 36), (56, 102)],
)

# ================================================================================================ THE NINTH GENERATION
_SCH = [("fw_fel_brazier", 4), ("na_beam_stack", 3), ("fw_fel_obelisk", 5), ("dw_iron_lamp", 5)]


def _wing(cx, cy, tx, ty, w=9):
    """A corridor from the yard to a room."""
    return ([(cx, cy), (tx, ty)], w, "setts")


PLANS[NINTH] = dict(
    seed=1631,
    rooms={
        "The Register": room(lobes((105, 176, 24, 13), (105, 164, 16, 9)), "setts", edge=[("fw_fel_brazier", 4), ("dw_iron_lamp", 5), ("dw_quarantine_fence", 3)]),
        "The Kitchens": room(rect(26, 134, 72, 168, 7), "tiles", edge=[("stv_barrel_stack_orc", 3), ("ff_cold_forge", 4), ("na_beam_stack", 3)]),
        "The Games Field": room(lobes((166, 150, 28, 20)), "dead", edge=[("dw_quarantine_fence", 3), ("fw_demon_bones", 3), ("orc_guard_post", 6)]),
        "The Specimen Room": room(rect(12, 60, 54, 98, 7), "boards", edge=[("ashx_demon_ribcage", 4), ("fw_demon_bones", 3), ("ashx_demon_egg", 3), ("dw_iron_lamp", 5)]),
        "The Reading Room": room(rect(156, 60, 198, 98, 7), "runes", edge=[("fw_fel_crystals", 3), ("dw_iron_lamp", 5), ("fw_fel_obelisk", 5)]),
        "The Yard": room(lobes((105, 106, 38, 29)), "parade", edge=_SCH),
        "The Great Hall": room(rect(72, 12, 138, 56, 11), "hall", edge=[("fw_fel_brazier", 4), ("fw_fel_obelisk", 5), ("dm_column_r", 5)]),
        "_ring": room(lobes((105, 106, 25, 18)), "slag", **_bare), "_ring's middle": room(lobes((105, 106, 20, 14)), "parade", **_bare),
        "_aisle": room(rect(100, 22, 110, 60), "carpet", **_bare), "_pitch": room(rect(150, 140, 182, 160), "slag", **_bare), "_pitch's middle": room(rect(153, 142, 179, 158), "dead", **_bare),
        "_c1": room(lobes((10, 120, 6, 6)), "tiles", **_bare), "_c2": room(lobes((200, 118, 6, 6)), "runes", **_bare),
    },
    links=[([(105, 164), (105, 128)], 14, "setts"), _wing(80, 122, 60, 142), _wing(130, 122, 148, 142), _wing(72, 98, 48, 84), _wing(138, 98, 162, 84), ([(105, 84), (105, 50)], 14, "setts"),
           ([(40, 138), (32, 116), (32, 94)], 9, "setts"), ([(176, 138), (182, 116), (180, 94)], 9, "setts"), ([(36, 64), (52, 44), (76, 36)], 9, "setts"), ([(174, 64), (158, 44), (134, 36)], 9, "setts"),
           ([(32, 116), (12, 120)], 5, "tiles"), ([(182, 116), (199, 118)], 5, "runes")],
    pools=[(48, 160, 6, 4, 0)], water=(DW + "toxic_water", .9, DW + "toxic_water", .7), solid_pools=0.8,
    floors={"setts": (PL + "scorched_stone", .72), "tiles": (PL + "keep_floor", .62), "dead": (DW + "dead_grass", .8), "boards": (PL + "monastery_floor", .72), "runes": (SK + "ab_rune_slate", .5), "parade": (SK + "ab_parade_flags", .6),
            "hall": (DM + "marble_r", .58), "slag": (DW + "glow_ash", .95), "carpet": ("caverns/ground/cv_g2_33", 1.0)},
    walls={"wall": (SK + "ab_wall_black_stone", .8)},
    glows=[("slag", (150, 255, 90), 3.0, .26), ("runes", (150, 110, 255), 1.6, .1), ("pool", (150, 255, 90), 3.0, .35)],
    bosses=[(105, 170, "Sergeant Ruk, Who Takes the Register"), (46, 146, "Mistress Vhal, School Dinners"), (32, 80, "The Skeleton From the Biology Cupboard"), (166, 150, "Mister Gort, Games"),
            (178, 78, "Professor Nix, Dead Languages"), (105, 106, "The Headmistress"), (105, 28, "The Valedictorian")], final="The Valedictorian",
    dressing=[*grid("cv_burn_desks", 4, (86, 124), (38, 48)), *each(6, ("cv_burn_counter", 105, 18)), *each(5, ("cv_burn_blackboard", 86, 20), ("cv_burn_blackboard", 124, 20)),
              *grid(("dm_bench_w", None), 3, (166, 176, 186), (72, 88)), *each(5, ("ashx_demon_ribcage", 20, 70), ("ashx_demon_skull_altar", 46, 90), ("ashx_demon_ribcage", 46, 68)),
              *each(4, ("moj_forge", 34, 142), ("moj_forge", 62, 142), ("dm_banquet_w", 60, 158), ("stv_cookfire_orc", 36, 156)), *each(6, ("cv_burn_sentry_box", 146, 136), ("cv_burn_sentry_box", 186, 164)),
              *ring("cv_burn_lamp", 6, 105, 106, 31, 22, (35, 145, 215, 325)), *each(5, ("cv_burn_old_arms", 84, 92), ("fw_fel_brazier", 92, 166), ("fw_fel_brazier", 118, 166)),
              *grid("cv_burn_statue", 6, (78, 132), (34,)), *each(4, ("bbc_bookshelf", 162, 66), ("sm_bookshelf", 172, 66), ("bbc_bookshelf", 182, 66), ("sm_bookshelf", 192, 66), ("bbc_warlock_desk", 178, 82), ("sm_bookshelf", 162, 92), ("sm_bookshelf", 192, 92)),
              *each(4, ("scholo_golem_table", 26, 82), ("scholo_alchemy_table", 38, 70), ("scholo_golem_table", 40, 90), ("na_tool_table", 22, 92), ("scholo_alchemy_table", 26, 68)),
              *each(5, ("dw_ooze_cauldron", 36, 150), ("pl_cauldron_live", 56, 148), ("dw_ooze_cauldron", 40, 160)), *each(4, ("dw_mess_table", 34, 142), ("dw_mess_table", 62, 162), ("fw_infernal_crater", 166, 162), ("fw_infernal_crater", 158, 138)),
              *each(4, ("sm_interrogation_chair", 118, 92), ("scholo_desk", 90, 118), ("scholo_desk", 120, 118))],
    bits=[("fw_demon_bones", 1)], chests=[(10, 120), (200, 118), (18, 90), (130, 50), (190, 140)],
)

# ================================================================================================ THE OLD DRAG
_SHOP = [("stv_barrel_stack_orc", 3), ("na_beam_stack", 3), ("ud_broken_column", 4), ("wt_vine_curtain", 4)]
_ROAD = [([(100, 172), (72, 162), (60, 144), (72, 122), (104, 112), (142, 102), (152, 80), (134, 60), (100, 50), (84, 34)], 17, "street")]
PLANS[DRAG] = dict(
    seed=1641,
    rooms={
        "The Buried Gate": room(lobes((100, 172, 23, 13)), "street", edge=[("orc_wall_tower", 7), ("ud_broken_column", 4), ("wt_vine_curtain", 4)]),
        "The Auction House": room(rect(12, 122, 46, 158, 6), "planks", edge=_SHOP),
        "The Bank": room(rect(112, 128, 162, 160, 6), "flags", edge=[("ud_broken_column", 4), ("stv_barrel_stack_orc", 3), ("sk_rock_pillar", 4)]),
        "The Gladiators' Hall": room(lobes((172, 58, 20, 26)), "sand", edge=[("stv_war_banner", 5), ("orc_brazier", 4), ("na_beam_stack", 3)]),
        "The Leatherworkers' Row": room(rect(22, 62, 70, 94, 6), "clay", edge=[("stv_hide_rack", 3), ("stv_barrel_stack_orc", 3), ("wt_vine_curtain", 4)]),
        "The Top of the Drag": room(lobes((84, 24, 28, 15)), "street", edge=[("ud_broken_column", 4), ("wt_vine_curtain", 4), ("orc_brazier", 4)]),
        **{f"_plot{i}": room(rect(x - 9, y - 9, x + 9, y + 4, 3), "clay", **_bare) for i, (x, y) in enumerate(((88, 146), (88, 104), (124, 88), (46, 126), (116, 40), (168, 100)))},
        "_vault": room(rect(126, 138, 150, 152), "vault", **_bare), "_pit": room(lobes((172, 58, 11, 14)), "blood", **_bare),
        "_c1": room(lobes((186, 142, 6, 6)), "flags", **_bare), "_c2": room(lobes((12, 106, 5, 5)), "planks", **_bare), "_c3": room(lobes((136, 30, 7, 6)), "clay", **_bare),
    },
    links=[*_ROAD, ([(60, 144), (42, 142)], 10, "planks"), ([(110, 114), (128, 132)], 9, "flags"), ([(150, 74), (162, 64)], 11, "sand"), ([(74, 116), (52, 90)], 9, "clay"), ([(44, 66), (58, 42), (70, 30)], 8, "clay"),
           ([(158, 144), (184, 142)], 5, "flags"), ([(18, 124), (13, 108)], 5, "planks"), ([(120, 56), (134, 32)], 5, "clay"),
           ([(88, 146), (76, 160)], 10, "clay"), ([(124, 88), (142, 98)], 10, "clay"), ([(168, 100), (150, 88)], 10, "clay")],
    pools=[(136, 104, 5, 3, 0), (104, 178, 5, 3, 0)], water=(WT + "root_mud", .8, FE + "river_deep", .8), solid_pools=0.6,
    floors={"street": (OG + "clay_a", .58), "planks": (WT + "market_planks", .8), "flags": (PL + "mossy_flag", .85), "vault": (UF + "forge_plates", .8), "sand": (OG + "gravel", .95), "blood": (WT + "red_clay", .6), "clay": (OG + "hardpan", .7)},
    walls={"wall": (OG + "rock_dark", .55)}, more_doors=[(84, 14)],
    glows=[("vault", (255, 200, 110), 2.4, .2), ("blood", (255, 140, 80), 2.0, .12)],
    bosses=[(98, 170, "The Street-Sweeper"), (28, 140, "The Auctioneer, Going Twice"), (138, 146, "Whatever's in Box Eleven"), (172, 58, "The Champion Nobody Told")], final="The Champion Nobody Told",
    dressing=[*each(7, ("orc_house_small", 88, 102), ("orc_townhouse", 46, 124), ("orc_house_small", 116, 38), ("orc_trading_post", 40, 72)),
              *each(3, ("cv_rain_drum", 26, 134), ("goods_table", 36, 134), ("dm_chair", 24, 146), ("dm_chair", 32, 146), ("dm_chair", 40, 146), ("gs_crates", 18, 140), ("crate_stack", 42, 154), ("bs_loot_crate", 130, 142), ("bs_loot_crate", 146, 150),
                    ("rf_supply_crates", 118, 134), ("rf_supply_crates", 156, 154), ("gs_crates", 60, 86), ("goods_table", 30, 88), ("crate_stack", 110, 118), ("goods_table", 140, 108)), *each(6, ("cv_shop_counter", 44, 128), ("orc_market_stalls", 20, 128), ("orc_market_stalls", 20, 152)),
              *each(5, ("gs_lantern_post", 84, 170), ("gs_lantern_post", 116, 170), ("gs_lantern_post", 64, 128), ("gs_lantern_post", 122, 104), ("gs_lantern_post", 146, 90), ("gs_lantern_post", 118, 50), ("gs_lantern_post", 70, 154)),
              *each(5, ("orc_town_well", 100, 122), ("stv_war_banner", 160, 44), ("stv_war_banner", 184, 44), ("stv_war_banner", 160, 74), ("stv_war_banner", 184, 74)), *ring("sk_rock_pillar", 4, 138, 145, 16, 10, (45, 135, 225, 315)),
              *each(6, ("orc_smokehouse", 58, 72), ("cv_ivy_gate_tower", 66, 20), ("cv_ivy_gate_tower", 102, 20)), *each(5, ("cv_ivy_statue", 76, 118), ("cv_ivy_barricade", 140, 66)), *each(6, ("orc_house_small", 88, 142), ("orc_house_small", 124, 84), ("orc_house_small", 168, 95))],
    bits=[("wt_stone_cairn", 1)], chests=[(186, 142), (12, 106), (136, 30), (60, 84)],
)
_TENT = [("moj_totem_pair", 4), ("stv_hide_rack", 3), ("sk_rock_pillar", 5), ("wt_stone_cairn", 3)]
PLANS[CAMP] = dict(
    seed=1642,
    rooms={
        "The First Camp": room(lobes((92, 152, 34, 20), (92, 134, 22, 12)), "earth", edge=_TENT),
        "The First Grave": room(lobes((38, 96, 25, 20), (28, 78, 14, 12)), "moss", edge=[("wt_stone_cairn", 3), ("sk_rock_pillar", 5), ("fe_vine_tangle", 3)]),
        "The Watch Fire": room(lobes((146, 100, 25, 20), (158, 84, 14, 12)), "gravel", edge=[("orc_brazier", 4), ("sk_rock_pillar", 5), ("na_beam_stack", 3)]),
        "The Ravine": room(lobes((92, 44, 54, 24), (92, 28, 36, 14)), "rock", edge=[("sk_rock_pillar", 6), ("sk_rock_pillar", 4), ("wt_root_arch", 5)]),
        "_scales": room(lobes((92, 38, 34, 13)), "scale", **_bare), "_ash ring": room(lobes((92, 150, 9, 6)), "ash", **_bare),
        "_c1": room(lobes((10, 124, 6, 6)), "moss", **_bare), "_c2": room(lobes((174, 126, 6, 6)), "gravel", **_bare),
    },
    links=[([(70, 142), (50, 112)], 11, "earth"), ([(114, 142), (134, 114)], 11, "earth"), ([(34, 80), (44, 62), (54, 52)], 11, "moss"), ([(152, 84), (142, 64), (130, 52)], 11, "gravel"), ([(92, 128), (92, 64)], 10, "earth"),
           ([(26, 108), (11, 122)], 5, "moss"), ([(160, 112), (173, 124)], 5, "gravel")],
    pools=[], water=(FE + "river_mud", .85, FE + "river_deep", .8), solid_pools=0.0,
    floors={"earth": (OG + "clay_a", .52), "moss": (FE + "moss", .75), "gravel": (OG + "gravel", .8), "rock": (OG + "cliff_b", .55), "scale": (WT + "scorched_bark", 1.0), "ash": (UF + "hearth_ash", .9)},
    walls={"wall": (OG + "rock_dark", .42)},
    glows=[("ash", (255, 150, 70), 6.0, .5), ("scale", (255, 120, 60), 3.0, .16)],
    bosses=[(92, 140, "The First Smith"), (36, 92, "The First One They Buried"), (92, 40, "What the City Sat On")], final="What the City Sat On",
    dressing=[*each(6, ("br_tauren_tipi", 70, 158), ("tl_war_tent", 116, 158), ("br_tauren_tipi", 74, 140), ("mu_split_tent", 112, 140)), *each(3, ("stv_cookfire_orc", 92, 150), ("stv_cookfire_orc", 146, 98)), *each(4, ("moj_forge", 100, 132), ("ff_cold_forge", 82, 130), ("goods_table", 106, 146), ("crate_stack", 78, 152)),
              *ring("wt_stone_cairn", 3, 36, 92, 15, 11, (0, 45, 90, 135, 180, 225, 270, 315)), *each(5, ("stv_war_banner", 134, 90), ("stv_war_banner", 158, 108), ("orc_wyvern_roost", 160, 88)),
              *ring("sk_rock_pillar", 6, 92, 38, 45, 20, (15, 60, 120, 165, 200, 235, 305, 340))],
    bits=[("wt_stone_cairn", 1)], chests=[(10, 124), (174, 126), (56, 34), (128, 34)],
)

# ------------------------------------------------------------------------------------------------ who's in them
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
PP, HD, EY, WG, GL = "Pinch-Pot Beast", "Wet Clay Hand", "Eyeless Try", "Loose Pair of Wings", "Runaway Glaze"
SMK, OIL, MH, SG, WS, FT = "Lamp-Smoke", "Oilskin With Nobody In It", "Minute Hand", "Salt-Blown Gull", "Water on the Stairs", "Somebody's Footsteps"
MSK, TR, WZ, TH, RM, HG = "Masked Guest", "Tray-Bearer", "Waltzing Pair", "Conservatory Thorn", "Red Lamp-Moth", "Aelthas House Guard"
FC, MON, CH, DF, KR, ST = "Final-Year Cadet", "Hall Monitor", "Chalk Imp", "Detention Flame", "Kennel Retriever", "Supply Teacher"
RT, SH, GR, OZ, FS, RR, WY, SM = ("Shutter Rat", "Stall-Keeper's Shade", "Rust-Eaten Grunt", "Gutter Ooze", "First-Camp Shade", "Root of the Rock", "Cave-Blind Wyvern", "Old Campfire Smoke")
TRASH = {
    YARD: [(110, 158, (PP, HD, PP, HD)), (92, 134, (HD, HD, PP, WG)), (126, 112, (PP, WG, PP, HD)), (88, 112, (EY, EY, HD, EY)), (52, 104, (EY, PP, EY, EY)), (36, 94, (EY, EY, PP, HD, EY)), (74, 76, (GL, WG, GL, PP)),
           (58, 54, (WG, GL, WG, EY)), (108, 68, (GL, GL, HD, GL)), (110, 48, (GL, WG, GL, GL)), (142, 76, (HD, PP, HD, PP)), (150, 60, (PP, HD, GL, PP)), (164, 132, (HD, EY, HD, PP)), (184, 122, (PP, HD, EY, PP, HD))],
    HOUR: [(86, 138, (OIL, SMK, OIL, FT)), (56, 104, (SMK, SMK, MH, SMK)), (116, 104, (OIL, FT, OIL, SMK)), (52, 72, (FT, FT, SMK, FT)), (118, 66, (MH, OIL, MH, SMK)), (24, 84, (FT, OIL, FT, SMK)), (86, 54, (SMK, MH, SMK, OIL))],
    HALF: [(86, 34, (WS, OIL, WS, OIL)), (112, 58, (WS, WS, MH, WS)), (54, 58, (SG, WS, SG, OIL)), (118, 98, (MH, WS, OIL, WS)), (60, 118, (WS, SG, WS, WS)), (24, 84, (OIL, FT, OIL, WS, FT)), (106, 122, (SG, SG, WS, SG))],
    MINUTE: [(34, 86, (MH, SMK, MH, SMK)), (58, 56, (SG, SG, MH, SG)), (114, 56, (MH, MH, FT, MH)), (56, 116, (FT, MH, SMK, MH)), (86, 26, (SG, MH, SG, FT, SG)), (130, 92, (MH, SMK, MH, FT, MH))],
    HOUSE: [(108, 168, (HG, TR, HG, TR)), (92, 162, (HG, HG, TR, HG)), (108, 116, (MSK, TR, MSK, MSK)), (30, 114, (TR, TR, MSK, TR)), (26, 88, (TR, HG, TR, MSK)), (26, 66, (MSK, MSK, RM, MSK)), (188, 112, (MSK, TR, MSK, MSK)), (182, 90, (HG, RM, HG, TR)),
            (180, 72, (TH, TH, RM, TH)), (170, 48, (TH, RM, TH, TH)), (84, 80, (WZ, MSK, WZ, MSK)), (134, 92, (WZ, WZ, MSK, WZ)), (52, 28, (RM, MSK, RM, HG)), (150, 30, (TH, MSK, RM, TH)), (108, 50, (WZ, MSK, HG, MSK, WZ))],
    NINTH: [(105, 152, (MON, FC, MON, FC)), (94, 124, (FC, FC, CH, FC)), (62, 138, (DF, CH, DF, FC)), (36, 150, (DF, DF, CH, MON)), (32, 114, (CH, FC, CH, MON)), (40, 72, (ST, CH, ST, CH)), (150, 140, (KR, KR, FC, KR)), (178, 156, (KR, FC, KR, KR)),
            (182, 114, (MON, KR, MON, FC)), (170, 86, (CH, ST, CH, CH)), (120, 94, (FC, MON, FC, FC)), (52, 44, (FC, ST, FC, MON)), (158, 44, (FC, DF, FC, MON)), (105, 60, (MON, FC, ST, FC, MON)), (90, 42, (FC, FC, MON, FC)), (120, 42, (FC, ST, FC, FC))],
    DRAG: [(100, 158, (RT, SH, RT, RT)), (66, 154, (SH, RT, SH, GR)), (40, 142, (SH, SH, RT, SH)), (70, 124, (GR, RT, GR, SH)), (102, 112, (OZ, RT, OZ, OZ)), (122, 134, (GR, GR, SH, GR)), (146, 100, (GR, SH, GR, RT)), (46, 80, (RT, OZ, RT, SH)),
           (152, 74, (GR, GR, SH, GR)), (124, 56, (SH, GR, SH, OZ)), (90, 44, (GR, SH, GR, SH, RT)), (84, 26, (GR, GR, SH, GR))],
    CAMP: [(92, 162, (FS, SM, FS, SM)), (62, 130, (FS, FS, SM, FS)), (122, 130, (SM, FS, WY, FS)), (92, 112, (RR, RR, FS, RR)), (24, 84, (FS, RR, FS, SM)), (142, 104, (WY, FS, WY, SM)), (156, 86, (WY, WY, FS, WY)), (48, 58, (RR, FS, RR, RR)), (138, 58, (RR, WY, RR, WY)),
           (92, 62, (RR, SM, FS, RR, SM))],
}
_DUST = {"sprites": ["p_mote_arcane"], "count": 8, "size": 0.35, "fall": -2, "wind": 1, "sway": 8, "spin": 0}
EFFECTS = {f: dict(shade={"layer": "shade_cave_vignette", "strength": s}, particles=_DUST) for f, s in ((YARD, .12), (HOUR, .2), (HALF, .24), (HOUSE, .16), (NINTH, .26), (DRAG, .24), (CAMP, .26))}
EFFECTS[MINUTE] = dict(particles=dict(_DUST, count=14, fall=0, wind=0, sway=0))        # and on the last floor nothing in the air moves at all


def packs(name):
    """[(level, [(x, y, creature)])]"""
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH[name]]


for _f, (_x, _y), _t, _b in STAIRS:
    PLANS[_f].setdefault("more_doors", [])
    if (_x, _y) not in PLANS[_f]["more_doors"]:
        PLANS[_f]["more_doors"].append((_x, _y))
_NEXT = {YARD: "stone", MINUTE: "sill", HOUSE: "red", NINTH: "hall", CAMP: "rock"}
for _f, (_d, _pts) in FAST.items():
    PLANS[_f].setdefault("more_doors", []).append(_d)
    PLANS[_f]["links"].append((_pts, 6, _NEXT[_f]))
for _f, _p in PLANS.items():
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="caverns_deep_" + SLUG[_f], baked=f"assets/tiles/caverns/baked_deep_{SLUG[_f]}", packs=packs(_f), effects=EFFECTS[_f])
KIT = CaveKit("caverns_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)


if __name__ == "__main__":
    for f in FLOORS:
        z = KIT.generate(f)
        print(f, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == f])
