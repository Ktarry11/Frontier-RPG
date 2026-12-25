"""
Hand-built: the fifth eight mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE OTHER SOCK (150x176), the Drover's Boot. He'd got both of his boots off by then. It's a sock, and somebody's been darning it.
    The Rib    The Leg (1 the Needle, Who Gave Up)    The Heel    The Toe (2 the Smell, All Grown Up)
THE EMPTY HELM (156x172), the Scarlet Armory. It's a great helm, from the front, and there's nobody in it, and it's looking at you.
    The Gorget (1 the Squire, Still Polishing)    The Breaths    The Visor    The Crest (2 the Armor That Fits Everybody)
THE ANCHOR THAT WENT UP (164x176), the Slipways. They let it go, and it went the wrong way.
    The Crown (1 the Deckhand on the End of It)    The Shank    The Stock    The Ring (2 the Ship They Never Launched)
THE LAST VINTAGE (150x176), Maraudon's Wicked Grotto. It's a bunch of grapes, and it's gone over.
    The bottom grape    The Press (1 the Treader, Purple to the Knees)    The bunch    The Leaf (2 What the Wine Remembers)
THE NIGHT OFF (170x166), the Cabinet of Stars. The moon asked for one night, and somebody's got to stand in for her. It's a crescent with a star in its arms.
    The South Horn (1 the Understudy Moon)    The Dark    The Star (2 the Side That Nobody Sees)
THE OTHER MINER (164x170), the Mother Vein. They've been digging for forty years, and there's always been somebody knocking back. It's a pick.
    The Haft (1 the Canary, Still Singing)    The Eye    The two points (2 the One Digging the Other Way)
THE FOURTH REACTOR (166x166), the Exclusion Zone. There were only ever meant to be three. It's the sign that they put on the door.
    The Step    The South Blade (1 the Night Shift)    The Core (2 Half a Life)    The two high blades
THE VIGIL (140x178), Hearthglen. They lit it for somebody, and they said that they'd sit up. It's a candle.
    The Dish    The Candle (1 the Verger, Who Snuffs Them)    The Flame (2 the Light They Left On)
"""
import math

from tools.cave_kit import lobes, poly, rect, room
from tools.handbuilt_mythic_wings_4 import _arc, _line

SOCK, HELM, ANCHOR, GRAPE = "The Drover's Boot: The Other Sock", "Scarlet Monastery: The Relic Vault", "The Admiralty Yards: The Condemned Slip", "Maraudon: The Last Vintage"
MOON, PICK, FOURTH, VIGIL = "The Cabinet of Stars: The Night Off", "The Mother Vein: The Far Workings", "The Exclusion Zone: The Fourth Reactor", "Hearthglen: The Vigil"
FLOORS = (SOCK, HELM, ANCHOR, GRAPE, MOON, PICK, FOURTH, VIGIL)
OUTSIDE = {
    "The Drover's Boot": ("The Drover's Boot", (124, 14), (124, 19)),
    "Scarlet Monastery: Armory": ("Scarlet Monastery: Armory", (121, 5), (121, 10)),
    "The Admiralty Yards: The Slipways": ("The Admiralty Yards: The Slipways", (20, 104), (20, 109)),
    "Maraudon: The Wicked Grotto": ("Maraudon: The Wicked Grotto", (104, 17), (104, 22)),
    "The Cabinet of Stars": ("The Cabinet of Stars", (102, 101), (102, 106)),
    "The Mother Vein": ("The Cistern", (54, 9), (54, 14)),
    "The Exclusion Zone": ("The Exclusion Zone: The Foot", (75, 79), (75, 84)),
    "Hearthglen": ("Hearthglen", (118, 6), (118, 11)),
}
SLUG = {SOCK: "sock", HELM: "helm", ANCHOR: "anchor", GRAPE: "grape", MOON: "moon", PICK: "pick", FOURTH: "fourth", VIGIL: "vigil"}
SIZE = {SOCK: (150, 176), HELM: (156, 174), ANCHOR: (156, 178), GRAPE: (150, 176), MOON: (170, 166), PICK: (168, 172), FOURTH: (166, 166), VIGIL: (140, 178)}
DOOR = {SOCK: (104, 3), HELM: (78, 173), ANCHOR: (30, 177), GRAPE: (75, 175), MOON: (112, 165), PICK: (26, 171), FOURTH: (83, 165), VIGIL: (70, 177)}
START = {SOCK: (104, 11), HELM: (78, 165), ANCHOR: (30, 169), GRAPE: (75, 167), MOON: (112, 157), PICK: (26, 163), FOURTH: (83, 157), VIGIL: (70, 169)}
DESC = {
    SOCK: "It's wool, and it's warm, and it's grey, and it goes down a long way. Every stitch is as wide as a road. About halfway along, somebody's started mending a hole in blue, and then they've stopped, and the needle's still in it.",
    HELM: "It's a vault under the Armory, with a red carpet down the middle. There's a suit of plate on a stand on either side of you, and there's another one, and another. They've all got a small brass plate with a man's name on it. The last stand's empty, and the plate's been left blank.",
    ANCHOR: "It's the fourth slip, and it isn't on the Admiralty's plan. There's a ship on it. She's very nearly finished, and she's beautiful, and she's got forty years of dust on her. There's bunting still up along the rail. The chocks have been knocked out, and she hasn't moved.",
    GRAPE: "It's sweet, and it's purple, and it's much too warm. The walls are round, and they give when you lean on them. You feel very well all of a sudden. You think that you'll have a sit-down.",
    MOON: "It's silver on this side of the line, and on the other side there's nothing at all. There's a stool, and there's a mirror with bulbs round it, and there's a card propped up on it that says, 'You'll be fine! Just hang there.'",
    PICK: "You tap on the wall, for a joke, with one knuckle. You do it three times. There's a pause, and then it comes back, three times, and it's a good deal closer than you'd like.",
    FOURTH: "It's humming, and so are your teeth. There's a sign on the wall that's got three on it, and somebody's put the '3' in a box, and they've written 'plus one' next to it, very small.",
    VIGIL: "There's wax up to your ankles, and it's still soft. There are chairs all the way up the stair, in twos, and there's a blanket on every one, and they've all been folded. There's only the one light. It's a long way up, and it's very steady.",
}
DW, PL, CS, SK, UF, NA = "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "mulgore/ground/"
DM, FE, SN, CL = "dire_maul/ground/dm_", "feralas/ground/fe_", "southern_needles/materials/", "cold_lands/ground/cl_"
_bare = dict(edge=[], bits=[])


def _blade(deg, r0, r1, half, cx=83, cy=74):
    """One blade of the sign: a wedge of a ring."""
    a = [math.radians(deg - half + 2 * half * i / 10) for i in range(11)]
    return poly(*[(cx + r1 * math.cos(t), cy + r1 * math.sin(t)) for t in a], *[(cx + r0 * math.cos(t), cy + r0 * math.sin(t)) for t in reversed(a)])


def _star(cx, cy, r, r2):
    return poly(*[(cx + (r if i % 2 == 0 else r2) * math.sin(math.pi * i / 5), cy - (r if i % 2 == 0 else r2) * math.cos(math.pi * i / 5)) for i in range(10)])


def build(ring, grid, each):
    """The eight plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE OTHER SOCK
    P[SOCK] = dict(
        seed=1751,
        rooms={
            "The Rib": room(rect(82, 8, 126, 34, 3), "rib", edge=[("sn_rope_coil", 3)]), "The Leg": room(poly((88, 34), (120, 34), (118, 66), (124, 98), (130, 128), (112, 146), (82, 146), (82, 98), (90, 66)), "wool", edge=[("sn_rope_coil", 3)]),
            "The Heel": room(lobes((116, 128, 20, 19)), "blue", **_bare), "The Foot": room(poly((14, 112), (84, 100), (112, 146), (84, 162), (30, 162), (12, 148)), "wool", edge=[("sn_rope_coil", 3)]), "The Toe": room(lobes((30, 137, 23, 24)), "blue", edge=[("sn_rope_coil", 3)]),
            **{f"_s{i}": room(rect(90, y, 118, y + 3, 0), "blue", **_bare) for i, y in enumerate((46, 58))}, **_line("darn", [(92, 74), (108, 92), (94, 92), (110, 74)], 2.4, "blue"),
        },
        links=[([(104, 8), (104, 44)], 15, "rib")],
        pools=[], floors={"rib": (SN + "sn_rope_matting", .72), "wool": ("frontier_town/interiors/floor_fur_carpet", .72), "blue": (SK + "ab_blue_carpet", .74)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("blue", (170, 190, 255), 3.0, .1)],
        bosses=[(104, 60, "The Needle, Who Gave Up"), (28, 136, "The Smell, All Grown Up")], final="The Smell, All Grown Up",
        dressing=[*each(4, ("sn_rope_coil", 92, 100), ("sn_rope_coil", 118, 104), ("sn_plank_stack", 56, 120))], bits=[], chests=[(128, 134), (20, 156), (88, 14)],
    )
    # ============================================================================================ THE EMPTY HELM
    he = [("ab_chain_coil", 4), ("ip_candelabra", 4)]
    P[HELM] = dict(
        seed=1752,
        rooms={"The Vault Door": room(rect(64, 152, 92, 166, 3), "stone", edge=[]), "The Hall of Stands": room(rect(48, 82, 108, 128, 3), "stone", edge=[]), "_red": room(rect(73, 66, 83, 164, 0), "red", **_bare), "The Forge Room": room(rect(12, 88, 36, 116, 3), "iron", edge=[]), "The Chaplain's Cell": room(rect(120, 88, 144, 116, 3), "stone", edge=[]), "The Reliquary": room(poly((44, 24), (60, 14), (96, 14), (112, 24), (112, 50), (96, 60), (60, 60), (44, 50)), "red", edge=[]), "_step": room(poly((60, 28), (96, 28), (96, 46), (60, 46)), "stone", **_bare)},
        links=[([(78, 158), (78, 168)], 13, "stone"), ([(78, 156), (78, 122)], 11, "stone"), ([(54, 102), (30, 102)], 9, "stone"), ([(102, 102), (126, 102)], 9, "stone"), ([(78, 90), (78, 48)], 13, "red")],
        pools=[], floors={"stone": (CS + "marble_grid", .5), "red": (PL + "cathedral_runner", .72), "iron": (SK + "ab_iron_plates", .6)}, walls={"wall": (DW + "rock_wall", .32)}, glows=[("red", (255, 170, 120), 2.0, .12)],
        bosses=[(78, 140, "The Squire of the Vault"), (78, 36, "The Armor That Wears Them")], final="The Armor That Wears Them",
        dressing=[*grid("ab_armour_rack", 4, (54, 64, 92, 102), (88, 104, 120)), *each(4, ("uf_shield_rack", 18, 92), ("uf_ingot_rack", 30, 92), ("ab_furnace", 18, 110), ("sarcophagus", 132, 94), ("ip_desk", 138, 112), ("bbc_candelabra", 52, 30), ("bbc_candelabra", 104, 30), ("bbc_candelabra", 52, 46), ("bbc_candelabra", 104, 46)), *each(5, ("ab_knight_statue", 66, 154), ("ab_knight_statue", 90, 154))], bits=[], chests=[(16, 102), (126, 112), (100, 38)],
    )
    # ============================================================================================ THE ANCHOR THAT WENT UP
    an = [("stv_barrel_stack", 3), ("sn_rope_coil", 3), ("ab_chain_coil", 4)]
    P[ANCHOR] = dict(
        seed=1753,
        rooms={"The Gate Shed": room(rect(18, 154, 44, 170, 3), "wood", edge=[]), "The Mould Loft": room(rect(16, 98, 46, 128, 3), "wood", edge=[]), "The Slip": room(poly((66, 144), (118, 144), (124, 60), (92, 20), (60, 60)), "stone", edge=[]), "_hull": room(poly((78, 134), (106, 134), (110, 66), (92, 34), (74, 66)), "keel", **_bare), "The Rigging Store": room(rect(130, 104, 148, 130, 2), "wood", edge=[])},
        links=[([(30, 162), (30, 172)], 13, "wood"), ([(30, 158), (30, 122)], 11, "wood"), ([(38, 112), (56, 108), (72, 116)], 11, "stone"), ([(116, 118), (136, 118)], 9, "stone")],
        pools=[], floors={"wood": (CS + "library_wood", .62), "stone": (SK + "ab_iron_plates", .62), "keel": (CS + "library_wood", .85)}, walls={"wall": (SK + "sk_storm_rock", .34)}, glows=[("keel", (190, 215, 255), 2.4, .14)],
        bosses=[(30, 144, "The Shipwright Who Struck Her Off"), (92, 78, "The Ship They Never Launched")], final="The Ship They Never Launched",
        dressing=[*each(6, ("ab_ship_ribs", 78, 122), ("ab_ship_ribs", 106, 122), ("sn_scaffold", 66, 92), ("sn_scaffold", 118, 92)), *each(4, ("ab_chain_coil", 72, 138), ("ab_chain_coil", 112, 138), ("ip_desk", 24, 104), ("cs_scroll_crate", 40, 104), ("crate_stack", 134, 108), ("ip_barrel_stack", 144, 124)), *each(3, ("sn_rope_coil", 136, 124), ("uf_blueprint_lectern", 24, 122), ("ip_bench", 38, 158))], bits=[], chests=[(20, 114), (142, 114), (92, 44)],
    )
    # ============================================================================================ THE LAST VINTAGE
    gr = [("ip_barrel_stack", 3), ("ip_barrel_stack", 3), ("fe_giant_mushrooms", 4)]
    balls = {"The Dregs": (75, 154, 17, 14), "The Press": (75, 124, 19, 16), "The West Grape": (43, 108, 18, 16), "The East Grape": (107, 108, 18, 16), "The Middle Grape": (75, 92, 19, 16), "The Far West Grape": (30, 76, 17, 15), "The Far East Grape": (120, 76, 17, 15), "The Top Grape": (75, 60, 19, 16)}
    P[GRAPE] = dict(
        seed=1754,
        rooms={**{n: room(lobes((x, y, rx, ry)), "grape", edge=gr) for n, (x, y, rx, ry) in balls.items()}, **{f"_shine{i}": room(lobes((x - 6, y - 5, 5, 4)), "shine", **_bare) for i, (x, y, _a, _b) in enumerate(balls.values())},
               "The Leaf": room(poly((75, 40), (96, 44), (100, 34), (122, 34), (112, 22), (122, 8), (100, 12), (92, 4), (80, 16), (75, 6), (68, 18), (54, 8), (52, 20), (34, 20), (46, 32), (40, 42), (60, 40)), "leaf", edge=[("mg_reed_bed", 3)])},
        links=[([(75, 158), (75, 170)], 13, "stem"), ([(75, 150), (75, 128)], 11, "stem"), ([(68, 118), (50, 110)], 11, "stem"), ([(82, 118), (100, 110)], 11, "stem"), ([(75, 112), (75, 96)], 9, "stem"), ([(48, 102), (66, 94)], 11, "stem"), ([(102, 102), (84, 94)], 11, "stem"), ([(40, 98), (32, 84)], 9, "stem"), ([(110, 98), (118, 84)], 9, "stem"), ([(75, 86), (75, 28)], 13, "stem")],
        pools=[(43, 112, 6, 4, 0), (107, 112, 6, 4, 0)], water=(PL + "black_pond", .7, PL + "black_pond", .55), solid_pools=0.8,
        floors={"grape": (NA + "mu_wine_grass", .62), "shine": (DM + "carpet_w", .72), "stem": (FE + "loam_roots", .9), "leaf": (FE + "lush_grass", .8)}, walls={"wall": (FE + "loam_roots", .34)}, glows=[("grape", (190, 110, 255), 2.4, .16), ("shine", (230, 190, 255), 2.0, .2)],
        bosses=[(75, 139, "The Treader, Purple to the Knees"), (75, 28, "What the Wine Remembers")], final="What the Wine Remembers",
        dressing=[*each(4, ("ip_barrel_stack", 62, 128), ("ip_barrel_stack", 88, 128), ("ip_barrel_stack", 62, 66))], bits=[], chests=[(24, 72), (126, 72), (48, 16)],
    )
    # ============================================================================================ THE NIGHT OFF
    mo = [("cs_lens_telescope", 4), ("ip_chair", 3), ("cs_crystal_lantern", 4)]
    P[MOON] = dict(
        seed=1755,
        rooms={"The South Horn": room(lobes((112, 142, 14, 10)), "silver", edge=mo), "The Middle of the Moon": room(lobes((38, 84, 24, 28)), "silver", edge=mo), "The North Horn": room(lobes((112, 24, 12, 10)), "silver", edge=mo), "The Star": room(_star(116, 86, 34, 17), "gold", edge=[("cs_crystal_lantern", 4)])},
        links=[([(112, 148), (112, 160)], 13, "silver"), (_arc(92, 84, 62, 60, 72, 288, 40), 17, "silver"), (_arc(84, 84, 46, 46, 100, 260, 30), 13, "silver"), ([(58, 84), (92, 86)], 11, "dark")],
        pools=[], floors={"silver": ("moonglade/ground/mg_moon_rock", .62), "gold": (SK + "ae_gold_floor", .8), "dark": (DW + "black_rock", .8)}, walls={"wall": ("moonglade/ground/mg_night_sky", .5)}, glows=[("silver", (210, 226, 255), 4.0, .1), ("gold", (255, 226, 140), 5.0, .32)],
        bosses=[(68, 85, "The Understudy Moon"), (118, 84, "The Side That Nobody Sees")], final="The Side That Nobody Sees",
        dressing=[*each(3, ("ip_chair", 48, 70), ("ip_drawers", 44, 66)), *each(4, ("cs_lens_telescope", 60, 134))], bits=[], chests=[(116, 22), (28, 104), (116, 60)],
    )
    # ============================================================================================ THE OTHER MINER
    pi = [("sn_scaffold", 5), ("ip_crates", 3), ("sn_plank_stack", 3)]
    P[PICK] = dict(
        seed=1756,
        rooms={"The Broken Face": room(lobes((26, 156, 11, 9)), "rock", edge=[]), "The Old Stope": room(lobes((62, 112, 18, 12), (48, 122, 11, 9)), "rock", edge=[]), "The Flooded Heading": room(lobes((26, 72, 13, 11), (20, 60, 9, 8)), "rock", edge=[]), "The Lamp Station": room(lobes((130, 122, 14, 11), (140, 112, 10, 9)), "rock", edge=[]), "The Other Face": room(lobes((110, 40, 31, 22), (90, 30, 14, 12), (132, 50, 14, 12)), "ore", edge=[]), "_dug": room(lobes((110, 40, 15, 10)), "rock", **_bare)},
        links=[([(26, 156), (26, 166)], 11, "rock"), ([(28, 154), (34, 138), (48, 124)], 11, "rock"), ([(54, 108), (38, 92), (28, 76)], 9, "rock"), ([(74, 114), (98, 126), (122, 124)], 9, "rock"), ([(68, 106), (84, 84), (80, 66), (98, 50)], 11, "rock"), ([(138, 108), (146, 84), (134, 58)], 9, "rock"), ([(24, 56), (44, 36), (84, 30)], 7, "rock")],
        pools=[(18, 70, 5, 4, 0)], water=(DW + "black_pond", .5, DW + "black_pond", .4), solid_pools=0.7,
        floors={"rock": (DW + "black_rock", 1.05), "ore": (DW + "black_glass", .9)}, walls={"wall": (DW + "rock_wall", .3)}, glows=[("ore", (190, 170, 255), 2.4, .14)],
        bosses=[(36, 134, "The Canary, Still Singing"), (110, 42, "The One Digging the Other Way")], final="The One Digging the Other Way",
        dressing=[*each(4, ("rf_ore_cart", 56, 116), ("rf_ore_cart", 126, 118), ("sn_scaffold", 68, 104), ("sn_scaffold", 96, 36), ("ip_crates", 138, 124), ("ip_barrel_stack", 144, 112)), *each(3, ("bbc_rubble", 30, 160), ("bbc_rubble", 32, 78), ("bbc_rubble", 124, 48), ("stv_dock_lantern", 122, 126), ("sn_rope_coil", 46, 126))], bits=[], chests=[(20, 58), (146, 118), (88, 26)],
    )
    # ============================================================================================ THE FOURTH REACTOR
    fo = [("ab_storm_pillar", 5), ("ip_crates", 3)]
    P[FOURTH] = dict(
        seed=1757,
        rooms={"The Step": room(rect(71, 146, 95, 162, 3), "plate", edge=fo), "The South Blade": room(_blade(90, 26, 68, 30), "yellow", edge=fo), "The North-West Blade": room(_blade(210, 26, 68, 30), "yellow", edge=fo), "The North-East Blade": room(_blade(330, 26, 68, 30), "yellow", edge=fo), "The Core": room(lobes((83, 74, 18, 17)), "core", **_bare)},
        links=[([(83, 154), (83, 136)], 13, "plate"), ([(83, 106), (83, 82)], 9, "plate"), ([(76, 70), (54, 58)], 9, "plate"), ([(90, 70), (112, 58)], 9, "plate")],
        pools=[], floors={"plate": (SK + "ab_iron_plates", .66), "yellow": (SK + "ae_gold_floor", .66), "core": ("lowsky/glow_ground", .95)}, walls={"wall": (DW + "black_rock", .5)}, glows=[("core", (120, 255, 190), 9.0, .4), ("yellow", (255, 230, 120), 2.0, .1)],
        bosses=[(83, 102, "The Night Shift, Clocking On"), (83, 73, "Half a Life")], final="Half a Life",
        dressing=[*each(5, ("ab_storm_pillar", 62, 128), ("ab_storm_pillar", 104, 128))], bits=[], chests=[(36, 34), (130, 34), (24, 56)],
    )
    # ============================================================================================ THE VIGIL
    vi = [("ip_candelabra", 4), ("ip_bench", 3)]
    P[VIGIL] = dict(
        seed=1758,
        rooms={
            "The Dish": room(rect(22, 146, 118, 164, 7), "brass", edge=vi), "The Handle": room(lobes((124, 140, 10, 9)), "brass", **_bare), "The Candle": room(rect(48, 66, 92, 148, 4), "wax", edge=vi), "_drip": room(poly((48, 66), (60, 66), (58, 104), (50, 112)), "drip", **_bare), "_drip2": room(poly((82, 66), (92, 66), (91, 92), (85, 96)), "drip", **_bare),
            "The Flame": room(poly((70, 4), (82, 20), (92, 36), (90, 48), (80, 56), (60, 56), (50, 48), (48, 36), (58, 20)), "flame", edge=[]), "_in": room(poly((70, 22), (78, 36), (78, 46), (70, 52), (62, 46), (62, 36)), "white", **_bare),
        },
        links=[([(70, 158), (70, 172)], 13, "brass"), ([(70, 150), (70, 138)], 13, "wax"), ([(70, 74), (70, 50)], 11, "wick"), ([(112, 152), (122, 144)], 7, "brass")],
        pools=[], floors={"brass": (SK + "ae_bronze_floor", .7), "wax": (CS + "marble_grid", .74), "drip": (CS + "carpet_silver", .95), "wick": (NA + "mu_pyre_ash", .8), "flame": (SK + "ae_gold_floor", .92), "white": ("lowsky/glow_ground", 1.0)}, walls={"wall": (DW + "rock_wall", .3)},
        glows=[("flame", (255, 200, 110), 9.0, .44), ("white", (255, 246, 210), 3.0, .3)],
        bosses=[(70, 64, "The Verger, Who Snuffs Them"), (70, 36, "The Light They Left On")], final="The Light They Left On",
        dressing=[*each(3, *[("ip_bench", x, y) for x in (60, 80) for y in (84, 96, 124, 134)]), *each(4, ("ip_candelabra", 34, 154), ("ip_candelabra", 106, 154))], bits=[], chests=[(126, 138), (28, 152), (54, 72)],
    )
    return P


TR, LI, WM = "Thread, Coming Loose", "Lump of Lint", "Woolly Moth, Very Full"
GA, RU, ST = "Severed Gauntlet", "Blood-Rust", "Hollow Crusader"
RI, SG, BA = "Loose Hull Plate", "Clockwork Gull", "Pressed Shipwright"
FF, VI, CK = "Fruit Fly, Enormous", "Vine With a Thirst", "Satyr Who Won't Go Home"
ML, DK, SB = "Moonlighter", "Bit of the Dark", "Star on Its Break"
KN, DU, HE = "Knocker in the Wall", "Dust That Coughs", "Lamp-Helmet, Nobody Under It"
HZ, GE, CO = "Man in the Yellow Suit", "Ticking Box", "Puddle That Glows"
WX, MT, SN_ = "Wax That Remembers a Face", "Moth Who's Nearly There", "Nodding Watchman"
TRASH = {
    SOCK: [(104, 24, (LI, TR, LI, WM)), (104, 86, (TR, WM, TR, LI)), (98, 104, (WM, WM, LI, TR)), (104, 116, (LI, LI, TR, WM)), (92, 134, (TR, LI, WM, TR)), (62, 126, (WM, TR, LI, TR)), (58, 148, (LI, WM, WM, TR, LI))],
    HELM: [(78, 160, (GA, ST, GA, RU)), (64, 114, (ST, GA, RU, GA)), (94, 112, (RU, RU, ST, GA)), (24, 102, (RU, GA, RU, ST)), (132, 102, (ST, ST, GA, RU)), (78, 78, (GA, RU, ST, GA)), (56, 40, (ST, GA, RU, ST, GA))],
    ANCHOR: [(30, 160, (BA, RI, BA, SG)), (30, 114, (RI, BA, SG, BA)), (76, 114, (SG, RI, BA, RI)), (108, 116, (BA, BA, RI, SG)), (138, 116, (RI, SG, RI, BA)), (74, 74, (SG, BA, RI, BA)), (108, 66, (BA, RI, SG, RI, BA))],
    GRAPE: [(75, 154, (FF, FF, VI, FF)), (43, 104, (VI, CK, FF, FF)), (107, 104, (CK, VI, FF, VI)), (75, 94, (CK, CK, FF, VI)), (30, 78, (VI, VI, FF, CK)), (120, 78, (FF, CK, VI, FF)), (75, 62, (CK, VI, CK, FF, VI))],
    MOON: [(104, 142, (ML, SB, ML, DK)), (76, 140, (DK, ML, SB, ML)), (50, 122, (SB, SB, DK, ML)), (40, 50, (DK, DK, ML, SB)), (72, 28, (ML, SB, DK, SB)), (104, 24, (SB, ML, DK, DK)), (28, 66, (DK, DK, SB, ML, DK))],
    PICK: [(28, 158, (DU, HE, DU, KN)), (62, 112, (KN, DU, HE, DU)), (28, 74, (HE, HE, KN, DU)), (98, 124, (KN, KN, DU, HE)), (134, 118, (DU, KN, HE, KN)), (82, 74, (HE, DU, KN, DU)), (132, 54, (KN, HE, HE, DU, KN))],
    FOURTH: [(83, 148, (GE, HZ, CO, GE)), (66, 132, (HZ, HZ, GE, CO)), (100, 132, (CO, CO, HZ, GE)), (44, 54, (GE, CO, HZ, GE)), (34, 44, (HZ, GE, CO, HZ)), (122, 54, (CO, HZ, GE, CO)), (132, 44, (GE, HZ, HZ, CO, GE))],
    VIGIL: [(40, 156, (SN_, MT, WX, MT)), (100, 156, (MT, MT, SN_, WX)), (70, 132, (WX, SN_, MT, WX)), (60, 90, (SN_, SN_, WX, MT)), (80, 80, (MT, WX, MT, SN_)), (66, 112, (WX, MT, SN_, MT, WX))],
}
SHADES = {SOCK: .14, HELM: .16, ANCHOR: .1, GRAPE: .16, MOON: .1, PICK: .2, FOURTH: .14, VIGIL: .16}
