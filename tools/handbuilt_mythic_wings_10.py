"""
Hand-built: the tenth mythic wings (docs/mythic_design.md, 25 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.
Places, every one of them, and none of them the shape of a thing.

THE SIGNAL LOFT (128x184), The Sundered Bastion: The Keep. The top of the signal tower, which came off with the rest. It's one floor over another, and there's a stair at each end.
    The Ladder Head    The Lamp Room (1 the Signalman)    The Flag Locker    The Watch Bunks    The Message Room (2 every answer)
THE NINTH PIER (176x150), The Sundered Bastion: The Footings. The one pier that nobody cut, and the men who wouldn't cut it. The other eight are stumps.
    The Blown Gallery    The Sappers' Mess (1 the Foreman)    The Forest of Piers    The Prop Yard    The Powder Niche    The Ninth Pier (2 the weight)
THE TENTH HULL (170x160), The Lashings. There are nine ships in the Lashings, and there used to be ten.
    The Cut Ropes    The Drowned Waist (1 the Diver)    The Galley    The Berth Deck    The Great Cabin (2 Tomas Rake)
THE KEEL BAY (184x146), The Admiralty Yards: The Flagship. Right at the bottom of the Rootcutter, where they've laid something that they oughtn't to have. The bay runs the whole length of her, with the keel down the middle.
    The Bilge Lock    The Shaping Floor (1 the Shipwright)    The Keel, end to end (2 the limb)    The Pattern Loft    The Steam Chests
THE BITTER SPRING (176x170), Maraudon: Foulspore Cavern. Where the water went bad, and why. You go up the dry stream to where it starts.
    The Dry Bed    The Carriers' Rest (1 the Water-Carrier)    The Marker Stones    The Bone Shelf    The Bitter Spring (2 what fell in)
THE PRISONERS' DECK (188x112), The Galleon's Weather Deck. Under the captain's cabin, where they've kept him. It's one long low deck with cells off it.
    The Lower Stair    The Surgeon's Table (1 the Surgeon)    The Irons    The Oar Bank    The Old Captain's Cell (2 the captain they took her from)
THE FAR LANDING (180x168), The Emberdeep. Somebody used to run a ferry, and this is where it went. The shore bends right round the end of the lake.
    The Slip    The Ferry House (1 the Ferryman)    The Toll Shelf    The Queue    The Far Landing (2 who's been waiting)
THE CLEAN DEN (168x168), The Rotroot Deeps. There's one den that the rot never got into, and there's a reason for that. It's a ring of round rooms with the fire in the middle.
    The Scrubbed Passage    The Elders' Fire (1 the Den-Mother)    The Honey Store    The Winter Beds    Two empty dens    The Sweet Root (2 the thing that it was nice to)
"""
from tools.cave_kit import lobes, poly, rect, room

LOFT = "The Sundered Bastion: The Signal Loft"
SHIFT = "The Sundered Bastion: The Ninth Pier"
TENTH = "The Lashings: The Tenth Hull"
KEEL = "The Admiralty Yards: The Keel Bay"
WELLHEAD = "Maraudon: The Bitter Spring"
BRIG = "The Galleon's Weather Deck: The Prisoners' Deck"
FERRY = "The Emberdeep: The Far Landing"
DENS = "The Rotroot Deeps: The Clean Den"
FLOORS = (LOFT, SHIFT, TENTH, KEEL, WELLHEAD, BRIG, FERRY, DENS)
OUTSIDE = {
    "The Sundered Bastion: The Keep": ("The Sundered Bastion: The Keep", (95, 27), (95, 32)),
    "The Sundered Bastion: The Footings": ("The Sundered Bastion: The Footings", (91, 22), (91, 27)),
    "The Lashings": ("The Lashings", (93, 5), (93, 10)),
    "The Admiralty Yards: The Flagship": ("The Admiralty Yards: The Flagship", (23, 29), (23, 34)),
    "Maraudon: Foulspore Cavern": ("Maraudon: Foulspore Cavern", (125, 27), (125, 32)),
    "The Galleon's Weather Deck": ("The Captain's Cabin", (24, 10), (24, 15)),
    "The Emberdeep": ("The Emberdeep", (133, 136), (133, 141)),
    "The Rotroot Deeps": ("The Rotroot Deeps", (78, 166), (78, 171)),
}
SLUG = {LOFT: "signalloft", SHIFT: "ninthpier", TENTH: "tenthhull", KEEL: "keelbay", WELLHEAD: "bitterspring", BRIG: "prisonersdeck", FERRY: "farlanding", DENS: "cleanden"}
SIZE = {LOFT: (128, 184), SHIFT: (176, 150), TENTH: (170, 160), KEEL: (184, 146), WELLHEAD: (176, 170), BRIG: (188, 112), FERRY: (180, 168), DENS: (168, 168)}
DOOR = {LOFT: (98, 183), SHIFT: (30, 149), TENTH: (84, 159), KEEL: (24, 145), WELLHEAD: (150, 169), BRIG: (170, 111), FERRY: (24, 167), DENS: (84, 167)}
START = {LOFT: (98, 175), SHIFT: (30, 141), TENTH: (84, 151), KEEL: (24, 137), WELLHEAD: (150, 161), BRIG: (170, 103), FERRY: (24, 159), DENS: (84, 159)}
DESC = {
    LOFT: "It's the top of the signal tower, and it's all one side now. There's a lamp in it as big as a cart, and the shutter's still going, open and shut, open and shut. There are papers on every wall. They're all in the same hand, and they've all got yesterday's date on.",
    SHIFT: "The gallery's been blown in behind you, and it was done on purpose. There's a mess table with nine tin mugs on it. There are props all the way down the passage, and they aren't army issue, they're bed-ends, and doors, and somebody's crutch. They're all bending.",
    TENTH: "It's a ship, and she's lying on the bottom, right underneath the other nine. The water's black, and it's up to your waist, and there's air under the deck above. There are ropes hanging down through the hatch. They've been cut, and it was done with an axe, and it was done from up there.",
    KEEL: "There's a smell of cut wood in here, and it's sweet, and it makes your eyes sting. The keel runs the whole length of the bay, and it's all one timber, and it's as wide as a street. There are iron bands round it every few feet. There's a leaf on it. It's very small, and it's very green.",
    WELLHEAD: "It's the head of the stream, and nothing's growing. It's the only place in the whole of the purple wing where nothing is. There are water skins on the ground, hundreds of them, and they've all been slit. The spring's as clear as glass, and you can see right down to the thing that's lying in it.",
    BRIG: "There's a low deck under the cabin, and you've got to stoop. There are irons down both sides, and they're all full, and nobody's said a word. There's a table with a lamp over it, and there's sand on the floor round the table. At the far end there's a cell with a proper door, and a chair, and a man in it, sitting up very straight.",
    FERRY: "There's a landing stage, and it's cut out of black rock, with a brass ring in it. There's a bell on a post. There's a boat drawn up, and it's stone, and it's been patched. There are people standing in a line that goes all the way back along the wall. They're ash, and they've all got their fare out.",
    DENS: "It smells of honey. There isn't any slime, and there aren't any toadstools, and the floor's been swept. There are beds of clean straw with nobody in them. There's a root at the back, as thick as a house, and it's pale and smooth, and it's humming a tune that your mother used to know.",
}
CS, SK, FE, KW, SN, CL = "caelora/ground/cs_", "sky/ground/", "feralas/ground/fe_", "tallows/ground/kw_", "southern_needles/materials/", "cold_lands/ground/cl_"
DW, PL, UF, NA, WT, MG, FT, DM, CV, SE, AZ = "deadwind/ground/dw_", "plaguelands/ground/pl_", "underforge/ground/uf_", "mulgore/ground/", "worldtree/ground/", "moonglade/ground/mg_", "frontier_town/", "dire_maul/ground/dm_", "caverns/ground/cv_", "sea/ground/", "azshara/ground/az_"
_bare = dict(edge=[], bits=[])


def build(ring, grid, each):
    """The plans; the helpers are the first module's."""
    P = {}
    # ============================================================================================ THE SIGNAL LOFT
    P[LOFT] = dict(
        seed=1001,
        rooms={"The Ladder Head": room(rect(86, 156, 110, 172, 2), "wood", edge=[]), "The Lamp Room": room(rect(18, 122, 110, 144, 3), "stone", edge=[]), "The Flag Locker": room(rect(16, 86, 50, 108, 2), "wood", edge=[("ip_crates", 3), ("ip_trunk", 3)]), "The Watch Bunks": room(rect(78, 86, 112, 108, 2), "wood", edge=[]),
        "The Middle Landing": room(rect(18, 62, 110, 76, 2), "stone", edge=[]), "The Message Room": room(poly((24, 18), (40, 10), (88, 10), (104, 18), (108, 44), (92, 52), (36, 52), (20, 44)), "wood", edge=[("ip_desk", 4)]), "_paper": room(lobes((64, 31, 25, 13)), "paper", **_bare)},
        links=[([(98, 164), (98, 176)], 13, "wood"), ([(98, 162), (98, 138)], 11, "wood"), ([(32, 126), (32, 102)], 9, "wood"), ([(96, 126), (96, 102)], 9, "wood"), ([(32, 92), (32, 70)], 9, "wood"), ([(96, 92), (96, 70)], 9, "wood"), ([(64, 68), (64, 44)], 13, "stone")],
        pools=[], floors={"stone": (CS + "marble_grid", .5), "wood": (CS + "platform_planks", .52), "paper": (CS + "library_wood", .8)}, walls={"wall": (SK + "sk_storm_rock", .32)}, glows=[("stone", (255, 236, 190), 3.0, .14)],
        dressing=[*each(10, ("cs_broken_lens", 64, 30)), *each(4, ("ip_desk", 74, 38)), *each(4, ("ae_orb_lantern", 53, 29)), *each(4, ("ae_orb_lantern", 55, 43)), *each(4, ("ip_desk", 52, 41)), *each(4, ("ip_desk", 71, 43)), *each(4, ("ip_bookcase", 71, 26)), *each(6, ("ae_great_telescope", 85, 128)), *each(6, ("ae_orb_lantern", 103, 128)), *each(6, ("ae_orb_lantern", 84, 136)), *each(6, ("ae_great_telescope", 104, 136)), *each(4, ("cs_lens_telescope", 24, 128), ("ae_orb_lantern", 52, 126), ("ae_orb_lantern", 78, 126), ("md_bed_left", 84, 92), ("md_bed_left", 104, 92), ("md_bed_left", 84, 104), ("ip_desk", 34, 20), ("ip_desk", 94, 20)), *each(3, ("ip_trunk", 22, 92), ("ip_crates", 44, 92))], chests=[(22, 104), (106, 104), (98, 46)],
        bosses=[(94, 132, "Signalman Peder Lunt"), (64, 34, "Every Answer They Never Got")], final="Every Answer They Never Got", bits=[],
    )
    # ============================================================================================ THE NINTH PIER
    P[SHIFT] = dict(
        seed=1011,
        rooms={"The Blown Gallery": room(lobes((30, 134, 12, 9)), "rubble", edge=[("sn_stone_pile", 3)]), "The Sappers' Mess": room(rect(16, 96, 58, 120, 2), "stone", edge=[]), "The Forest of Piers": room(rect(50, 26, 160, 92, 3), "rubble", edge=[("sn_stone_pile", 4)]), "The Prop Yard": room(rect(14, 30, 44, 60, 2), "stone", edge=[("sn_plank_stack", 3)]), "The Powder Niche": room(rect(118, 106, 150, 130, 2), "stone", edge=[("ip_barrel_stack", 3)]),
        "The Ninth Pier": room(rect(106, 28, 146, 60, 2), "pier", **_bare)},
        links=[([(30, 134), (30, 144)], 13, "rubble"), ([(30, 130), (32, 114)], 11, "stone"), ([(54, 104), (68, 98), (74, 86)], 13, "rubble"), ([(40, 46), (56, 48)], 11, "stone"), ([(134, 110), (134, 88)], 11, "rubble")],
        pools=[], floors={"rubble": (DW + "black_rock", 1.0), "stone": (CS + "marble_grid", .44), "pier": (SK + "sk_ancient_slabs", .66)}, walls={"wall": (SK + "sk_storm_rock", .28)}, glows=[("pier", (200, 220, 255), 3.0, .14)],
        dressing=[*each(17, ("ae_first_colossus", 126, 40)), *each(6, ("sm_stone_column", 136, 42)), *each(6, ("sm_stone_column", 118, 36)), *each(6, ("sm_stone_column", 121, 54)), *each(6, ("sn_plank_stack", 136, 38)), *each(6, ("sn_plank_stack", 138, 48)), *each(6, ("sn_plank_stack", 115, 49)), *each(6, ("cs_crystal_lantern", 131, 52)), *each(6, ("cs_crystal_lantern", 113, 41)), *each(4, ("sn_plank_stack", 25, 104)), *each(4, ("cs_crystal_lantern", 43, 104)), *each(4, ("cs_crystal_lantern", 24, 112)), *each(4, ("sn_plank_stack", 44, 112)), *each(4, ("ip_map_table", 40, 102), ("ip_bench", 24, 114), ("ip_bench", 50, 114), ("ip_barrel_stack", 126, 112), ("sn_plank_stack", 22, 38)), *each(7, *[("sm_stone_column", x, y) for x, y in ((66, 38), (66, 78), (88, 38), (88, 60), (88, 80), (110, 80), (134, 80), (152, 64), (112, 34), (140, 34))]), *each(3, ("cs_crystal_lantern", 78, 100), ("cs_crystal_lantern", 100, 50))], chests=[(22, 102), (144, 124), (152, 34)],
        bosses=[(34, 108, "Foreman Idris Cole, Nine Short"), (126, 44, "The Weight of the Wall")], final="The Weight of the Wall", bits=[],
    )
    # ============================================================================================ THE TENTH HULL
    P[TENTH] = dict(
        seed=1021,
        rooms={"The Cut Ropes": room(lobes((84, 142, 14, 10)), "deck", edge=[("sn_rope_coil", 3)]), "The Drowned Waist": room(poly((52, 94), (116, 94), (126, 106), (114, 120), (54, 120), (42, 106)), "deck", edge=[("stv_barrel_stack", 4)]), "The Galley": room(rect(14, 64, 40, 92, 2), "deck", edge=[("stv_barrel_stack", 3)]), "The Berth Deck": room(rect(130, 62, 156, 92, 2), "deck", edge=[]),
        "The Great Cabin": room(poly((56, 24), (72, 14), (98, 14), (114, 24), (118, 52), (102, 62), (68, 62), (52, 52)), "deck", edge=[]), "_water": room(lobes((85, 38, 20, 14)), "deep", **_bare)},
        links=[([(84, 144), (84, 154)], 13, "deck"), ([(84, 142), (84, 114)], 13, "deep"), ([(50, 102), (38, 94), (28, 86)], 9, "deck"), ([(118, 102), (132, 94), (142, 86)], 9, "deck"), ([(26, 68), (36, 50), (58, 42)], 9, "deck"), ([(144, 66), (134, 50), (112, 42)], 9, "deck"), ([(84, 98), (84, 56)], 11, "deep")],
        pools=[], floors={"deck": (WT + "wt_heartwood_floor", .4), "deep": (FE + "sea_deep", .66)}, walls={"wall": (FE + "sea_deep", .22)}, glows=[("deep", (110, 190, 220), 3.0, .14)],
        dressing=[*each(9, ("dc_giant_clam", 85, 34)), *each(4, ("stv_barrel_stack", 92, 33)), *each(4, ("ip_trunk", 91, 46)), *each(4, ("stv_barrel_stack", 79, 32)), *each(4, ("stv_anchor", 75, 36)), *each(4, ("ip_trunk", 79, 49)), *each(4, ("stv_anchor", 76, 44)), *each(4, ("stv_barrel_stack", 98, 35)), *each(4, ("ip_trunk", 98, 44)), *each(6, ("bs_ships_bell", 75, 104)), *each(6, ("stv_cargo_net", 93, 104)), *each(6, ("stv_cargo_net", 74, 112)), *each(6, ("bs_ships_bell", 94, 112)), *each(4, ("stv_anchor", 60, 112), ("stv_ships_bell", 106, 100), ("md_bed_left", 136, 68), ("md_bed_left", 148, 68), ("md_bed_left", 136, 84), ("ip_map_table", 86, 26), ("ip_chair", 100, 28)), *each(3, ("stv_buoy", 72, 146), ("sn_rope_coil", 96, 146), ("stv_cargo_net", 22, 70))], chests=[(20, 86), (150, 86), (62, 54)],
        bosses=[(84, 108, "The Diver They Didn't Pull Up"), (85, 38, "Tomas Rake, Cut Loose")], final="Tomas Rake, Cut Loose", bits=[],
    )
    # ============================================================================================ THE KEEL BAY
    P[KEEL] = dict(
        seed=1031,
        rooms={"The Bilge Lock": room(rect(12, 124, 36, 138, 2), "iron", edge=[]), "The Shaping Floor": room(rect(12, 92, 68, 116, 2), "wood", edge=[("sn_plank_stack", 4)]), "The Keel": room(poly((38, 50), (60, 44), (158, 40), (174, 54), (174, 74), (158, 86), (60, 82), (38, 74)), "iron", edge=[]), "_keel": room(poly((46, 60), (150, 56), (168, 64), (150, 70), (46, 66)), "limb", **_bare),
        "The Pattern Loft": room(rect(46, 14, 88, 34, 2), "wood", edge=[("ip_desk", 3)]), "The Steam Chests": room(rect(116, 100, 158, 124, 2), "iron", edge=[("uc_pipe_cluster", 4)])},
        links=[([(24, 130), (24, 140)], 13, "iron"), ([(24, 128), (28, 110)], 11, "iron"), ([(56, 98), (62, 78)], 13, "iron"), ([(66, 28), (68, 50)], 11, "wood"), ([(136, 106), (134, 80)], 13, "iron")],
        pools=[], floors={"iron": (SK + "ab_iron_plates", .6), "wood": (CS + "platform_planks", .56), "limb": (WT + "wt_heartwood_floor", .9)}, walls={"wall": (SK + "ab_iron_plates", .24)}, glows=[("limb", (190, 240, 160), 4.0, .2)],
        dressing=[*each(15, ("large_canopy_tree", 142, 62)), *each(4, ("ab_chain_coil", 151, 70)), *each(4, ("cv_giant_fern", 149, 75)), *each(4, ("ab_chain_coil", 134, 58)), *each(4, ("mg_flower_hedge", 129, 63)), *each(4, ("ab_chain_coil", 152, 65)), *each(4, ("mg_flower_hedge", 152, 58)), *each(4, ("cv_giant_fern", 135, 77)), *each(4, ("cv_giant_fern", 132, 72)), *each(4, ("ip_carpenter_bench", 21, 100)), *each(4, ("sn_plank_stack", 39, 100)), *each(4, ("sn_plank_stack", 20, 108)), *each(4, ("ip_carpenter_bench", 40, 108)), *each(4, ("ip_carpenter_bench", 24, 98), ("ip_carpenter_bench", 48, 98), ("cs_valve_wheel", 122, 106), ("ip_desk", 54, 20), *[("ab_chain_coil", x, y) for x in (76, 100, 124, 148) for y in (50, 78)]), *each(5, ("sk_giant_gear", 148, 114))], chests=[(62, 110), (152, 106), (166, 72)],
        bosses=[(30, 104, "Master Shipwright Tobias Anvil"), (142, 66, "The Limb They Laid Her On")], final="The Limb They Laid Her On", bits=[],
    )
    # ============================================================================================ THE BITTER SPRING
    P[WELLHEAD] = dict(
        seed=1041,
        rooms={"The Dry Bed": room(lobes((150, 152, 11, 9)), "gravel", edge=[]), "The Carriers' Rest": room(lobes((136, 120, 22, 14)), "gravel", edge=[("sn_rib_bones", 4)]), "The Marker Stones": room(lobes((72, 120, 17, 13)), "gravel", edge=[("sn_cairn", 3)]), "The Bone Shelf": room(lobes((112, 74, 19, 12)), "bone", edge=[("sn_rib_bones", 3)]),
        "The Bitter Spring": room(lobes((42, 42, 30, 25), (62, 52, 14, 12)), "gravel", edge=[("ud_crystal_violet", 4)]), "_wet": room(lobes((40, 40, 18, 13)), "wet", **_bare)},
        links=[([(150, 152), (150, 164)], 11, "gravel"), ([(148, 148), (142, 130)], 11, "gravel"), ([(118, 124), (104, 136), (86, 126)], 13, "gravel"), ([(68, 110), (58, 98), (72, 86), (96, 80)], 13, "gravel"), ([(104, 68), (96, 56), (82, 54), (68, 54)], 13, "gravel")],
        pools=[(40, 32, 8, 6, 0)], water=(FE + "river_shallow", 1.0, FE + "river_deep", .8), solid_pools=0.8,
        floors={"gravel": (FE + "river_gravel", .62), "bone": (PL + "bone_dirt", .7), "wet": (CS + "violet_flagstones", .6)}, walls={"wall": (DW + "rock_wall", .28)}, glows=[("wet", (210, 150, 255), 4.0, .22)],
        dressing=[*each(12, ("void_crystal_formation", 40, 36)), *each(6, ("ud_crystal_violet", 50, 44)), *each(6, ("gz_lattice_obelisk", 34, 48)), *each(6, ("dw_bone_heap", 29, 46)), *each(6, ("ud_crystal_violet", 48, 48)), *each(6, ("ud_crystal_violet", 51, 39)), *each(6, ("gz_lattice_obelisk", 27, 39)), *each(4, ("sn_kodo_skull", 131, 118)), *each(4, ("sn_water_trough", 149, 118)), *each(4, ("sn_water_trough", 130, 126)), *each(4, ("sn_kodo_skull", 150, 126)), *each(4, ("sn_water_trough", 128, 112), ("sn_kodo_skull", 146, 126), ("sn_cairn", 64, 116), ("sn_cairn", 80, 126)), *each(6, ("ashx_demon_ribcage", 118, 68))], chests=[(148, 112), (62, 126), (24, 54)],
        bosses=[(140, 122, "Khur, Who Carried the Water"), (40, 40, "What Fell In the Spring")], final="What Fell In the Spring", bits=[],
    )
    # ============================================================================================ THE PRISONERS' DECK
    P[BRIG] = dict(
        seed=1051,
        rooms={"The Lower Stair": room(rect(158, 84, 182, 100, 2), "deck", edge=[]), "The Surgeon's Table": room(rect(138, 42, 176, 72, 2), "deck", edge=[]), "The Irons": room(rect(60, 46, 136, 68, 1), "deck", edge=[]), **{f"_c{i}": room(rect(x, 66, x + 13, 84, 1), "deck", **_bare) for i, x in enumerate((64, 82, 100, 118))}, **{f"_d{i}": room(rect(x, 30, x + 13, 48, 1), "deck", **_bare) for i, x in enumerate((64, 82, 100, 118))}, "The Oar Bank": room(rect(94, 90, 146, 106, 2), "deck", edge=[("ip_bench", 3)]),
        "The Old Captain's Cell": room(rect(12, 32, 54, 78, 3), "deck", edge=[]), "_rug": room(rect(22, 42, 44, 66, 2), "rug", **_bare)},
        links=[([(170, 92), (170, 106)], 13, "deck"), ([(168, 88), (162, 66)], 11, "deck"), ([(142, 56), (128, 56)], 13, "deck"), ([(162, 94), (142, 98)], 9, "deck"), ([(64, 56), (48, 56)], 9, "deck")],
        pools=[], floors={"deck": (CS + "platform_planks", .42), "rug": (PL + "cathedral_runner", .5)}, walls={"wall": (DW + "rock_wall", .26)}, glows=[("rug", (255, 210, 150), 2.4, .12)],
        dressing=[*each(9, ("ae_bridge_window", 32, 50)), *each(4, ("ip_candelabra", 21, 58)), *each(4, ("ip_trunk", 37, 63)), *each(4, ("ip_trunk", 18, 51)), *each(4, ("ip_bookcase", 27, 64)), *each(4, ("ip_candelabra", 42, 49)), *each(4, ("ip_bookcase", 41, 60)), *each(4, ("ip_candelabra", 23, 47)), *each(5, ("stv_dock_lantern", 134, 53)), *each(5, ("ip_wardrobe", 152, 53)), *each(5, ("ip_wardrobe", 133, 61)), *each(5, ("stv_dock_lantern", 153, 61)), *each(4, ("ip_map_table", 162, 50), ("ip_wardrobe", 144, 48), ("stv_dock_lantern", 154, 48), ("ip_chair", 32, 40), ("ip_desk", 46, 38), ("md_bed_left", 20, 40), *[("ab_chain_coil", x, 78) for x in (70, 88, 106, 124)]), *each(3, ("stv_barrel_stack", 170, 48), ("ip_bench", 104, 96), ("ip_bench", 118, 96), ("ip_bench", 132, 96))], chests=[(70, 82), (100, 102), (20, 72)],
        bosses=[(143, 57, "Doctor Emmeline Voight, Below"), (32, 54, "Captain Matthias Oram, Nineteen Years")], final="Captain Matthias Oram, Nineteen Years", bits=[],
    )
    # ============================================================================================ THE FAR LANDING
    P[FERRY] = dict(
        seed=1061,
        rooms={"The Slip": room(lobes((24, 150, 13, 10)), "rock", edge=[]), "The Ferry House": room(rect(14, 106, 52, 132, 2), "rock", edge=[]), "The Toll Shelf": room(lobes((56, 40, 17, 13)), "rock", edge=[("dw_bone_heap", 4)]), "The Queue": room(lobes((102, 130, 26, 13)), "ash", edge=[]),
        "The Far Landing": room(poly((112, 30), (134, 18), (164, 26), (170, 52), (156, 72), (122, 70), (108, 52)), "rock", edge=[]), "_hot": room(lobes((144, 46, 18, 14)), "hot", **_bare), "The Shore": room(lobes((84, 86, 42, 37)), "ash", **_bare)},
        links=[([(24, 150), (24, 162)], 11, "rock"), ([(24, 146), (30, 126)], 11, "rock"), ([(34, 110), (34, 78), (48, 50)], 11, "rock"), ([(70, 38), (92, 38), (114, 44)], 11, "rock"), ([(48, 124), (66, 132), (80, 132)], 11, "rock"), ([(124, 126), (142, 112), (146, 90), (142, 66)], 11, "ash")],
        pools=[(84, 86, 32, 27, 0)], water=(UF + "molten_crust", 1.0, UF + "hot_iron", .9), solid_pools=True,
        floors={"rock": (DW + "black_rock", 1.05), "ash": (DW + "black_rock", .7), "hot": (UF + "molten_crust", .5)}, walls={"wall": (DW + "rock_wall", .28)}, glows=[("hot", (255, 130, 60), 6.0, .32), ("pool", (255, 130, 60), 6.0, .3)],
        dressing=[*each(17, ("sg_blackrock_gate", 144, 42)), *each(6, ("orc_brazier", 132, 53)), *each(6, ("rf_obsidian_spikes", 152, 56)), *each(6, ("rf_obsidian_spikes", 154, 45)), *each(6, ("cv_burn_statue", 132, 44)), *each(6, ("cv_burn_statue", 134, 41)), *each(6, ("cv_burn_statue", 155, 52)), *each(6, ("orc_brazier", 152, 41)), *each(7, ("stv_wreck_hull", 21, 118)), *each(7, ("ip_bench", 39, 118)), *each(7, ("ip_bench", 20, 126)), *each(7, ("stv_wreck_hull", 40, 126)), *each(4, ("ip_map_table", 34, 112), ("ip_bench", 22, 126), ("stv_ships_bell", 36, 142), ("stv_anchor", 118, 36), ("orc_brazier", 158, 30), ("orc_brazier", 122, 64)), *each(4, *[("ip_statue", x, 128) for x in (88, 98, 108, 118)])], chests=[(46, 126), (112, 138), (46, 34)],
        bosses=[(30, 122, "The Ferryman of the Lake"), (144, 46, "Who the Boat Was For")], final="Who the Boat Was For", bits=[],
    )
    # ============================================================================================ THE CLEAN DEN
    P[DENS] = dict(
        seed=1071,
        rooms={"The Scrubbed Passage": room(lobes((84, 150, 11, 8)), "loam", edge=[]), "The Elders' Fire": room(lobes((84, 90, 24, 20)), "loam", edge=[]), "The Honey Store": room(lobes((34, 120, 15, 12)), "loam", edge=[("ip_barrel_stack", 3)]), "The Swept Den": room(lobes((136, 120, 14, 12)), "straw", edge=[]), "The Quiet Den": room(lobes((26, 68, 13, 13)), "straw", edge=[]), "The Winter Beds": room(lobes((142, 70, 15, 15)), "straw", edge=[]),
        "The Sweet Root": room(lobes((84, 32, 34, 20)), "loam", edge=[("mg_flower_hedge", 4)]), "_root": room(lobes((84, 30, 19, 11)), "root", **_bare)},
        links=[([(84, 150), (84, 162)], 11, "loam"), ([(84, 146), (84, 106)], 11, "loam"), ([(66, 100), (46, 112)], 9, "loam"), ([(102, 100), (124, 112)], 9, "loam"), ([(62, 84), (38, 72)], 9, "loam"), ([(106, 84), (130, 74)], 9, "loam"), ([(84, 74), (84, 46)], 11, "loam")],
        pools=[], floors={"loam": (FE + "loam_roots", .74), "straw": (NA + "mu_den_straw", .9), "root": (WT + "wt_root_bark", 1.0)}, walls={"wall": (WT + "wt_root_bark", .3)}, glows=[("root", (255, 230, 160), 4.0, .22)],
        dressing=[*each(15, ("st_redwood_hollow", 84, 30)), *each(5, ("cv_giant_flower", 73, 38)), *each(5, ("mg_flower_hedge", 72, 33)), *each(5, ("ip_barrel_stack", 93, 40)), *each(5, ("mg_flower_hedge", 77, 28)), *each(5, ("mg_flower_hedge", 96, 31)), *each(5, ("ip_barrel_stack", 92, 44)), *each(6, ("dh_camp_hearth", 75, 96)), *each(6, ("sn_drying_rack", 93, 96)), *each(6, ("sn_drying_rack", 74, 104)), *each(6, ("dh_camp_hearth", 94, 104)), *each(4, ("sn_cook_fire", 84, 88), ("sn_drying_rack", 68, 82), ("ip_barrel_stack", 28, 116), ("mg_owl_stump", 100, 82)), *each(5, ("fe_nurse_log", 60, 28), ("fe_nurse_log", 110, 26)), *each(3, ("mg_flower_hedge", 142, 60), ("mg_flower_hedge", 136, 126))], chests=[(26, 126), (150, 74), (56, 38)],
        bosses=[(84, 100, "Den-Mother Ursha, Sweeping Up"), (84, 34, "The Root That Was Kind to Her")], final="The Root That Was Kind to Her", bits=[],
    )
    return P


T0A, T0B, T0C = "Night Watch, Off the Roster", "Runner With Nowhere to Run", "Paper Gull"
T1A, T1B, T1C = "Sapper Who Put Down His Pick", "Creak in the Roof", "Dust That Won't Settle"
T2A, T2B, T2C = "Tenth Hull Deckhand", "Mudfish in a Coat", "Drowned Topman"
T3A, T3B, T3C = "Keel-Gang Shipwright", "Green Shoot Through the Plates", "Bolt-Tightener"
T4A, T4B, T4C = "Thirst-Mad Centaur", "Clear Water, Walking", "Vulture That Won't Land"
T5A, T5B, T5C = "Pressed Hand, Chained", "Surgeon's Mate", "Ship's Rat, Well Fed"
T6A, T6B, T6C = "Passenger, All Ash", "Wave Off the Lake", "Dark Iron Toll-Man"
T7A, T7B, T7C = "Furbolg Who Doesn't Want to Leave", "Honeybee, Wrong Color", "Nice Clean Root"
TRASH = {
    LOFT: [(98, 164, (T0A, T0B, T0A, T0C)), (40, 134, (T0B, T0A, T0C, T0B)), (28, 98, (T0C, T0A, T0B, T0A)), (98, 96, (T0B, T0B, T0A, T0C)), (64, 69, (T0A, T0C, T0B, T0C)), (88, 69, (T0C, T0B, T0C, T0A)), (48, 40, (T0A, T0B, T0C, T0A, T0B))],
    SHIFT: [(30, 134, (T1A, T1B, T1A, T1C)), (52, 102, (T1B, T1A, T1C, T1B)), (80, 84, (T1C, T1A, T1B, T1A)), (34, 44, (T1B, T1B, T1A, T1C)), (66, 64, (T1A, T1C, T1B, T1C)), (104, 84, (T1C, T1B, T1C, T1A)), (146, 72, (T1A, T1B, T1C, T1A, T1B))],
    TENTH: [(84, 144, (T2A, T2B, T2A, T2C)), (62, 106, (T2B, T2A, T2C, T2B)), (108, 108, (T2C, T2A, T2B, T2A)), (26, 76, (T2B, T2B, T2A, T2C)), (144, 76, (T2A, T2C, T2B, T2C)), (84, 76, (T2C, T2B, T2C, T2A)), (66, 34, (T2A, T2B, T2C, T2A, T2B))],
    KEEL: [(24, 130, (T3A, T3B, T3A, T3C)), (50, 104, (T3B, T3A, T3C, T3B)), (84, 66, (T3C, T3A, T3B, T3A)), (66, 30, (T3B, T3B, T3A, T3C)), (136, 112, (T3A, T3C, T3B, T3C)), (112, 72, (T3C, T3B, T3C, T3A)), (158, 58, (T3A, T3B, T3C, T3A, T3B))],
    WELLHEAD: [(150, 152, (T4A, T4B, T4A, T4C)), (128, 118, (T4B, T4A, T4C, T4B)), (100, 134, (T4C, T4A, T4B, T4A)), (70, 112, (T4B, T4B, T4A, T4C)), (106, 76, (T4A, T4C, T4B, T4C)), (62, 98, (T4C, T4B, T4C, T4A)), (56, 46, (T4A, T4B, T4C, T4A, T4B))],
    BRIG: [(168, 92, (T5A, T5B, T5A, T5C)), (132, 54, (T5B, T5A, T5C, T5B)), (112, 62, (T5C, T5A, T5B, T5A)), (90, 54, (T5B, T5B, T5A, T5C)), (120, 98, (T5A, T5C, T5B, T5C)), (72, 60, (T5C, T5B, T5C, T5A)), (46, 42, (T5A, T5B, T5C, T5A, T5B))],
    FERRY: [(24, 150, (T6A, T6B, T6A, T6C)), (42, 114, (T6B, T6A, T6C, T6B)), (38, 70, (T6C, T6A, T6B, T6A)), (62, 40, (T6B, T6B, T6A, T6C)), (84, 134, (T6A, T6C, T6B, T6C)), (118, 122, (T6C, T6B, T6C, T6A)), (128, 56, (T6A, T6B, T6C, T6A, T6B))],
    DENS: [(84, 150, (T7A, T7B, T7A, T7C)), (70, 86, (T7B, T7A, T7C, T7B)), (34, 118, (T7C, T7A, T7B, T7A)), (134, 118, (T7B, T7B, T7A, T7C)), (28, 70, (T7A, T7C, T7B, T7C)), (138, 72, (T7C, T7B, T7C, T7A)), (98, 42, (T7A, T7B, T7C, T7A, T7B))],
}
SHADES = {LOFT: 0.1, SHIFT: 0.18, TENTH: 0.18, KEEL: 0.12, WELLHEAD: 0.16, BRIG: 0.16, FERRY: 0.14, DENS: 0.14}
