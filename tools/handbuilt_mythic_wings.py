"""
Hand-built: the eight wings that only open on a mythic run (docs/mythic_design.md, world/mythic.py). Level 60, elite, item level 73, two bosses each.
Each map is the shape of what it is:

THE DRAINED LAKE (150x140), Ragefire Chasm. Somebody's let the lava out, like a bath. You walk down the marks it left to a hole in the middle.
    The Old Shore, south    The Lake Bed, the middle    The Overflow, west (1 Old Scald, Who Kept It Warm)    The Deep End, north-east (2)
THE WAKING SIDE (164x146), Wailing Caverns. An eye, open. Everybody who ever fell asleep upstairs is down here having the day that they dreamt.
    The Lower Lid    The Meadow    The Tear, east (1 The Stag Naralex Dreamed)    The Brow, north (2 The Dream With Nobody In It)
THE HOWLING CELLAR (156x132), Shadowfang Keep. A bottle on its side. There's a howl in every bottle on the racks, and a table laid for thirteen.
    The Cork    The Neck (1 The Cellarman, Who Only Sniffs)    The Label (2 The Thirteenth Guest)    The Dregs, east
THE DRY SIDE (160x140), Blackfathom Deeps. A fan of five aisles that meet at one well. The sea's gone out of it, and something's holding it out.
    The Arcade, north    The Hinge (1 The Last of the Tide)    The Well Court, south (2 The One Holding Its Breath)
LATE RETURNS (160x122), the Meridian Athenaeum. An open book: two pages with a desk down in the fold. It's where the overdue books go, and so do the
people who had them.
    The Left-Hand Page    The Fold (1 Miss Ondine Fell, the Late Desk)    The Right-Hand Page (2 The Longest Overdue)
THE CONFESSIONAL (130x152), the Scarlet Cathedral. A keyhole. Everything that was ever confessed upstairs came down a pipe, and it's still here.
    The Booths, south    The Listening Hole (1 The Father Who Heard It All)    The Round of It, north (2 Everything You Ever Said in There)
THE EMPTY CELL (164x164), Uldaman. A ring of guards round one cell, and every light and every face in it is turned inwards. The cell's empty.
    The Ring    The Warden's Box, north (1 The Warden of an Empty Room)    The Cell, the middle (2 The Escapee, Back for Its Blanket)
THE UPSIDE FLOOR (164x144), the Gravity Foundry. Whatever the foundry's ever dropped fell up, and it's landed here in pieces. So have you.
    The Hatch    Dropped Stock    The Big Plate (1 The Hauler That Let Go)    The Last Landing (2 Inspector Vauss, Still Falling)

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_mythic_wings
HARD CONTRACTS (world/portal_manager.py): OUTSIDE (the door in the old dungeon), DOOR and START below.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

LAKE, WAKING, CELLAR, DRYSIDE = "Ragefire Chasm: The Drained Lake", "Wailing Caverns: The Dreamers' Meadow", "Shadowfang Keep: The Howling Cellar", "Blackfathom Deeps: The Dry Side"
RETURNS, CONFESS, CELL, UPSIDE = "The Meridian Athenaeum: Late Returns", "Scarlet Monastery: The Confessional", "Uldaman: The Empty Cell", "The Gravity Foundry: The Upside Floor"
from tools import handbuilt_mythic_wings_2 as W2  # noqa: E402  (the second eight)
from tools import handbuilt_mythic_wings_3 as W3  # noqa: E402  (and the third)
from tools import handbuilt_mythic_wings_4 as W4  # noqa: E402  (and the fourth)
from tools import handbuilt_mythic_wings_5 as W5  # noqa: E402  (and the fifth)
from tools import handbuilt_mythic_wings_6 as W6  # noqa: E402  (and the sixth)
from tools import handbuilt_mythic_wings_7 as W7  # noqa: E402  (and the seventh)
from tools import handbuilt_mythic_wings_8 as W8  # noqa: E402  (and the eighth)
from tools import handbuilt_mythic_wings_9 as W9  # noqa: E402  (and the ninth)
from tools import handbuilt_mythic_wings_10 as W10  # noqa: E402  (and the tenth)
from tools import handbuilt_mythic_wings_11 as W11  # noqa: E402  (and the eleventh)
from tools import handbuilt_mythic_wings_12 as W12  # noqa: E402  (and the twelfth)
from tools import handbuilt_mythic_wings_13 as W13  # noqa: E402  (and the thirteenth)
from tools import handbuilt_mythic_wings_14 as W14  # noqa: E402  (and the Old Light's)
from tools import handbuilt_mythic_wings_15 as W15  # noqa: E402  (and Wendway's)
from tools import handbuilt_mythic_wings_16 as W16  # noqa: E402  (and the Vat House's)
from tools import handbuilt_mythic_wings_17 as W17  # noqa: E402  (and Full Fathom Five's)
from tools import handbuilt_mythic_wings_18 as W18  # noqa: E402  (and the Crown's)
from tools import handbuilt_mythic_wings_19 as W19  # noqa: E402  (and Evensong's)
from tools import handbuilt_mythic_wings_20 as W20  # noqa: E402  (and the Long Bone's)
from tools import handbuilt_mythic_wings_21 as W21  # noqa: E402  (and the Well of Embers')
from tools import handbuilt_mythic_wings_22 as W22  # noqa: E402  (and the Warmworks')
from tools import handbuilt_mythic_wings_23 as W23  # noqa: E402  (and the Long Evening's)
from tools import handbuilt_mythic_wings_24 as W24  # noqa: E402  (and Thunvald's, the sea road and the farm road)
from tools import handbuilt_mythic_wings_25 as W25  # noqa: E402  (and the old road and the capital's)
from tools import handbuilt_mythic_wings_26 as W26  # noqa: E402  (and the five behind the North Door)
from tools import handbuilt_mythic_wings_27 as W27  # noqa: E402  (and the four far countries')
from tools import handbuilt_mythic_wings_28 as W28  # noqa: E402  (and the far north's)
FIRST = (LAKE, WAKING, CELLAR, DRYSIDE, RETURNS, CONFESS, CELL, UPSIDE)
FLOORS = DUNGEONS = FIRST + W2.FLOORS + W3.FLOORS + W4.FLOORS + W5.FLOORS + W6.FLOORS + W7.FLOORS + W8.FLOORS + W9.FLOORS + W10.FLOORS + W11.FLOORS + W12.FLOORS + W13.FLOORS + W14.FLOORS + W15.FLOORS + W16.FLOORS + W17.FLOORS + W18.FLOORS + W19.FLOORS + W20.FLOORS + W21.FLOORS + W22.FLOORS + W23.FLOORS + W24.FLOORS + W25.FLOORS + W26.FLOORS + W27.FLOORS + W28.FLOORS
WHOLE = {f: f for f in FLOORS}
#: run -> (the old map the door's on, the door, and two tiles below where you stand when you come back out: the portal table takes two off)
OUTSIDE = {
    "Ragefire Chasm": ("Ragefire Chasm", (143, 4), (143, 9)),
    "Wailing Caverns": ("Wailing Caverns", (113, 76), (113, 81)),
    "Shadowfang Keep": ("Shadowfang Keep", (86, 5), (86, 10)),
    "Blackfathom Deeps": ("Blackfathom Deeps", (35, 3), (35, 8)),
    "The Meridian Athenaeum": ("The Meridian Athenaeum: The Sealed Wing", (60, 96), (60, 101)),
    "Scarlet Monastery: Cathedral": ("Scarlet Monastery: Cathedral", (65, 3), (65, 8)),
    "Uldaman": ("Uldaman: The Hall of Records", (131, 89), (131, 94)),
    "The Gravity Foundry": ("The Gravity Foundry: The Keelworks", (36, 122), (36, 127)),
    **W2.OUTSIDE, **W3.OUTSIDE, **W4.OUTSIDE, **W5.OUTSIDE, **W6.OUTSIDE, **W7.OUTSIDE, **W8.OUTSIDE, **W9.OUTSIDE, **W10.OUTSIDE, **W11.OUTSIDE, **W12.OUTSIDE, **W13.OUTSIDE, **W14.OUTSIDE, **W15.OUTSIDE, **W16.OUTSIDE, **W17.OUTSIDE, **W18.OUTSIDE, **W19.OUTSIDE, **W20.OUTSIDE, **W21.OUTSIDE, **W22.OUTSIDE, **W23.OUTSIDE, **W24.OUTSIDE, **W25.OUTSIDE, **W26.OUTSIDE, **W27.OUTSIDE, **W28.OUTSIDE,
}
RUN = dict(zip(FLOORS, OUTSIDE))
REGION = {f: OUTSIDE[RUN[f]][0] for f in FLOORS}
SLUG = {LAKE: "lake", WAKING: "waking", CELLAR: "cellar", DRYSIDE: "dryside", RETURNS: "returns", CONFESS: "confess", CELL: "cell", UPSIDE: "upside", **W2.SLUG, **W3.SLUG, **W4.SLUG, **W5.SLUG, **W6.SLUG, **W7.SLUG, **W8.SLUG, **W9.SLUG, **W10.SLUG, **W11.SLUG, **W12.SLUG, **W13.SLUG, **W14.SLUG, **W15.SLUG, **W16.SLUG, **W17.SLUG, **W18.SLUG, **W19.SLUG, **W20.SLUG, **W21.SLUG, **W22.SLUG, **W23.SLUG, **W24.SLUG, **W25.SLUG, **W26.SLUG, **W27.SLUG, **W28.SLUG}
SIZE = {LAKE: (150, 140), WAKING: (164, 160), CELLAR: (156, 132), DRYSIDE: (160, 140), RETURNS: (160, 122), CONFESS: (130, 152), CELL: (164, 164), UPSIDE: (164, 144), **W2.SIZE, **W3.SIZE, **W4.SIZE, **W5.SIZE, **W6.SIZE, **W7.SIZE, **W8.SIZE, **W9.SIZE, **W10.SIZE, **W11.SIZE, **W12.SIZE, **W13.SIZE, **W14.SIZE, **W15.SIZE, **W16.SIZE, **W17.SIZE, **W18.SIZE, **W19.SIZE, **W20.SIZE, **W21.SIZE, **W22.SIZE, **W23.SIZE, **W24.SIZE, **W25.SIZE, **W26.SIZE, **W27.SIZE, **W28.SIZE}
DOOR = {LAKE: (75, 139), WAKING: (82, 159), CELLAR: (3, 66), DRYSIDE: (80, 3), RETURNS: (36, 121), CONFESS: (65, 151), CELL: (82, 163), UPSIDE: (82, 143), **W2.DOOR, **W3.DOOR, **W4.DOOR, **W5.DOOR, **W6.DOOR, **W7.DOOR, **W8.DOOR, **W9.DOOR, **W10.DOOR, **W11.DOOR, **W12.DOOR, **W13.DOOR, **W14.DOOR, **W15.DOOR, **W16.DOOR, **W17.DOOR, **W18.DOOR, **W19.DOOR, **W20.DOOR, **W21.DOOR, **W22.DOOR, **W23.DOOR, **W24.DOOR, **W25.DOOR, **W26.DOOR, **W27.DOOR, **W28.DOOR}
START = {LAKE: (75, 131), WAKING: (82, 151), CELLAR: (11, 66), DRYSIDE: (80, 11), RETURNS: (36, 113), CONFESS: (65, 143), CELL: (82, 155), UPSIDE: (82, 135), **W2.START, **W3.START, **W4.START, **W5.START, **W6.START, **W7.START, **W8.START, **W9.START, **W10.START, **W11.START, **W12.START, **W13.START, **W14.START, **W15.START, **W16.START, **W17.START, **W18.START, **W19.START, **W20.START, **W21.START, **W22.START, **W23.START, **W24.START, **W25.START, **W26.START, **W27.START, **W28.START}
DESC = {
    LAKE: "There used to be a lake of fire here. It's gone, and it's left a ring for every inch that it went down. The floor's still warm, and there's a hole in the middle of it, and "
          "something's stood up on the bottom and is looking about for its blanket.",
    WAKING: "It's a lovely morning, and you're half a mile under the ground. There's grass, and there's dew on it, and there are beds. Somebody's asleep in every one of them. They're night elves, mostly, and they're very thin, and they're all smiling.",
    CELLAR: "It's a wine cellar. Every bottle's got a year on it and a name. You pick one up, and you can feel it howling through the glass.",
    DRYSIDE: "There are fish on the floor. They look as surprised as you are. The water's standing up at the far end of the room, all by itself, and it's shaking a little.",
    RETURNS: "There's a long dark room behind the shelves, and there's a queue in it. It goes back a very long way, and nobody in it's been alive for some time. They're all holding a book. There's one lamp on, up at the desk.",
    CONFESS: "You can hear whispering, and it's coming up out of the floor. You catch a word of it. It's something that you did once, and you've never told anybody.",
    CELL: "Every lamp in here points the same way. So does every face. They're all looking at one little room in the middle with the door open, and now, one after another, they're looking at you.",
    UPSIDE: "You climb up through the hatch, and then you're lying on your back. That's the ceiling. It's covered in dropped spanners. A long way up, which is down, somebody shouts, \"Mind out!\"",
    **W2.DESC, **W3.DESC, **W4.DESC, **W5.DESC, **W6.DESC, **W7.DESC, **W8.DESC, **W9.DESC, **W10.DESC, **W11.DESC, **W12.DESC, **W13.DESC, **W14.DESC, **W15.DESC, **W16.DESC, **W17.DESC, **W18.DESC, **W19.DESC, **W20.DESC, **W21.DESC, **W22.DESC, **W23.DESC, **W24.DESC, **W25.DESC, **W26.DESC, **W27.DESC, **W28.DESC,
}
MG, FE, DM, AZ, WT, CS = "moonglade/ground/mg_", "feralas/ground/fe_", "dire_maul/ground/dm_", "azshara/ground/az_", "worldtree/ground/wt_", "caelora/ground/cs_"
SK, UF, DW, PL = "sky/ground/", "underforge/ground/uf_", "deadwind/ground/dw_", "plaguelands/ground/pl_"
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
# ================================================================================================ THE DRAINED LAKE
_HOT = [("rf_lava_stalagmite", 4), ("rf_fallen_pillar", 3), ("rf_obsidian_spikes", 4), ("bbc_rubble", 3)]
PLANS[LAKE] = dict(
    seed=1701,
    rooms={
        "The Old Shore": room(lobes((75, 124, 30, 11), (58, 118, 16, 10)), "shore", edge=[("rf_trogg_tent", 4), ("rf_tool_rack", 3), ("rf_supply_crates", 3), ("rf_skull_spears", 3)]),
        "The Lake Bed": room(lobes((75, 78, 46, 28), (44, 72, 24, 20), (108, 84, 26, 20)), "crust", edge=_HOT),
        "The Overflow": room(lobes((22, 36, 16, 18), (28, 52, 13, 10)), "ash", edge=[("rf_steam_vent", 4), ("bbc_red_stalagmites", 4), ("bbc_rubble", 3)]),
        "The Deep End": room(lobes((112, 30, 29, 20), (90, 24, 17, 12)), "glow", edge=[("rf_obsidian_spikes", 5), ("rf_golem_husk", 3), ("bbc_obsidian_spikes", 5)]),
        "_ring1": room(lobes((75, 80, 38, 21), (100, 82, 20, 14)), "warm", **_bare), "_ring2": room(lobes((75, 80, 29, 15)), "crust", **_bare), "_ring3": room(lobes((75, 80, 18, 10)), "hot", **_bare),
        "_c1": room(lobes((138, 112, 7, 6)), "shore", **_bare), "_c2": room(lobes((62, 32, 6, 6)), "ash", **_bare),
    },
    links=[([(75, 118), (75, 98)], 14, "shore"), ([(40, 62), (30, 54)], 11, "crust"), ([(26, 24), (46, 14), (72, 16), (88, 24)], 9, "ash"), ([(122, 96), (136, 110)], 5, "crust"), ([(56, 16), (62, 30)], 5, "ash")],
    pools=[(75, 80, 8, 6, 0), (118, 24, 6, 4, 0)], water=(UF + "molten_crust", .8, DW + "black_rock", .4), solid_pools=0.8,
    floors={"shore": (UF + "hearth_ash", .85), "crust": (UF + "soot_stone", .85), "warm": (UF + "hot_iron", .62), "hot": (UF + "molten_crust", .85), "ash": (DW + "ash_floor", .75), "glow": (SK + "ab_slag_stone", .75)},
    walls={"wall": (DW + "black_rock", .62)},
    glows=[("hot", (255, 120, 40), 6.0, .55), ("pool", (255, 110, 40), 5.0, .4), ("glow", (255, 120, 60), 1.8, .1)],
    bosses=[(22, 38, "Old Scald, Who Kept It Warm"), (110, 32, "What Was Asleep on the Bottom")], final="What Was Asleep on the Bottom",
    dressing=[*ring(("rf_lava_fissure", "rf_ore_cart", "rf_lava_fissure", "rf_golem_husk"), 3, 75, 80, 34, 20, (20, 75, 150, 215, 290, 335)),
              *each(5, ("rf_basalt_bridge", 104, 98), ("rf_brazier", 64, 110), ("rf_brazier", 86, 110)), *each(4, ("rf_tool_rack", 50, 120), ("rf_ore_cart", 96, 122), ("rf_ore_cart", 40, 84), ("rf_steam_vent", 60, 60), ("rf_steam_vent", 116, 74)),
              *each(4, ("rf_lava_pool", 14, 28), ("rf_steam_vent", 32, 30), ("rf_lava_pool", 134, 32), ("rf_obsidian_throne", 112, 14))],
    bits=[("bbc_rubble", 1)], chests=[(138, 112), (62, 32), (134, 24)],
)

# ================================================================================================ THE WAKING SIDE
_BEDS = [("mg_silver_mushrooms", 3), ("md_bed_left", 4), ("mg_dream_motes", 3), ("mg_twisted_tree", 5), ("mg_moon_lilies", 2)]
PLANS[WAKING] = dict(
    seed=1702,
    rooms={
        "Where the Roots Let Go": room(lobes((82, 138, 18, 12)), "litter", edge=[("mg_twisted_tree", 5), ("mg_glow_mushroom_ring", 3), ("mg_fern", 3)]),
        "The Meadow": room(lobes((58, 90, 34, 22), (88, 100, 24, 17), (40, 78, 18, 14)), "meadow", edge=_BEDS),
        "The Dew Pond": room(lobes((134, 104, 18, 17), (144, 90, 11, 10)), "dew", edge=[("mg_moon_crystals", 4), ("mg_lily_cluster", 3), ("mg_cup_boulder", 4)]),
        "The Blossom Wood": room(poly((24, 30), (52, 14), (112, 14), (138, 28), (130, 48), (98, 56), (56, 54), (28, 48)), "petals", edge=[("mg_blossom_tree", 5), ("mg_moonstone", 4), ("mg_violet_tree", 5), ("mg_flower_hedge", 3)]),
        "_clear": room(lobes((84, 34, 20, 12)), "flowers", **_bare),
    },
    links=[([(82, 140), (82, 154)], 13, "litter"), ([(80, 132), (76, 112)], 13, "litter"), ([(102, 102), (120, 104)], 11, "meadow"), ([(142, 84), (138, 64), (124, 44)], 11, "dew"), ([(42, 68), (40, 56), (46, 46)], 9, "meadow")],
    pools=[(136, 106, 7, 6, 0)], water=(MG + "lake_moonstone", 1.0, MG + "lake_deep", .9), solid_pools=0.85,
    floors={"litter": (MG + "dew_litter", .9), "meadow": (MG + "dream_grass", 1.0), "flowers": (MG + "dream_flowers", 1.0), "dew": (MG + "clover", .95), "petals": (MG + "petal_carpet", 1.0)},
    walls={"wall": (MG + "root_floor", .5)},
    glows=[("flowers", (170, 220, 255), 3.0, .18), ("pool", (190, 230, 255), 4.0, .35), ("petals", (255, 200, 240), 1.8, .1)],
    bosses=[(78, 114, "The Stag Naralex Dreamed"), (84, 32, "The Dream With Nobody In It")], final="The Dream With Nobody In It",
    dressing=[*each(4, ("md_bed_askew", 34, 84), ("md_bed_left", 62, 80), ("md_bed_askew", 78, 104), ("md_bed_left", 46, 102)), *each(5, ("mg_ancient_oak", 58, 96), ("mg_ancient_oak", 98, 92)),
              *each(3, ("mg_white_rabbits", 70, 86), ("mg_white_rabbits", 40, 74)), *each(4, ("mg_owl_stump", 104, 24), ("mg_owl_stump", 60, 24)), *each(5, ("md_bed_door", 84, 20), ("mg_silver_birch", 118, 26), ("mg_silver_birch", 38, 34))],
    bits=[("mg_star_flowers", 1), ("mg_gold_flowers", 1)], chests=[(30, 74), (148, 100), (122, 40)],
)

# ================================================================================================ THE HOWLING CELLAR
_RACK = [("ip_keg_rack", 3), ("ip_barrel_stack", 3), ("ip_keg_rack", 3), ("candelabra", 3)]
PLANS[CELLAR] = dict(
    seed=1703,
    rooms={
        "The Cork": room(rect(6, 54, 22, 78, 4), "boards", edge=[("ip_crates", 3), ("ip_barrel_stack", 3)]),
        "The Neck": room(rect(20, 54, 58, 78, 5), "flags", edge=_RACK),
        "The Bottle": room(rect(66, 20, 134, 112, 18), "flags", edge=_RACK),
        "The Dregs": room(lobes((142, 66, 11, 20)), "damp", edge=[("ip_barrel_stack", 3), ("web_tangle", 3)]),
        "_label": room(rect(80, 44, 122, 88), "carpet", **_bare), "_label in": room(rect(84, 48, 118, 84), "check", **_bare),
        "_c1": room(rect(26, 28, 42, 40), "damp", **_bare), "_c2": room(rect(26, 92, 42, 104), "damp", **_bare),
    },
    links=[([(16, 66), (30, 66)], 12, "boards"), ([(52, 66), (76, 66)], 13, "flags"), ([(126, 66), (140, 66)], 12, "flags"), ([(34, 58), (34, 36)], 5, "damp"), ([(34, 74), (34, 96)], 5, "damp")],
    pools=[(130, 100, 5, 3, 0)], water=(AZ + "crimson_brush", .55, AZ + "crimson_brush", .4), solid_pools=0.6,
    floors={"boards": (PL + "monastery_floor", .7), "flags": (CS + "cellar_flags", .72), "damp": (DW + "broken_cobble", .7), "carpet": ("caverns/ground/cv_g2_33", .9), "check": (DM + "checker_r", .72)},
    walls={"wall": (CS + "wall_cellar", .6)},
    glows=[("check", (255, 190, 120), 2.4, .16), ("pool", (255, 60, 70), 2.0, .2)],
    bosses=[(44, 66, "The Cellarman, Who Only Sniffs"), (101, 66, "The Thirteenth Guest")], final="The Thirteenth Guest",
    dressing=[*grid("banquet_table", 4, (90, 101, 112), (55, 78)), *grid("dm_chair", 3, (87, 94, 98, 105, 109, 115), (51, 82)), ("dm_throne", 116, 66, 4, "core"), *grid(("ip_keg_rack", "ip_keg_rack", "ip_barrel_stack"), 3, (78, 88, 98, 108, 118), (34, 100)), *each(4, ("bbc_candelabra", 84, 66), ("bbc_candelabra", 118, 66), ("candelabra", 101, 46), ("candelabra", 101, 86)),
              *each(4, ("worgen_gargoyle", 72, 54), ("worgen_gargoyle", 72, 78), ("worgen_gargoyle", 128, 48), ("worgen_gargoyle", 128, 84)), *each(3, ("ip_tap", 30, 58), ("ip_tap", 52, 58), ("ip_keg_rack", 30, 32), ("ip_strongbox", 38, 32), ("ip_keg_rack", 34, 102), ("ip_trunk", 144, 56)),
              *each(4, ("uc_coffin_stack", 144, 78), ("ip_wardrobe", 16, 58))],
    bits=[("bbc_rubble", 1)], chests=[(30, 37), (38, 95), (146, 66)],
)

# ================================================================================================ THE DRY SIDE
_AISLES = [([(x, y), (80, 80)], 9, "mosaic") for (x, y) in ((24, 30), (50, 27), (80, 26), (110, 27), (136, 30))]
PLANS[DRYSIDE] = dict(
    seed=1704,
    rooms={
        "The Arcade": room(lobes((80, 22, 44, 12), (36, 26, 28, 12), (124, 26, 28, 12)), "marble", edge=[("grotto_naga_column", 5), ("grotto_kelp_stalks", 3), ("broken_column", 4), ("temple_column", 5)]),
        "The Hinge": room(lobes((80, 80, 20, 12)), "marble", edge=[("grotto_naga_column", 5), ("grotto_barnacle_pillar", 4)]),
        "The Well Court": room(lobes((80, 114, 37, 19)), "silt", edge=[("grotto_glow_coral", 3), ("grotto_giant_clam", 3), ("priestess_statue", 5), ("grotto_blue_brazier", 4)]),
        "_wet": room(lobes((80, 114, 21, 12)), "wet", **_bare),
        "_c1": room(lobes((20, 62, 7, 6)), "silt", **_bare), "_c2": room(lobes((140, 62, 7, 6)), "silt", **_bare),
    },
    links=[*_AISLES, ([(80, 86), (80, 102)], 12, "marble"), ([(24, 34), (20, 60)], 5, "silt"), ([(136, 34), (140, 60)], 5, "silt")],
    pools=[(80, 116, 9, 6, 0), (30, 22, 5, 3, 0), (104, 20, 4, 3, 0), (130, 28, 4, 3, 0)], water=(AZ + "sea_shallow", .95, AZ + "sea_deep", .85), solid_pools=0.75,
    floors={"marble": (AZ + "barnacle_marble", .85), "mosaic": (AZ + "drowned_mosaic", .9), "silt": (AZ + "shell_silt", .8), "wet": (AZ + "wet_marble", .8)},
    walls={"wall": (AZ + "coral_stone", .5)},
    glows=[("pool", (90, 200, 230), 4.0, .32), ("wet", (90, 190, 230), 2.4, .14)],
    bosses=[(80, 80, "The Last of the Tide"), (80, 104, "The One Holding Its Breath")], final="The One Holding Its Breath",
    dressing=[*each(6, ("grotto_ship_bow", 48, 116), ("grotto_serpent_skeleton", 112, 118)), *each(4, ("grotto_anchor", 60, 20), ("grotto_ship_wheel", 96, 28), ("grotto_pirate_skeletons", 18, 24), ("grotto_tide_pool", 142, 24), ("grotto_fishing_net", 66, 126), ("grotto_shell_altar", 94, 128)),
              *each(4, ("grotto_barrel_stack", 44, 20), ("grotto_ship_cannon", 118, 20)), *each(5, ("naga_statue", 62, 74), ("naga_statue", 98, 74), ("grotto_naga_priestess_statue", 62, 104), ("grotto_naga_priestess_statue", 98, 104))],
    bits=[("grotto_glow_coral", 1), ("grotto_crab_molt", 1)], chests=[(20, 62), (140, 62), (80, 129)],
)

# ================================================================================================ LATE RETURNS
_SHELF = ("cs_scroll_crate", "dm_bookcase", "dm_bookcase", "sm_bookshelf")
PLANS[RETURNS] = dict(
    seed=1705,
    rooms={
        "The Long Queue": room(rect(24, 72, 48, 112, 3), "wood", edge=[("dm_bookcase", 4), ("ae_candelabra", 4)]),
        "The Late Desk": room(rect(14, 26, 60, 58, 3), "mosaic", edge=[("dm_candelabrum", 3), ("dm_stopped_clock", 5)]),
        "The Uncollected Shelves": room(rect(76, 70, 142, 102, 3), "wood", edge=[("dm_bookcase", 4), ("dm_bookcase", 4)]),
        "The Reader's Corner": room(poly((92, 14), (134, 14), (150, 28), (146, 48), (122, 56), (94, 52), (84, 32)), "wood", edge=[("sm_bookshelf", 4), ("ae_candelabra", 4)]),
        "_queue": room(rect(32, 40, 40, 116), "runner", **_bare), "_lamp": room(lobes((118, 34, 17, 12)), "night", **_bare),
    },
    links=[([(36, 106), (36, 117)], 11, "runner"), ([(36, 78), (36, 50)], 13, "wood"), ([(44, 90), (62, 88), (82, 86)], 9, "wood"), ([(56, 40), (72, 36), (90, 34)], 11, "mosaic"), ([(118, 74), (118, 50)], 11, "wood")],
    floors={"wood": (CS + "library_wood", .8), "mosaic": (CS + "library_mosaic", .8), "runner": (CS + "carpet_sky", .8), "night": (SK + "ae_night_floor", .7)},
    walls={"wall": (CS + "wall_bookshelves", .62)},
    glows=[("mosaic", (255, 214, 140), 2.4, .14), ("night", (110, 130, 255), 2.6, .18)],
    bosses=[(36, 94, "Miss Ondine Fell, the Late Desk"), (118, 34, "The Longest Overdue")], final="The Longest Overdue",
    dressing=[*grid(("dm_bookcase", "dm_bookcase", "sm_bookshelf"), 4, (88, 98, 108, 128), (80, 92)), *each(4, ("dm_reading_desk", 22, 34), ("cs_notetaking_desk", 48, 34), ("dm_reading_desk", 104, 24), ("cs_glowing_book", 118, 22), ("cs_floating_books", 136, 34), ("ab_lectern", 54, 52)),
              *each(4, ("cs_scroll_crate", 136, 76), ("cs_scroll_crate", 82, 96))],
    bits=[], chests=[(20, 52), (138, 96), (92, 44)],
)

# ================================================================================================ THE CONFESSIONAL
PLANS[CONFESS] = dict(
    seed=1706,
    rooms={
        "The Booths": room(rect(24, 108, 106, 142, 12), "flag", edge=[("ip_wardrobe", 4), ("ip_candelabra", 3), ("ip_wardrobe", 4), ("sm_stone_column", 5)]),
        "The Listening Hole": room(rect(46, 78, 84, 112, 5), "flag", edge=[("ip_wardrobe", 4), ("ip_candelabra", 3)]),
        "The Round of It": room(lobes((65, 40, 46, 33)), "red", edge=[("sm_stone_column", 5), ("uc_sewer_outlet", 4), ("ip_candelabra", 3), ("sm_stone_column", 5)]),
        "_runner": room(rect(60, 70, 70, 146), "runner", **_bare), "_mess": room(lobes((65, 40, 26, 18)), "mess", **_bare),
        "_c1": room(lobes((12, 124, 7, 6)), "flag", **_bare), "_c2": room(lobes((118, 78, 7, 6)), "red", **_bare),
    },
    links=[([(65, 114), (65, 100)], 15, "flag"), ([(65, 82), (65, 60)], 13, "flag"), ([(28, 124), (13, 124)], 5, "flag"), ([(102, 54), (117, 76)], 5, "red")],
    pools=[(42, 34, 6, 4, 0), (90, 46, 6, 4, 0)], water=(DW + "black_pond", .7, DW + "black_pond", .5), solid_pools=0.7,
    floors={"flag": (PL + "scarlet_flag", .8), "red": (PL + "monastery_floor", .62), "runner": (PL + "cathedral_runner", .9), "mess": (DW + "stain_rings", .75)},
    walls={"wall": (DM + "wall_r", .5)},
    glows=[("mess", (180, 90, 255), 2.6, .2), ("pool", (150, 90, 230), 2.4, .25), ("runner", (255, 170, 110), 1.6, .08)],
    bosses=[(65, 92, "The Father Who Heard It All"), (65, 40, "Everything You Ever Said in There")], final="Everything You Ever Said in There",
    dressing=[*grid("ip_wardrobe", 4, (34, 44, 86, 96), (120, 134)), *ring("ip_candelabra", 3, 65, 40, 34, 24, (30, 90, 150, 210, 270, 330)), *each(5, ("uc_sewer_outlet", 65, 12), ("sm_stone_column", 52, 66), ("sm_stone_column", 78, 66)),
              *each(3, ("ip_bench", 52, 126), ("ip_bench", 78, 126), ("ip_bench", 52, 134), ("ip_bench", 78, 134)), *each(4, ("ip_statue", 54, 84), ("ip_statue", 76, 84))],
    bits=[], chests=[(12, 124), (118, 78), (100, 28)],
)

# ================================================================================================ THE EMPTY CELL
_C = 82


def _on(r, deg, k=0.96):
    return round(_C + r * math.cos(math.radians(deg))), round(_C + r * k * math.sin(math.radians(deg)))


PLANS[CELL] = dict(
    seed=1707,
    rooms={
        "The Way In": room(lobes((82, 146, 18, 11)), "slab", edge=[("ab_knight_statue", 5), ("sk_rock_pillar", 5)]),
        "The Warden's Box": room(lobes((82, 20, 24, 13)), "bronze", edge=[("ab_storm_pillar", 5), ("ab_plate_shelves", 4), ("ab_scroll_brazier", 3)]),
        "The Cell": room(lobes((82, 82, 27, 25)), "white", edge=[("ab_storm_pillar", 5), ("sk_engine_pylon", 5)]),
        "_cell": room(rect(70, 70, 94, 94), "rune", **_bare), "_blanket": room(lobes((82, 90, 8, 4)), "rug", **_bare),
        "_c1": room(lobes((12, 132, 7, 7)), "slab", **_bare), "_c2": room(lobes((152, 132, 7, 7)), "slab", **_bare),
    },
    links=[([_on(60, d) for d in range(0, 361, 15)], 14, "slab"), ([(82, 28), (82, 64)], 11, "bronze"),
           *[([_on(58, d), _on(42, d)], 8, "bronze") for d in (0, 45, 90, 135, 180)],
           ([_on(60, 140), (14, 130)], 5, "slab"), ([_on(60, 40), (150, 130)], 5, "slab")],
    floors={"slab": (SK + "sk_ancient_slabs", .75), "bronze": (SK + "sk_ancient_bronze", .8), "white": (SK + "kh_white_marble_clean", .8), "rune": (SK + "sk_ancient_inlay", .9), "rug": (CS + "patchwork_rugs", 1.0)},
    walls={"wall": (SK + "sk_ancient_wall", .55)},
    glows=[("rune", (130, 190, 255), 3.0, .24), ("bronze", (255, 210, 130), 1.6, .08)],
    bosses=[(82, 22, "The Warden of an Empty Room"), (82, 80, "The Escapee, Back for Its Blanket")], final="The Escapee, Back for Its Blanket",
    dressing=[*[("sk_lantern_pillar", *_on(41, d), 5, "core") for d in (0, 45, 90, 135, 180)], *[("ab_knight_statue", *_on(65, d), 5, "core") for d in (15, 65, 115, 165, 195, 225, 315, 345)],
              *each(4, ("ip_cot", 82, 72), ("ip_washstand", 72, 74), ("ip_stool", 92, 74)), *each(4, ("ab_war_table", 82, 13), ("ab_officer_chair", 70, 16)), *each(5, ("sk_giant_gear", 12, 128), ("sk_dormant_golem", 152, 128))],
    bits=[], chests=[(12, 135), (152, 135), (96, 16)],
)

# ================================================================================================ THE UPSIDE FLOOR
_SCRAP = [("ab_rivet_bin", 3), ("ab_chain_coil", 3), ("ab_ore_cart", 3), ("ab_slag_heap", 3)]
PLANS[UPSIDE] = dict(
    seed=1708,
    rooms={
        "The Hatch": room(lobes((82, 126, 19, 12), (92, 118, 14, 10)), "plate", edge=_SCRAP),
        "Dropped Stock": room(lobes((36, 106, 22, 16), (26, 94, 15, 14)), "grate", edge=_SCRAP),
        "The Big Plate": room(lobes((36, 40, 27, 20), (48, 52, 20, 14)), "plate", edge=[("ab_crane", 6), ("ab_chain_coil", 3), ("ab_ship_ribs", 5)]),
        "The Gap": room(lobes((92, 30, 17, 13)), "hazard", edge=[("ab_chain_coil", 3), ("ab_rivet_bin", 3)]),
        "The Last Landing": room(lobes((132, 60, 24, 28), (124, 44, 16, 14)), "glass", edge=[("ab_storm_pillar", 5), ("ab_broken_construct", 4), ("ab_crane", 6)]),
        "_crack": room(poly((20, 38), (34, 42), (44, 38), (60, 52), (46, 46), (34, 47)), "hot", **_bare), "_mark": room(lobes((132, 60, 13, 12)), "hazard", **_bare),
        "_c1": room(lobes((136, 116, 10, 8)), "grate", **_bare), "_c2": room(lobes((84, 78, 9, 7)), "grate", **_bare),
    },
    links=[([(70, 122), (52, 110)], 7, "hazard"), ([(28, 90), (30, 70), (34, 54)], 7, "hazard"), ([(58, 40), (80, 30)], 7, "hazard"), ([(104, 32), (120, 42)], 7, "hazard"),
           ([(102, 116), (130, 116)], 5, "hazard"), ([(62, 58), (78, 74)], 5, "hazard")],
    floors={"plate": (SK + "ab_iron_plates", .8), "grate": (SK + "ab_forge_grate", .85), "hazard": (SK + "ab_hazard_bronze", .85), "glass": (SK + "ab_sky_glass", .8), "hot": (SK + "ab_molten_cracks", 1.0)},
    walls={"wall": (SK + "ff_void", .75)},
    glows=[("hot", (255, 140, 60), 4.0, .4), ("glass", (120, 180, 255), 2.0, .14), ("hazard", (255, 200, 90), 1.4, .06)],
    bosses=[(56, 42, "The Hauler That Let Go"), (132, 60, "Inspector Vauss, Still Falling")], final="Inspector Vauss, Still Falling",
    dressing=[*each(4, ("ab_crucible", 24, 104), ("ab_furnace", 40, 92), ("ab_workbench", 48, 100), ("ab_conveyor", 30, 112), ("ab_limb_rack", 84, 114), ("ab_test_core", 24, 32), ("ab_casting_mould", 52, 30), ("ab_quench_tank", 60, 56)),
              *each(5, ("ab_ship_ribs", 92, 22), ("ab_shield_dome", 144, 44), ("ab_ship_ribs", 146, 78)), *each(3, ("ab_armour_rack", 118, 70), ("ab_training_dummy", 122, 80), ("ab_rivet_bin", 84, 76), ("ab_ore_cart", 138, 114))],
    bits=[("ab_chain_coil", 1)], chests=[(136, 117), (84, 80), (150, 60)],
)

# ------------------------------------------------------------------------------------------------ who's in them
_SPREAD = ((0, 0), (3, 1), (-3, 1), (1, 4), (-2, -3))
CW, CI, TB = "Crust-Walker", "Bathwater Cinder", "Trogg With a Bucket"
SW, SG, PM, CS_ = "Sleepwalker, Long Lost", "Doe With No Shadow", "Drowse-Moth", "Ram That Isn't Real"
DG, UT, WP, SV = "Dinner Guest, Seated", "Worg From Under the Table", "Shade With the Good Bottle", "Spilled Vintage"
NS, SS, PC, LW = "Stranded Naga", "Sentinel Who Didn't Notice", "Puddle Crab", "Leftover Water"
UV, FC, RL, QP = "Unreturned Volumes", "Fine Collector", "Reader at the Back of the Queue", "Shushing Sentinel"
PL_, SL, LL, CC = "Penitent With a Lamp", "Small Lie", "Large Lie", "The Father's Clerk"
WF, SKY, LI, HD = "Sentinel Facing In", "Keeper of the Spare Key", "Lamp That Looks Inward", "Headcount Drone"
DW_, DC, FS, CG = "Drone, Wrong Way Up", "Dropped Construct", "Falling Stock", "Loose Gear"
TRASH = {
    LAKE: [(75, 108, (TB, CI, TB, TB)), (50, 84, (CW, CI, CW, CI)), (100, 78, (CW, CW, TB, CI)), (46, 66, (CI, CI, CW, TB, CI)), (54, 16, (CW, CI, CW, CW)), (92, 24, (CI, CW, CI, CW, CI))],
    WAKING: [(82, 136, (SW, PM, SW, PM)), (70, 100, (SG, PM, SG, CS_)), (42, 82, (SW, SW, CS_, PM)), (122, 108, (CS_, CS_, SG, PM)), (138, 70, (PM, SG, PM, SW)), (44, 54, (SG, SW, PM, SG)), (106, 40, (SW, SG, SW, PM, CS_))],
    CELLAR: [(22, 66, (WP, SV, WP, UT)), (68, 66, (UT, UT, DG, UT)), (76, 42, (DG, WP, DG, SV)), (122, 36, (SV, SV, WP, DG)), (76, 92, (UT, DG, UT, UT)), (124, 94, (DG, DG, WP, UT, SV))],
    DRYSIDE: [(80, 24, (NS, PC, NS, PC)), (34, 28, (PC, PC, LW, PC)), (126, 28, (SS, NS, SS, LW)), (56, 54, (NS, LW, NS, SS)), (104, 54, (SS, PC, SS, NS)), (80, 56, (LW, LW, NS, LW, PC)), (80, 94, (SS, LW, NS, SS))],
    RETURNS: [(36, 102, (RL, RL, UV, RL)), (36, 76, (QP, RL, FC, RL)), (24, 42, (UV, FC, UV, QP)), (48, 46, (FC, UV, UV)), (96, 86, (UV, RL, FC, UV)), (120, 88, (QP, FC, QP, UV, RL)), (134, 44, (FC, FC, UV, RL))],
    CONFESS: [(65, 130, (PL_, SL, PL_, CC)), (40, 127, (SL, SL, PL_, SL)), (90, 127, (CC, SL, PL_, SL)), (65, 108, (CC, PL_, LL, PL_)), (65, 72, (LL, SL, LL, CC)), (40, 50, (LL, SL, SL, LL, SL)), (92, 30, (SL, LL, PL_, LL))],
    CELL: [(82, 142, (WF, LI, WF, HD)), (30, 112, (WF, HD, SKY, HD)), (134, 112, (SKY, LI, WF, HD)), (24, 72, (LI, WF, LI, HD)), (140, 72, (WF, WF, HD, SKY)), (52, 32, (SKY, HD, WF, LI)), (112, 32, (WF, LI, SKY, HD)), (82, 50, (SKY, WF, LI, WF, HD))],
    UPSIDE: [(84, 120, (DW_, CG, DW_, CG)), (44, 106, (DC, CG, DC, FS)), (28, 94, (FS, FS, DW_, DC)), (32, 66, (CG, DW_, CG, DC)), (92, 32, (DC, FS, DC, DW_)), (126, 44, (FS, DC, CG, DC, DW_))],
}
PLANS.update(W2.build(ring, grid, each))
PLANS.update(W3.build(ring, grid, each))
PLANS.update(W4.build(ring, grid, each))
PLANS.update(W5.build(ring, grid, each))
PLANS.update(W6.build(ring, grid, each))
PLANS.update(W7.build(ring, grid, each))
PLANS.update(W8.build(ring, grid, each))
PLANS.update(W9.build(ring, grid, each))
PLANS.update(W10.build(ring, grid, each))
PLANS.update(W11.build(ring, grid, each))
PLANS.update(W12.build(ring, grid, each))
PLANS.update(W13.build(ring, grid, each))
PLANS.update(W14.build(ring, grid, each))
PLANS.update(W15.build(ring, grid, each))
PLANS.update(W16.build(ring, grid, each))
PLANS.update(W17.build(ring, grid, each))
PLANS.update(W18.build(ring, grid, each))
PLANS.update(W19.build(ring, grid, each))
PLANS.update(W20.build(ring, grid, each))
PLANS.update(W21.build(ring, grid, each))
PLANS.update(W22.build(ring, grid, each))
PLANS.update(W23.build(ring, grid, each))
PLANS.update(W24.build(ring, grid, each))
PLANS.update(W25.build(ring, grid, each))
PLANS.update(W26.build(ring, grid, each))
PLANS.update(W27.build(ring, grid, each))
PLANS.update(W28.build(ring, grid, each))
TRASH.update(W2.TRASH)
TRASH.update(W3.TRASH)
TRASH.update(W4.TRASH)
TRASH.update(W5.TRASH)
TRASH.update(W6.TRASH)
TRASH.update(W7.TRASH)
TRASH.update(W8.TRASH)
TRASH.update(W9.TRASH)
TRASH.update(W10.TRASH)
TRASH.update(W11.TRASH)
TRASH.update(W12.TRASH)
TRASH.update(W13.TRASH)
TRASH.update(W14.TRASH)
TRASH.update(W15.TRASH)
TRASH.update(W16.TRASH)
TRASH.update(W17.TRASH)
TRASH.update(W18.TRASH)
TRASH.update(W19.TRASH)
TRASH.update(W20.TRASH)
TRASH.update(W21.TRASH)
TRASH.update(W22.TRASH)
TRASH.update(W23.TRASH)
TRASH.update(W24.TRASH)
TRASH.update(W25.TRASH)
TRASH.update(W26.TRASH)
TRASH.update(W27.TRASH)
TRASH.update(W28.TRASH)
_DUST = {"sprites": ["p_mote_arcane"], "count": 8, "size": 0.35, "fall": -2, "wind": 1, "sway": 8, "spin": 0}
EFFECTS = {f: dict(shade={"layer": "shade_cave_vignette", "strength": s}, particles=_DUST) for f, s in
           ((LAKE, .24), (WAKING, .06), (CELLAR, .24), (DRYSIDE, .16), (RETURNS, .16), (CONFESS, .26), (CELL, .16), (UPSIDE, .12), *W2.SHADES.items(), *W3.SHADES.items(), *W4.SHADES.items(), *W5.SHADES.items(), *W6.SHADES.items(), *W7.SHADES.items(), *W8.SHADES.items(), *W9.SHADES.items(), *W10.SHADES.items(), *W11.SHADES.items(), *W12.SHADES.items(), *W13.SHADES.items(), *W14.SHADES.items(), *W15.SHADES.items(), *W16.SHADES.items(), *W17.SHADES.items(), *W18.SHADES.items(), *W19.SHADES.items(), *W20.SHADES.items(), *W21.SHADES.items(), *W22.SHADES.items(), *W23.SHADES.items(), *W24.SHADES.items(), *W25.SHADES.items(), *W26.SHADES.items(), *W27.SHADES.items(), *W28.SHADES.items())}


def packs(name):
    return [(60, [(x + dx, y + dy, m) for m, (dx, dy) in zip(who, _SPREAD)]) for (x, y, who) in TRASH[name]]


for _f, _p in PLANS.items():
    _p["dressing"] = [d for d in _p["dressing"] if d]
    _p.update(size=SIZE[_f], door=DOOR[_f], start=START[_f], desc=DESC[_f], region=REGION[_f], slug="mythic_" + SLUG[_f], baked=f"assets/tiles/mythic/baked_{SLUG[_f]}", packs=packs(_f), effects={**EFFECTS[_f], **_p.get("effects", {})})
KIT = CaveKit("mythic_wings", PLANS)
SKIPPED = KIT.E.SKIPPED


def generate_floor(name):
    return KIT.generate(name)


if __name__ == "__main__":
    for f in FLOORS:
        z = KIT.generate(f)
        print(f, z.width, "x", z.height, "| bosses", z.boss_positions, "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == f])
