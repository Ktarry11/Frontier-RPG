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

SOCK, HELM, ANCHOR, GRAPE = "The Drover's Rest: The Blind Canyon", "Scarlet Monastery: The Relic Vault", "The Admiralty Yards: The Condemned Slip", "Maraudon: The Satyr Cellars"
MOON, PICK, FOURTH, VIGIL = "The Cabinet of Stars: The Dark Room", "The Mother Vein: The Far Workings", "The Exclusion Zone: The Fourth Reactor", "Hearthglen: The Vigil"
FLOORS = (SOCK, HELM, ANCHOR, GRAPE, MOON, PICK, FOURTH, VIGIL)
OUTSIDE = {
    "The Drover's Rest": ("The Drover's Rest", (59, 34), (59, 39)),
    "Scarlet Monastery: Armory": ("Scarlet Monastery: Armory", (121, 5), (121, 10)),
    "The Admiralty Yards: The Slipways": ("The Admiralty Yards: The Slipways", (20, 104), (20, 109)),
    "Maraudon: The Wicked Grotto": ("Maraudon: The Wicked Grotto", (104, 17), (104, 22)),
    "The Cabinet of Stars": ("The Cabinet of Stars", (102, 101), (102, 106)),
    "The Mother Vein": ("The Cistern", (54, 9), (54, 14)),
    "The Exclusion Zone": ("The Exclusion Zone: The Foot", (75, 79), (75, 84)),
    "Hearthglen": ("Hearthglen", (118, 6), (118, 11)),
}
SLUG = {SOCK: "sock", HELM: "helm", ANCHOR: "anchor", GRAPE: "grape", MOON: "moon", PICK: "pick", FOURTH: "fourth", VIGIL: "vigil"}
SIZE = {SOCK: (160, 172), HELM: (156, 174), ANCHOR: (156, 178), GRAPE: (170, 168), MOON: (160, 168), PICK: (168, 172), FOURTH: (172, 150), VIGIL: (144, 176)}
DOOR = {SOCK: (104, 3), HELM: (78, 173), ANCHOR: (30, 177), GRAPE: (28, 167), MOON: (26, 167), PICK: (26, 171), FOURTH: (148, 149), VIGIL: (28, 175)}
START = {SOCK: (104, 11), HELM: (78, 165), ANCHOR: (30, 169), GRAPE: (28, 159), MOON: (26, 159), PICK: (26, 163), FOURTH: (148, 141), VIGIL: (28, 167)}
DESC = {
    SOCK: "It's a canyon with one way in, and it's dark, and the walls lean over. There are footprints down the middle of it. They're a giant's, and they're a long way apart, because he was running. Somewhere up ahead there's a calf crying.",
    HELM: "It's a vault under the Armory, with a red carpet down the middle. There's a suit of plate on a stand on either side of you, and there's another one, and another. They've all got a small brass plate with a man's name on it. The last stand's empty, and the plate's been left blank.",
    ANCHOR: "It's the fourth slip, and it isn't on the Admiralty's plan. There's a ship on it. She's very nearly finished, and she's beautiful, and she's got forty years of dust on her. There's bunting still up along the rail. The chocks have been knocked out, and she hasn't moved.",
    GRAPE: "It's a cellar, and it goes a long way back. There are three long vaults with casks up to the roof on both sides, and the casks are breathing. It smells very sweet. You can hear your own name being said, quite low, from the inside of one of them, in a voice that you know.",
    MOON: "It's the part of the Cabinet that he didn't put on the plan. The cases are all here, with their numbers on, and there's nothing in them. The dust on the glass is on the inside. There's a dome at the end, and it ought to have stars painted on it, and it doesn't.",
    PICK: "You tap on the wall, for a joke, with one knuckle. You do it three times. There's a pause, and then it comes back, three times, and it's a good deal closer than you'd like.",
    FOURTH: "It's humming, and so are your teeth. There's a corridor with a coat hanging up in it, and there's a row of dials, and every one of them's right over at the end. The sign on the wall says that there are three. There's a blue light under the door of the hall, and it's very steady.",
    VIGIL: "It's a small chapel, over the town gate, with a stair going up out of it. There are chairs all the way up, in twos, and there's a blanket on every one, and they've all been folded. There's only the one light. It's in the window at the top, where you'd be able to see it from the road.",
}
DW, PL, CS, SK, UF, NA = "deadwind/ground/dw_", "plaguelands/ground/pl_", "caelora/ground/cs_", "sky/ground/", "underforge/ground/uf_", "mulgore/ground/"
KWV = "tallows/ground/kw_"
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
        rooms={"The Way He Ran": room(rect(94, 6, 114, 22, 2), "sand", edge=[]), "The Broken Ground": room(poly((84, 30), (122, 34), (130, 58), (110, 76), (82, 66), (74, 46)), "sand", edge=[("sn_boulder_red", 3), ("sn_kodo_skull", 4)]), "The Boneyard": room(lobes((36, 76, 22, 17), (52, 88, 13, 11)), "bone", edge=[("sn_rib_bones", 3), ("sn_kodo_skull", 3)]),
               "The Dry Fall": room(lobes((134, 110, 15, 17)), "rock", edge=[("sn_boulder_red", 3)]), "The Far End": room(poly((40, 132), (62, 118), (100, 120), (112, 136), (100, 158), (60, 162), (40, 152)), "sand", edge=[("sn_boulder_red", 3), ("sn_rib_bones", 3)]), "_pit": room(lobes((76, 140, 17, 11)), "dark", **_bare)},
        links=[([(104, 8), (104, 44)], 13, "sand"), ([(82, 58), (62, 68), (48, 76)], 11, "sand"), ([(122, 54), (136, 76), (134, 100)], 9, "rock"), ([(50, 94), (56, 108), (66, 126)], 11, "sand"), ([(126, 118), (114, 130), (100, 138)], 9, "rock")],
        pools=[], floors={"sand": (SN + "sn_packed_path", .66), "bone": (PL + "bone_dirt", .72), "rock": (SN + "sn_polished_shelf", .6), "dark": (DW + "black_rock", .9)}, walls={"wall": (SN + "sn_layered_stone", .3)}, glows=[("dark", (150, 170, 220), 2.4, .1)],
        bosses=[(104, 34, "The Last Dog He Had"), (76, 140, "What Was Calling Like a Calf")], final="What Was Calling Like a Calf",
        dressing=[*each(5, ("ashx_demon_ribcage", 34, 72), ("ashx_demon_ribcage", 92, 126)), *each(4, ("sn_kodo_skull", 50, 84), ("sn_toppled_column", 138, 104), ("sn_split_stone", 112, 66))], bits=[], chests=[(28, 84), (138, 118), (50, 150)],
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
        rooms={"The Sweating Door": room(lobes((28, 150, 11, 9)), "stone", edge=[]), "The First Vault": room(rect(18, 34, 40, 126, 4), "stone", edge=[]), "The Second Vault": room(rect(62, 34, 84, 140, 4), "stone", edge=[]), "The Third Vault": room(rect(106, 34, 128, 126, 4), "stone", edge=[]), "The Cistern": room(lobes((146, 84, 14, 22)), "lees", edge=[]), "The Deep Cask": room(lobes((117, 18, 26, 11), (96, 20, 12, 9)), "lees", edge=[])},
        links=[([(28, 150), (28, 162)], 11, "stone"), ([(28, 148), (28, 120)], 9, "stone"), ([(32, 42), (70, 42)], 9, "stone"), ([(76, 132), (112, 118)], 9, "stone"), ([(122, 84), (140, 84)], 9, "lees"), ([(117, 44), (117, 22)], 13, "lees")],
        pools=[(148, 84, 7, 11, 0)], water=(DW + "black_pond", .5, DW + "black_pond", .4), solid_pools=0.7,
        floors={"stone": (FE + "marble_moss", .55), "lees": (CS + "violet_flagstones", .55)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("lees", (210, 130, 230), 2.6, .16)],
        bosses=[(28, 134, "The Keeper of the Cellar"), (114, 22, "What the Wine Remembers")], final="What the Wine Remembers",
        dressing=[*grid("ip_keg_rack", 4, (22, 36), (50, 66, 82, 98)), *grid("ip_barrel_stack", 4, (66, 80), (56, 74, 92, 110)), *grid("ip_keg_rack", 4, (110, 124), (52, 68, 100)), *each(4, ("satyr_throne", 118, 12), ("orc_brazier", 100, 16), ("orc_brazier", 136, 16)), *each(5, ("fe_vine_tangle", 72, 38), ("fe_vine_tangle", 140, 66))], bits=[], chests=[(24, 40), (72, 134), (148, 100)],
    )
    # ============================================================================================ THE NIGHT OFF
    mo = [("cs_lens_telescope", 4), ("ip_chair", 3), ("cs_crystal_lantern", 4)]
    P[MOON] = dict(
        seed=1755,
        rooms={"The Unlit Drawer": room(rect(14, 144, 38, 160, 2), "stone", edge=[]), "The Empty Cases": room(rect(14, 74, 40, 116, 2), "stone", edge=[]), "The Astronomer's Cot": room(rect(62, 116, 92, 138, 2), "wood", edge=[]), "The Dome": room(lobes((102, 52, 44, 38)), "night", edge=[]), "_ring": room(lobes((102, 52, 28, 23)), "stone", **_bare), "_hole": room(lobes((102, 52, 15, 12)), "night", **_bare)},
        links=[([(26, 152), (26, 162)], 13, "stone"), ([(26, 150), (27, 110)], 11, "stone"), ([(32, 112), (52, 124), (68, 126)], 9, "stone"), ([(34, 80), (50, 68), (66, 60)], 13, "stone"), ([(84, 122), (98, 106), (102, 84)], 9, "stone")],
        pools=[], floors={"stone": (CS + "marble_grid", .44), "wood": (CS + "library_wood", .5), "night": (DW + "black_glass", .55)}, walls={"wall": (DW + "rock_wall", .24)}, glows=[("night", (150, 170, 255), 3.0, .16)],
        bosses=[(26, 128, "The Star That Went Wrong"), (102, 52, "The Side That Nobody Sees")], final="The Side That Nobody Sees",
        dressing=[*grid("cs_crystal_birdcage", 4, (18, 36), (80, 94, 108)), *each(4, ("md_bed_left", 68, 120), ("ip_desk", 84, 120), ("cs_orrery", 72, 30), ("cs_orrery", 134, 70)), *each(3, ("cs_crystal_lantern", 88, 132), ("ip_trunk", 66, 134))], bits=[], chests=[(32, 78), (88, 128), (134, 32)],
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
        rooms={"The Air Lock": room(rect(136, 128, 160, 142, 2), "iron", edge=[]), "The Control Room": room(rect(118, 74, 160, 98, 2), "tile", edge=[]), "The Turbine Hall": room(rect(22, 96, 104, 126, 2), "iron", edge=[]), "The Changing Room": room(rect(126, 28, 156, 50, 2), "tile", edge=[]), "The Hall": room(rect(18, 20, 100, 76, 3), "iron", edge=[]), "_core": room(lobes((58, 48, 19, 16)), "glow", **_bare)},
        links=[([(148, 134), (148, 144)], 13, "iron"), ([(148, 132), (146, 92)], 11, "iron"), ([(142, 80), (142, 44)], 9, "tile"), ([(124, 90), (110, 104), (98, 110)], 11, "iron"), ([(36, 102), (36, 70)], 13, "iron"), ([(130, 36), (112, 38), (94, 42)], 9, "iron")],
        pools=[], floors={"iron": (SK + "ab_iron_plates", .66), "tile": (CS + "glazed_tiles", .42), "glow": (CS + "cyan_pool", .75)}, walls={"wall": (SK + "ab_iron_plates", .24)}, glows=[("glow", (130, 255, 220), 8.0, .45)],
        bosses=[(148, 114, "The Night Shift, Clocking On"), (58, 48, "Half a Life")], final="Half a Life",
        dressing=[*each(4, ("ip_desk", 124, 78), ("ip_desk", 136, 78), ("ip_desk", 152, 78), ("ip_wardrobe", 132, 32), ("ip_wardrobe", 142, 32), ("ip_wardrobe", 152, 32), ("cs_valve_wheel", 28, 26), ("cs_valve_wheel", 90, 26), ("uc_pipe_cluster", 24, 68), ("uc_pipe_cluster", 92, 68)), *each(5, ("sk_giant_gear", 46, 110), ("sk_giant_gear", 70, 110), ("gob_boiler_tank", 94, 102)), *each(3, ("ip_crates", 28, 120), ("ip_bench", 140, 46))], bits=[], chests=[(154, 92), (132, 46), (94, 48)],
    )
    # ============================================================================================ THE VIGIL
    vi = [("ip_candelabra", 4), ("ip_bench", 3)]
    P[VIGIL] = dict(
        seed=1758,
        rooms={"The Chapel Gate": room(rect(16, 152, 40, 168, 2), "stone", edge=[]), "The Long Pews": room(rect(16, 92, 70, 126, 3), "stone", edge=[]), "The Vestry": room(rect(102, 104, 130, 126, 2), "wood", edge=[]), "The Stair of Chairs": room(rect(86, 58, 108, 90, 2), "runner", edge=[]), "The Window Room": room(poly((48, 18), (106, 18), (112, 34), (100, 50), (54, 50), (42, 34)), "stone", edge=[]), "_sill": room(rect(62, 20, 92, 30, 2), "light", **_bare)},
        links=[([(28, 160), (28, 170)], 13, "stone"), ([(28, 158), (30, 120)], 11, "stone"), ([(64, 112), (108, 116)], 9, "stone"), ([(62, 100), (82, 92), (94, 82)], 11, "runner"), ([(96, 64), (90, 44)], 11, "runner")],
        pools=[], floors={"stone": (CS + "marble_grid", .52), "wood": (CS + "library_wood", .54), "runner": (PL + "cathedral_runner", .62), "light": (KWV + "wax_cream", 1.0)}, walls={"wall": (DW + "rock_wall", .34)}, glows=[("light", (255, 215, 140), 9.0, .5), ("runner", (255, 200, 140), 1.8, .08)],
        bosses=[(29, 140, "The Verger, Who Snuffs Them"), (77, 36, "The Light They Left On")], final="The Light They Left On",
        dressing=[*grid("ip_bench", 3, (24, 42, 58), (98, 107, 118)), *each(3, ("ip_chair", 90, 62), ("ip_chair", 104, 62), ("ip_chair", 90, 72), ("ip_chair", 104, 72), ("ip_chair", 104, 84)), *each(4, ("ip_candelabra", 20, 96), ("ip_candelabra", 66, 96), ("ip_wardrobe", 108, 107), ("ip_desk", 122, 108), ("ip_candelabra", 50, 26), ("ip_candelabra", 104, 26)), *each(4, ("kw_wax_stumps", 77, 23))], bits=[], chests=[(124, 122), (62, 122), (100, 40)],
    )
    return P


TR, LI, WM = "Buzzard That Waited", "Pack Runt, Starving", "Bone-Fed Hyena"
GA, RU, ST = "Severed Gauntlet", "Blood-Rust", "Hollow Crusader"
RI, SG, BA = "Loose Hull Plate", "Clockwork Gull", "Pressed Shipwright"
FF, VI, CK = "Cellar Fly", "Strangling Vine", "Wine-Mad Satyr"
ML, DK, SB = "Prowler in the Dark Room", "Bit of the Dark", "Dying Star"
KN, DU, HE = "Knocker in the Wall", "Dust That Coughs", "Lamp-Helmet, Nobody Under It"
HZ, GE, CO = "Liquidator", "Ticking Counter", "Glowing Runoff"
WX, MT, SN_ = "Wax Effigy", "Candle Moth", "Nodding Watchman"
TRASH = {
    SOCK: [(104, 20, (TR, LI, TR, WM)), (90, 46, (LI, TR, WM, LI)), (118, 50, (WM, TR, LI, TR)), (40, 78, (LI, LI, TR, WM)), (134, 108, (TR, WM, LI, WM)), (58, 108, (WM, LI, WM, TR)), (94, 132, (TR, LI, WM, TR, LI))],
    HELM: [(78, 160, (GA, ST, GA, RU)), (64, 114, (ST, GA, RU, GA)), (94, 112, (RU, RU, ST, GA)), (24, 102, (RU, GA, RU, ST)), (132, 102, (ST, ST, GA, RU)), (78, 78, (GA, RU, ST, GA)), (56, 40, (ST, GA, RU, ST, GA))],
    ANCHOR: [(30, 160, (BA, RI, BA, SG)), (30, 114, (RI, BA, SG, BA)), (76, 114, (SG, RI, BA, RI)), (108, 116, (BA, BA, RI, SG)), (138, 116, (RI, SG, RI, BA)), (74, 74, (SG, BA, RI, BA)), (108, 66, (BA, RI, SG, RI, BA))],
    GRAPE: [(28, 150, (FF, FF, VI, FF)), (28, 92, (VI, CK, FF, FF)), (28, 54, (CK, VI, FF, VI)), (72, 62, (CK, CK, FF, VI)), (74, 108, (VI, VI, FF, CK)), (117, 96, (FF, CK, VI, FF)), (117, 58, (CK, VI, CK, FF, VI))],
    MOON: [(26, 152, (ML, DK, ML, SB)), (27, 98, (DK, ML, SB, DK)), (27, 82, (SB, ML, DK, ML)), (74, 128, (DK, DK, ML, SB)), (56, 66, (ML, SB, DK, SB)), (100, 96, (SB, DK, SB, ML)), (76, 40, (ML, DK, SB, ML, DK))],
    PICK: [(28, 158, (DU, HE, DU, KN)), (62, 112, (KN, DU, HE, DU)), (28, 74, (HE, HE, KN, DU)), (98, 124, (KN, KN, DU, HE)), (134, 118, (DU, KN, HE, KN)), (82, 74, (HE, DU, KN, DU)), (132, 54, (KN, HE, HE, DU, KN))],
    FOURTH: [(148, 134, (HZ, CO, HZ, GE)), (132, 88, (CO, HZ, GE, CO)), (142, 40, (GE, HZ, CO, HZ)), (82, 108, (CO, CO, HZ, GE)), (44, 112, (HZ, GE, CO, GE)), (36, 84, (GE, CO, GE, HZ)), (86, 60, (HZ, CO, GE, HZ, CO))],
    VIGIL: [(28, 158, (WX, MT, WX, SN_)), (30, 112, (MT, WX, SN_, MT)), (56, 112, (SN_, WX, MT, WX)), (116, 116, (MT, MT, WX, SN_)), (76, 96, (WX, SN_, MT, SN_)), (96, 72, (SN_, MT, SN_, WX)), (58, 42, (WX, MT, SN_, WX, MT))],
}
SHADES = {SOCK: .14, HELM: .16, ANCHOR: .1, GRAPE: .16, MOON: .1, PICK: .2, FOURTH: .14, VIGIL: .16}
