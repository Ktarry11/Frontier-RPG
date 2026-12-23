"""
Hand-built: the sea's five dungeons, heroic only at item level 69 (world/heroic.HEROIC_ONLY). One floor each, seven or
eight bosses, off the sea's own maps. Nothing here is a WoW dungeon.

Kyle, 9 Dec 2026: "Two dungeons, heroic only" (the Coral Throne and the Drowned Lantern), "Item level 69, no set";
10 Dec 2026: "Let's aim for 5 unique Dungeons each with 7+ bosses (or more) so we get variety of loot for all
classes/spec". Rebuilt 22 Dec 2026 on tools/cave_kit.py (Kyle: "make them more unique or beautiful etc. Make them memorable when possible",
"keep in mind movement when possible"): they were round rooms on strings, and each is a place now. Same rooms, bosses, fights and loot.

THE DROWNED FLEET (200x150), shallows: in from the Outer Reef's Brass Graveyard. Eight ships lying across each other, and planks between them:
    the Grave Gate -> the Bosun's Deck (west) and the Bow Garden (east) -> the Gun Deck, a man-of-war (Old Grindtooth) -> the Salvage Yard, the
    Drowned Chapel and the Whalers' Hold -> the Counting Room -> the Admiral's Cabin. Somebody's scratching a tally up on every deck, and there's a
    new one started by the way in.
THE TIDE-SPIRE (180x170), kelp: in from the Holdfasts' Tide-Spire Outpost. A ring of halls round the old spire, with the kelp grown up between:
    the Root Gate -> the Barracks Ring (Nethiss) -> the Brood Pools (Hisska) -> the Holdfast Hall (the Colossus) -> the Singing Gallery (Lyssara) ->
    the Net Loft (Vashaal) -> the Spire Heart (the Column-Warden, in the middle) -> the Queen's Hand's Audience (Iskarra). The naga have built a
    barricade round the middle of their own outpost, and the spikes are pointing in.
THE CORAL THRONE (170x190), coral: in from the Brine Marches' Throne Door. A processional: the Gate Hall (Zhaal) -> the Avenue of Coral with its
    courts either side, the Eel Pits (Ssorvek), the Song Court (Nyssa), the Executioner's Yard and the Pearl Library (Ilvaree) -> the Older City
    (the First Sentinel) -> the Prince's Court (Thalassar) -> the Throne Room (Sythara). The prince has a throne in the room before hers, and it's
    the same as hers, only littler.
THE BLACK CHIMNEYS (200x160), abyss: in from the Glow Plains' Vent Fields. Plates of crust with vent-fire in the cracks: the Smoke Door -> the
    Brood Vents (Chimney-Mother) -> the Smoker Stacks (Smoulderheart) -> the Lost Camp (Sefa Tuilagi) -> the Gulper's Drop and the Drift (the Long
    Chain) -> the Glass Field (the Deepglass Warden) -> the Kettle (Kettleheart). The expedition's air pump's still going, and the line off it runs
    over the edge and into the fire.
THE DROWNED LANTERN (190x190), abyss: in from the Lantern Floor's sealed door. A round city, street inside street: the Sealed Door (the
    Door-Warden) -> the Lamp Streets and the Archive Ring, round the outside (the Lamplighter, the Chorister, the Archivist), or straight over the
    canal to the Inner Ring (the Keeper Who Stayed, the Thrall-Mother) -> the Council Steps (the Elder of the Unlit Light) -> the Lantern Well (the
    First Lantern). The lamplighter's still on his round: every lamp behind him's lit and every one in front of him's dark.

Every boss but the last can be walked past (Kyle: "if people want to skip bosses they can"). Each has a fast exit past its
last boss. HARD CONTRACTS (world/portal_manager.py): each DOOR <-> its sea map's door, each FAST_EXIT -> the same map.
"""
import math
import random

from tools.cave_kit import CaveKit, lobes, poly, rect, room

FLEET, SPIRE, THRONE, CHIMNEYS, LANTERN = ("The Drowned Fleet", "The Tide-Spire", "The Coral Throne",
                                           "The Black Chimneys", "The Drowned Lantern")
FLOORS = (FLEET, SPIRE, THRONE, CHIMNEYS, LANTERN)
#: the sea map each one opens off, its door there, and where you come back out
OUTSIDE = {FLEET: ("The Outer Reef", (24, 100), (24, 97)),
           SPIRE: ("The Holdfasts", (126, 34), (126, 31)),
           THRONE: ("The Brine Marches", (80, 116), (80, 112)),
           CHIMNEYS: ("The Glow Plains", (158, 22), (158, 19)),
           LANTERN: ("The Lantern Trench", (70, 148), (70, 145))}
TIER = {FLEET: "shallows", SPIRE: "kelp", THRONE: "coral", CHIMNEYS: "abyss", LANTERN: "abyss"}
SLUG = {FLEET: "drowned_fleet", SPIRE: "tide_spire", THRONE: "coral_throne", CHIMNEYS: "black_chimneys",
        LANTERN: "drowned_lantern"}
BAKED = {f: f"assets/tiles/sea/baked_{SLUG[f]}" for f in FLOORS}
DESC = {
    FLEET: "Hulls from every sea there ever was, piled on one reef and rotting into each other. Something in the holds "
           "keeps count, and the drowned crews still keep their stations.",
    SPIRE: "The naga's outpost in a ruin far older than they are: a ring of halls round a spire of pale stone carved in "
           "spirals nobody living can read. The kelp's grown in through every window.",
    THRONE: "Sythara's palace, grown from living coral over a city that was here before the Court. The avenue's lined "
            "with her courts, and the throne room sits on top of the old city's heart.",
    CHIMNEYS: "A field of black smokers on the deep floor, roofed over by their own mineral. The water's hot enough to "
              "cook in, and the things that live here like it that way.",
    LANTERN: "The Oaren's sealed city, shut from the inside a very long time ago. The light-posts still stand in the "
             "streets, and none of them shine the way they should.",
}

G, SK, CS = "sea/ground/", "sky/ground/", "caves/seamless/"
DOOR = {FLEET: (100, 149), SPIRE: (90, 169), THRONE: (85, 189), CHIMNEYS: (20, 159), LANTERN: (95, 189)}
START = {FLEET: (100, 142), SPIRE: (90, 163), THRONE: (85, 183), CHIMNEYS: (20, 152), LANTERN: (95, 183)}
FAST_EXIT = {FLEET: (186, 8), SPIRE: (174, 152), THRONE: (85, 2), CHIMNEYS: (186, 8), LANTERN: (95, 62)}


# ------------------------------------------------------------------------------------------------ ships
#: name: (middle, length, beam, heading in degrees, 0 is east): the bow's at the front
SHIPS = {"The Bosun's Deck": (48, 118, 64, 24, 172), "The Bow Garden": (152, 118, 64, 24, 8), "The Gun Deck": (100, 86, 150, 26, 0), "The Salvage Yard": (34, 48, 42, 26, -100), "The Drowned Chapel": (100, 49, 42, 22, -90),
         "The Whalers' Hold": (170, 50, 40, 24, -80), "The Counting Room": (70, 14, 54, 20, 0), "The Admiral's Cabin": (146, 14, 70, 23, 180)}

#: no two from the same yard
_TIMBER = {"The Admiral's Cabin": "carpet", "The Bow Garden": "pale", "The Whalers' Hold": "torn", "The Salvage Yard": "grate", "The Drowned Chapel": "pale", "The Bosun's Deck": "torn"}


def _at(ship, along, across, down=0):
    """A spot on a ship: along from stern (-1) to bow (1), across from port (-1) to starboard (1)."""
    cx, cy, n, beam, deg = SHIPS[ship]
    a, u, v = math.radians(deg), along * n / 2, across * beam / 2
    return (round(cx + u * math.cos(a) - v * math.sin(a)), round(cy + u * math.sin(a) + v * math.cos(a) + down))


def _hull(ship, grow=0.0, down=0):
    k, b = 1 + grow / 20, 1 + grow / 10
    return poly(*[_at(ship, x * k, y * b, down) for x, y in ((-1, -.74), (-.86, -1), (.36, -1), (.72, -.66), (1, 0), (.72, .66), (.36, 1), (-.86, 1), (-1, .74))])


def _deck(ship, *things):
    """What's on a deck: (thing, along, across, height)"""
    return [(n, *_at(ship, u, v), h, "core") for n, u, v, h in things]


_fleet = _deck("The Bosun's Deck", ("stv_broken_mast", -.3, .1, 7), ("bs_rope_coil", .1, -.7, 3), ("bs_ships_bell", -.75, -.5, 4), ("bs_cargo_net", -.6, .6, 3), ("bs_water_barrel", -.1, .7, 3), ("stv_anchor", .6, .1, 4), ("bs_lamp_post", .3, .6, 4), ("na_tally_wall", -.45, -.65, 4)) + \
    _deck("The Bow Garden", ("ab_figurehead", .76, 0, 6), ("sea_table_coral", .3, -.6, 4), ("sea_anemone_bed", .1, .6, 3), ("stv_coral_outcrop", -.1, -.6, 4), ("stv_brain_coral", -.35, .6, 4), ("sea_sea_fan", -.55, -.6, 5), ("sea_tube_sponges", .5, .4, 3), ("stv_broken_mast", -.2, .05, 7), ("na_tally_wall", -.75, .45, 4)) + \
    _deck("The Gun Deck", *[("bs_cannon_deck", u, v, 3) for u in (-.75, -.55, -.35, .15, .3) for v in (-.7, .72)], ("stv_broken_mast", -.45, 0, 9), ("stv_broken_mast", .35, 0, 9), ("bs_powder_barrels", -.65, .1, 3), ("bs_powder_barrels", .15, -.1, 3), ("bs_lamp_post", -.25, -.7, 5), ("bs_lamp_post", .02, .72, 5), ("bs_bloodsail_flag", -.92, 0, 4), ("na_tally_wall", -.84, -.45, 4)) + \
    _deck("The Salvage Yard", ("pw_brass_heap", -.4, -.5, 5), ("kf_air_pump", -.1, .6, 5), ("pw_brass_heap", .3, .4, 4), ("stv_scrap_heap", -.7, .4, 4), ("pw_dive_buoy", .6, 0, 4), ("stv_dock_crane", .1, -.6, 6), ("na_tally_wall", -.75, -.35, 4)) + \
    _deck("The Drowned Chapel", ("sm_altar", .55, 0, 4), ("sm_glass_window", .78, 0, 5), *[("sm_pew", u, v, 3) for u in (-.45, -.1, .2) for v in (-.6, .6)], ("bs_candelabra", .5, -.45, 4), ("bs_candelabra", .5, .45, 4), ("na_tally_wall", -.75, .5, 4)) + \
    _deck("The Whalers' Hold", ("stv_bone_arch", .15, 0, 7), ("stv_fish_bones", -.4, .5, 3), ("bs_barrel_cluster", -.6, -.5, 4), ("stv_cookfire_orc", -.2, -.55, 3), ("pw_drying_net", .5, .4, 4), ("ps_bone_heap_snow", .5, -.4, 3), ("na_tally_wall", -.75, .5, 4)) + \
    _deck("The Counting Room", ("bs_captains_desk", -.5, -.3, 4), *[("na_tally_wall", u, -.8, 5) for u in (-.75, -.35, -.05, .25)], ("bs_candelabra", -.65, .3, 4), ("bs_treasure_open", .1, .55, 3), ("bs_loot_crate", -.2, .6, 3), ("bs_bookshelf", .5, -.4, 4)) + \
    _deck("The Admiral's Cabin", ("bs_captains_bunk", -.75, .4, 5), ("bs_chart_table", -.1, -.45, 4), ("bs_globe_stand", -.35, -.6, 4), ("bs_armchair", -.55, -.4, 3), ("bs_sword_plaque", -.6, .7, 3), ("bs_wine_rack", -.3, .7, 4), ("bs_candelabra", .05, .6, 4), ("bs_candelabra", .3, -.55, 4), ("bs_sea_chest", -.85, -.2, 3), ("stv_broken_mast", .45, 0, 8))


# ------------------------------------------------------------------------------------------------ rings
def _oct(cx, cy, rx, ry):
    return poly(*[(round(cx + rx * math.cos(math.radians(22.5 + 45 * i)) / math.cos(math.radians(22.5))), round(cy + ry * math.sin(math.radians(22.5 + 45 * i)) / math.cos(math.radians(22.5)))) for i in range(8)])


def _round(cx, cy, rx, ry, *degs):
    return [(round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d)))) for d in degs]


#: south, then west, the way he's walking: lit up to where he's got to
_lamps = [("dc_oaren_lightpost" if 95 < d < 178 else "ab_dark_lightpost", x, y, 6, "core") for d in range(4, 364, 12) if not 78 < d < 102 for x, y in _round(95, 96, 72, 68, d)]
_homes = [("dc_oaren_lantern_shrine" if 100 < d < 170 else "ab_oaren_shrine", x, y, 7, "core") for d in (20, 38, 56, 124, 142, 160, 200, 218, 236, 254, 286, 304, 322, 340) for x, y in _round(95, 97, 83, 79, d)]
_fence = [("wt_stake_barricade", x, y, 3, "core") for d in range(0, 360, 20) if d not in (300, 320) for x, y in _round(90, 89, 21, 17, d)]

_KELP = [("kf_kelp_stalk", 6), ("kf_gas_bladders", 3), ("kf_holdfast", 5), ("sea_kelp_clump", 4)]
_NAGA = [("dc_weapon_rack", 4), ("kf_court_banner", 5), ("dc_guard_post", 5), ("kf_supply_platform", 4)]
_CORAL = [("dc_pillar_coral", 5), ("dc_staghorn_thicket", 4), ("dc_anemone_garden", 3), ("dc_bleached_cluster", 4)]
_SMOKE = [("ab_black_smoker", 6), ("ab_vent_rock", 3), ("ab_tube_worms", 3), ("ab_ore_vent", 4)]
PLATES = {"The Smoke Door": ((5, 127), (34, 125), (45, 139), (39, 158), (5, 158)), "The Brood Vents": ((51, 120), (82, 113), (97, 130), (89, 153), (58, 152), (47, 138)), "The Smoker Stacks": ((8, 74), (44, 71), (59, 86), (53, 108), (24, 115), (7, 104)),
          "The Lost Camp": ((70, 73), (104, 69), (113, 90), (97, 107), (72, 105), (65, 90)), "The Gulper's Drop": ((118, 100), (158, 97), (178, 116), (173, 143), (134, 147), (111, 126)), "The Drift": ((124, 53), (170, 49), (190, 66), (181, 88), (142, 90), (120, 74)),
          "The Glass Field": ((30, 15), (84, 15), (99, 34), (89, 59), (48, 63), (27, 44)), "The Kettle": ((116, 7), (176, 5), (193, 20), (185, 42), (136, 46), (109, 30))}
_PLATE_ON = {"The Smoke Door": ("ash", _SMOKE), "The Brood Vents": ("crust", [("ab_vent_cluster", 5), ("ab_tube_worms", 3)]), "The Smoker Stacks": ("ash", [("ab_black_smoker", 8), ("ab_black_smoker", 6)]), "The Lost Camp": ("silt", [("ab_vent_rock", 3)]),
             "The Gulper's Drop": ("ooze", [("ab_dead_veil", 5), ("ab_sea_pen", 4)]), "The Drift": ("worm", [("ab_glow_anemones", 3), ("ab_sea_pen", 5)]), "The Glass Field": ("glass", [("ab_glass_sponge", 5), ("ab_glow_fan", 5), ("dw_glass_spire", 5)]), "The Kettle": ("crust", _SMOKE)}
#: her line: off the pump, over the camp, and out over the edge
_line = [("bs_rope_coil", 92, 98, 3, "core"), ("stv_chain_heap", 98, 99, 2, False), ("stv_chain_heap", 101, 101, 2, "wall"), ("stv_chain_heap", 104, 104, 2, "wall"), ("stv_chain_heap", 106, 107, 2, "wall"), ("stv_buoy", 109, 111, 3, "wall")]


def _under(shapes, floor, down):
    return {f"_under_{i}": room(poly(*[(x, y + down) for x, y in s]), floor, edge=[], bits=[]) for i, s in enumerate(shapes)}


_quiet = dict(edge=[], bits=[])
PLANS = {
    FLEET: dict(
        seed=701, size=(200, 150),
        rooms={"_under_sea": room(rect(3, 1, 196, 149), "deep", **_quiet), **{f"_under_{i}": room(_hull(n, 1.2, 2), "side", **_quiet) for i, n in enumerate(SHIPS)},
               "The Grave Gate": room(rect(82, 126, 118, 148, 4), "reef", edge=[("sea_barnacle_rock", 3), ("stv_coral_outcrop", 4), ("sea_kelp_clump", 4)]), **{n: room(_hull(n), _TIMBER.get(n, "deck"), edge=[]) for n in SHIPS}},
        links=[(p, 7, "plank") for p in ([(92, 134), (66, 122)], [(108, 134), (134, 122)], [(50, 114), (54, 92)], [(150, 114), (146, 92)], [(44, 82), (36, 58)], [(100, 82), (100, 60)], [(156, 84), (168, 58)], [(30, 38), (54, 16)], [(98, 36), (84, 16)], [(88, 14), (122, 14)],
                                         [(174, 40), (166, 18)], [(174, 14), (186, 8)])],
        solid_floors=("deep", "side"), glows=[("deep", (60, 190, 190), 2.4, .16)],
        floors={"deep": (G + "sea_lit_sand", .40), "side": (SK + "sk_hull_wall", .50), "reef": (G + "sea_coral_rubble", .74), "deck": (SK + "sk_deck_planks", .66), "carpet": (SK + "sk_ship_carpet", .74), "torn": (SK + "sk_torn_boards", .66), "pale": (SK + "sk_deck_pale", .56), "grate": (SK + "sk_deck_grating", .72), "plank": (G + "pw_boardwalk", .58)},
        walls={"wall": (G + "sea_reef_rock", .62)}, cfg=dict(ao=0.34, lip_col=(0.4, 0.5, 0.45), deep_dark=0.5, foam_col=(170, 200, 190)),
        bosses=[(*_at("The Bosun's Deck", .3, 0), "Bosun Corrigan, the Barnacle-Bound"), (*_at("The Bow Garden", .55, 0), "The Weeping Figurehead"), (150, 86, "Old Grindtooth"), (*_at("The Salvage Yard", .2, 0), "Number Nine"), (*_at("The Drowned Chapel", .28, 0), "The Drowned Chaplain"),
                (*_at("The Whalers' Hold", .1, .2), "Ezra Vane, the Whaler's Ghost"), (*_at("The Counting Room", -.3, 0), "The Tallyman"), (*_at("The Admiral's Cabin", 0, 0), "Admiral Halloway Grey")], final="Admiral Halloway Grey",
        chests=[_at("The Bosun's Deck", -.8, 0), _at("The Bow Garden", -.8, -.3), _at("The Gun Deck", .8, .2)],
        dressing=_fleet + [("na_tally_wall", 92, 132, 4, "core"), ("bs_ships_bell", 110, 133, 4, "core"), ("stv_wreck_hull", 20, 142, 9, "wall"), ("stv_wreck_bow", 182, 144, 9, "wall"), ("az_wreck_prow", 128, 42, 9, "wall"), ("stv_wreck_hull", 66, 64, 8, "wall"), ("stv_boat_wreck", 12, 92, 5, "wall"), ("stv_rowboat", 136, 66, 4, "wall"),
                           ("stv_sea_fans", 72, 108, 4, "wall"), ("stv_brain_coral", 130, 106, 4, "wall"), ("stv_sea_stack", 188, 100, 7, "wall"), ("stv_sea_stack", 10, 20, 7, "wall"), ("stv_turtle_shell", 60, 40, 4, "wall")]),
    SPIRE: dict(
        seed=702, size=(180, 170),
        rooms={"The Root Gate": room(rect(70, 140, 110, 166, 3), "pave", edge=[("kf_ancient_column", 7), ("kf_kelp_stalk", 5)]), "_ring": room(lobes((90, 86, 73, 66)), "silt", **_quiet), "_moat": room(lobes((90, 86, 53, 46)), "kelp", **_quiet), "_gap": room(lobes((137, 142, 23, 25)), "kelp", **_quiet),
               "The Barracks Ring": room(lobes((37, 131, 24, 16)), "silt", edge=_NAGA), "The Brood Pools": room(lobes((19, 84, 17, 22)), "root", edge=[("kf_coilspawn_nest", 4), ("dc_spawning_pen", 4), ("kf_urchin_barren", 3)]), "The Holdfast Hall": room(lobes((37, 36, 25, 18)), "root", edge=_KELP),
               "The Singing Gallery": room(lobes((90, 20, 27, 14)), "pave", edge=[("dc_giant_clam", 4), ("dc_anemone_garden", 3), ("kf_naga_shrine", 5)]), "The Net Loft": room(lobes((143, 36, 25, 18)), "silt", edge=[("pw_drying_net", 4), ("pw_lobster_pots", 3), ("kf_supply_platform", 4)]),
               "The Queen's Hand's Audience": room(lobes((160, 98, 18, 27)), "pave", edge=_NAGA), "The Spire Heart": room(lobes((90, 86, 29, 24)), "old", edge=[]), "_foot": room(lobes((90, 83, 7, 5)), "kelp", **_quiet), "_way": room(poly((132, 45), (139, 51), (113, 76), (106, 70)), "old", **_quiet),
               "_exit": room(poly((160, 116), (170, 114), (179, 151), (169, 155)), "silt", **_quiet)},
        links=[([(90, 146), (90, 150)], 12, "pave")], solid_floors=("kelp",), glows=[("old", (120, 220, 190), 2.8, .20)],
        floors={"silt": (G + "kf_silt", .84), "kelp": (G + "kf_kelp_wall", .44), "pave": (G + "dc_old_paving", .84), "root": (G + "kf_holdfast_roots", .72), "old": (G + "dc_old_paving", 1.06)}, walls={"wall": (G + "kf_dark_rock", .66)},
        cfg=dict(ao=0.42, lip_col=(0.4, 0.55, 0.35), deep_dark=0.40, foam_col=(170, 200, 150)),
        bosses=[(28, 131, "Spire-Captain Nethiss"), (16, 76, "Hisska the Brood-Tender"), (30, 32, "The Holdfast Colossus"), (90, 18, "Siren Lyssara"), (150, 31, "Tidehunter Vashaal"), (90, 97, "The Column-Warden"), (162, 106, "Lady Iskarra, the Queen's Hand")], final="Lady Iskarra, the Queen's Hand",
        chests=[(56, 140), (8, 98), (152, 78)],
        dressing=_fence + [("kf_ancient_column", 90, 86, 15, "wall"), *[("kf_ancient_column", x, y, 7, "core") for x, y in ((74, 78), (106, 78), (74, 98), (106, 98))], ("kf_naga_war_tent", 44, 124, 7, "core"), ("kf_naga_war_tent", 30, 140, 7, "core"), ("kf_naga_war_tent", 132, 32, 7, "core"), ("dc_naga_barracks", 52, 132, 7, "core"),
                           ("kf_holdfast", 38, 30, 11, "core"), ("kf_holdfast", 50, 42, 7, "core"), ("kf_naga_shrine", 90, 14, 7, "core"), ("dc_brain_coral_ring", 80, 26, 4, "core"), ("dc_brain_coral_ring", 100, 26, 4, "core"), ("dc_throne_door", 160, 78, 8, "core"), ("vz_coral_throne", 160, 98, 7, "core"), ("dc_sythara_statue", 151, 94, 6, "core"), ("dc_sythara_statue", 170, 94, 6, "core"),
                           *[("kf_kelp_stalk", x, y, 9, "wall") for d in range(10, 360, 26) for x, y in _round(90, 90, 41, 36, d) if not (105 < x < 132 and y < 74)]]),
    THRONE: dict(
        seed=703, size=(170, 190),
        rooms={"The Gate Hall": room(rect(60, 158, 110, 187, 3), "way", edge=[("dc_guard_post", 6), ("kf_court_banner", 5), ("dc_weapon_rack", 4)]), "The Avenue of Coral": room(rect(68, 92, 102, 160, 1), "way", edge=[]), "The Eel Pits": room(lobes((34, 141, 27, 16)), "silt", edge=[("dc_spawning_pen", 5), ("kf_coilspawn_nest", 4), ("dc_barrel_sponge", 4)]),
               "The Song Court": room(lobes((136, 141, 27, 16)), "garden", edge=[("dc_giant_clam", 5), ("dc_anemone_garden", 3), ("dc_trained_fan", 4)]), "The Executioner's Yard": room(rect(12, 90, 56, 116, 3), "silt", edge=[("dc_weapon_rack", 4), ("ps_bone_heap_snow", 3), ("rf_shackle_frame", 4)]),
               "The Pearl Library": room(rect(114, 90, 158, 116, 3), "garden", edge=[("vz_drowned_shelf", 5), ("vz_drowned_shelf", 5), ("dc_giant_clam", 4)]), "The Older City": room(lobes((85, 70, 44, 17), (42, 66, 14, 11), (128, 66, 14, 11)), "old", "rock", edge=[("dc_oaren_lantern_shrine", 6), ("dc_oaren_lightpost", 6), ("kf_ancient_column", 6)]),
               "The Prince's Court": room(rect(58, 33, 112, 49, 2), "way", edge=[]), "The Throne Room": room(lobes((85, 15, 40, 13), (48, 13, 11, 9), (122, 13, 11, 9)), "way", edge=[]),
               "_c1": room(rect(2, 160, 20, 174, 1), "silt", **_quiet), "_c2": room(rect(150, 160, 168, 174, 1), "garden", **_quiet), "_c3": room(rect(3, 38, 21, 52, 1), "old", "rock", **_quiet)},
        links=[([(85, 176), (85, 150)], 20, "way"), ([(74, 141), (50, 141)], 11, "silt"), ([(96, 141), (120, 141)], 11, "garden"), ([(74, 104), (50, 104)], 11, "silt"), ([(96, 104), (120, 104)], 11, "garden"), ([(85, 98), (85, 76)], 17, "old"), ([(85, 60), (85, 42)], 13, "old"), ([(85, 40), (85, 18)], 15, "way"),
               ([(85, 8), (85, 2)], 9, "way"), ([(12, 166), (28, 150)], 6, "silt"), ([(158, 166), (142, 150)], 6, "garden"), ([(14, 46), (38, 62)], 6, "old")],
        pools=[(34, 142, 10, 5.5, 0), (66, 14, 6, 4, 0), (104, 14, 6, 4, 0)], solid_pools=True, water=(G + "dc_ledge_rock", .7, G + "ab_glow_silt", 1.1), glows=[("pool", (90, 130, 255), 2.6, .40)],
        floors={"way": (G + "dc_causeway", .92), "silt": (G + "dc_court_silt", .86), "garden": (G + "dc_reef_sand", .74), "old": (G + "dc_old_paving", .80)}, walls={"wall": (G + "dc_living_coral", .56), "rock": (G + "dc_ledge_rock", .62)},
        cfg=dict(ao=0.42, lip_col=(0.55, 0.45, 0.6), deep_dark=0.42, foam_col=(200, 180, 220)),
        bosses=[(85, 168, "Gate-Captain Zhaal"), (22, 136, "Eelmaster Ssorvek"), (146, 138, "Tidecaller Nyssa"), (26, 102, "The Coral Executioner"), (144, 102, "Court Sorceress Ilvaree"), (85, 68, "The First Sentinel"), (85, 43, "Prince Thalassar"), (85, 17, "Queen Sythara")], final="Queen Sythara",
        chests=[(8, 168), (162, 168), (10, 44)],
        dressing=[*[("dc_pillar_coral", x, y, 7, "core") for x in (72, 98) for y in (102, 114, 126, 138, 150)], *[("dc_sythara_statue", x, y, 6, "core") for x in (72, 98) for y in (108, 132)], ("dc_throne_door", 85, 159, 10, "wall"), *[("dc_causeway_pillar", x, 166, 7, "core") for x in (74, 96)],
                  ("dc_brain_coral_ring", 136, 150, 5, "core"), ("dm_harp", 128, 136, 4, "core"), ("dm_harp", 152, 144, 4, "core"), ("rf_sacrificial_altar", 34, 98, 5, "core"), ("bbc_chains", 44, 98, 4, "core"), ("ab_lectern", 136, 100, 3, "core"), ("vz_artifact_pedestal", 128, 108, 4, "core"), ("vz_artifact_pedestal", 150, 110, 4, "core"),
                  # his, and hers
                  ("vz_coral_throne", 85, 39, 4, "core"), ("dc_sythara_statue", 79, 39, 3, "core"), ("dc_sythara_statue", 91, 39, 3, "core"), *[("kf_court_banner", x, 38, 5, "core") for x in (64, 106)], ("dc_giant_clam", 66, 47, 4, "core"), ("dc_giant_clam", 104, 47, 4, "core"),
                  ("vz_coral_throne", 85, 12, 9, "core"), ("dc_sythara_statue", 74, 11, 7, "core"), ("dc_sythara_statue", 97, 11, 7, "core"), *[("dc_pillar_coral", x, y, 7, "core") for x, y in ((58, 22), (112, 22), (48, 9), (122, 9))], ("dc_giant_clam", 44, 17, 5, "core"), ("dc_giant_clam", 126, 17, 5, "core")]),
    CHIMNEYS: dict(
        seed=704, size=(200, 160),
        rooms={"_under_fire": room(rect(2, 2, 197, 159, 10), "fire", **_quiet), **_under(PLATES.values(), "side", 3), **{n: room(poly(*p), _PLATE_ON[n][0], edge=_PLATE_ON[n][1]) for n, p in PLATES.items()}},
        links=[(p, 8, "ash") for p in ([(34, 142), (56, 136)], [(60, 126), (44, 100)], [(50, 94), (74, 90)], [(90, 134), (122, 122)], [(146, 104), (150, 82)], [(104, 84), (130, 72)], [(82, 78), (70, 52)], [(88, 36), (122, 28)], [(156, 56), (154, 38)], [(178, 16), (186, 8)])],
        solid_floors=("fire", "side"), glows=[("fire", (255, 110, 30), 3.2, .30)],
        floors={"fire": (CS + "rf_lava_floor_a", 1.24), "side": (G + "ab_vent_basalt", .46), "ash": (G + "ab_vent_ash", .96), "crust": (G + "ab_mineral_crust", .78), "silt": (G + "ab_trench_rock", .84), "ooze": (G + "ab_bone_ooze", .96), "worm": (G + "ab_tube_worm_bed", .74), "glass": (G + "ab_glow_silt", 1.10)},
        walls={"wall": (G + "ab_trench_rock", .56)}, cfg=dict(ao=0.42, lip_col=(0.95, 0.5, 0.2), deep_dark=0.42, foam_col=(255, 170, 80)),
        bosses=[(74, 138, "Chimney-Mother"), (26, 92, "Smoulderheart"), (88, 86, "Expedition Leader Sefa Tuilagi"), (152, 126, "The Gulper King"), (158, 68, "The Long Chain"), (56, 36, "The Deepglass Warden"), (150, 24, "Kettleheart, the Vent's Core")], final="Kettleheart, the Vent's Core",
        chests=[(12, 80), (168, 134), (38, 22)],
        dressing=_line + [("kf_air_pump", 88, 99, 5, "core"), ("kf_air_bell", 78, 98, 7, "core"), ("bs_mess_table", 96, 88, 4, "core"), ("pw_lobster_pots", 76, 84, 3, "core"), ("ab_bones_helmet", 104, 80, 3, "core"), ("ab_bones_helmet", 82, 79, 3, "core"), ("pw_float_lantern", 72, 92, 4, "core"), ("pw_float_lantern", 100, 94, 4, "core"), ("bs_chart_table", 92, 78, 3, "core"),
                          ("ab_black_smoker", 150, 16, 11, "core"), ("ab_black_smoker", 130, 24, 8, "core"), ("ab_black_smoker", 170, 26, 8, "core"), ("ab_vent_cluster", 142, 38, 5, "core"), ("ab_vent_cluster", 160, 36, 5, "core"), ("ab_black_smoker", 34, 82, 9, "core"), ("ab_black_smoker", 18, 98, 9, "core"), ("ab_vent_cluster", 66, 130, 6, "core"), ("ab_vent_cluster", 82, 146, 6, "core"),
                          ("ab_glass_sponge", 66, 28, 6, "core"), ("ab_glass_sponge", 44, 44, 6, "core"), ("ab_glass_sponge", 76, 46, 6, "core"), *[("ab_black_smoker", x, y, h, "wall") for x, y, h in ((106, 60, 8), (62, 112, 6), (104, 146, 8), (192, 96, 8), (14, 66, 7), (106, 8, 6), (186, 152, 8), (100, 116, 6), (12, 30, 9), (192, 50, 6))]]),
    LANTERN: dict(
        seed=705, size=(190, 190),
        rooms={"The Sealed Door": room(rect(76, 158, 114, 187, 3), "pave", edge=[]), "_streets": room(_oct(95, 96, 90, 86), "pave", **_quiet), "_canal": room(_oct(95, 96, 62, 58), "void", **_quiet), "The Lamp Streets West": room(rect(6, 72, 32, 122, 0), "silt", **_quiet), "The Lamp Streets North": room(rect(42, 11, 90, 37, 0), "silt", **_quiet),
               "The Archive Ring": room(rect(102, 11, 148, 37, 0), "silt", **_quiet), "The Lamp Streets East": room(rect(158, 72, 184, 122, 0), "silt", **_quiet), "The Inner Ring": room(_oct(95, 98, 46, 42), "pave", edge=[], bits=[]), "_causeway": room(rect(88, 134, 102, 168), "pave", **_quiet), "_ditch": room(lobes((95, 77, 31, 21)), "void", **_quiet),
               "The Lantern Well": room(lobes((95, 76, 24, 15.5)), "glow", edge=[]), "The Council Steps": room(rect(82, 88, 108, 116, 2), "council", edge=[])},
        links=[([(95, 150), (95, 170)], 12, "pave")], pools=[(95, 74, 7, 4, 0)], solid_pools=True, water=(G + "ab_glow_silt", 1.0, G + "ab_glow_meadow", 1.2), solid_floors=("void",), glows=[("pool", (110, 220, 255), 5.0, .75), ("glow", (70, 150, 255), 2.4, .22)],
        floors={"pave": (G + "ab_oaren_paving", .92), "silt": (G + "ab_trench_rock", .82), "void": (G + "ab_whisper_silt", .42), "glow": (G + "ab_glow_silt", 1.0), "council": (G + "dc_old_paving", .74)}, walls={"wall": (G + "ab_trench_rock", .50)},
        cfg=dict(ao=0.40, lip_col=(0.4, 0.5, 0.6), deep_dark=0.40, foam_col=(160, 190, 220)),
        bosses=[(95, 170, "The Door-Warden Who Waited"), (18, 92, "The Last Lamplighter"), (56, 24, "The Dimmed Chorister"), (134, 24, "The Hollow Archivist"), (64, 104, "The Keeper Who Stayed"), (126, 104, "The Thrall-Mother"), (95, 106, "The Elder of the Unlit Light"), (95, 83, "The First Lantern")], final="The First Lantern",
        chests=[(36, 160), (154, 160), (172, 84)],
        dressing=_lamps + _homes + [("ab_lantern_door", 95, 162, 11, "wall"), ("ab_dark_lightpost", 80, 182, 6, "core"), ("ab_dark_lightpost", 110, 182, 6, "core"), ("ab_fallen_lightpost", 80, 168, 5, "core"), ("ab_oaren_ring", 66, 32, 5, "core"), *[("vz_drowned_shelf", x, 16, 5, "core") for x in (110, 118, 126, 142)], *[("vz_drowned_shelf", x, 35, 5, "core") for x in (114, 138)], ("ab_lectern", 126, 30, 3, "core"),
                                    ("ab_whispering_crack", 176, 100, 4, "core"), ("ab_whispering_crack", 166, 116, 4, "core"), *[("ab_oaren_shrine", x, y, 6, "core") for x, y in ((58, 90), (132, 90), (60, 122), (130, 122))], *[("ab_dark_lightpost", x, y, 6, "core") for x, y in ((74, 112), (116, 112), (72, 132), (118, 132))],
                                    *[("dm_bench_r", x, y, 3, "core") for x in (86, 104) for y in (98, 104, 110)], *[("ab_glow_fan", x, y, 5, "core") for x, y in ((76, 74), (114, 74), (82, 85), (108, 85))], ("ab_fallen_lightpost", 40, 40, 4, "core")]),
}
for _f, _p in PLANS.items():
    _p.update(region=OUTSIDE[_f][0], slug=SLUG[_f], baked=BAKED[_f], desc=DESC[_f], door=DOOR[_f], start=START[_f], more_doors=[FAST_EXIT[_f]], fixed_spawns=True)
    _p.setdefault("bits", [("sea_sea_stars", 1), ("den_rock_rubble", 1)])
KIT = CaveKit("sea_dungeons", PLANS)
BOSSES = KIT.BOSSES
#: what tools/sea_dungeons_data.py and the content builder ask
FLOOR = {f: dict(size=p["size"], start=p["start"], door=p["door"], exit=FAST_EXIT[f], bosses=p["bosses"], final=p["final"], rooms={n: r["shape"] for n, r in p["rooms"].items() if not n.startswith("_")}) for f, p in PLANS.items()}


def build_floor(name):
    return KIT.build(name)


def _trash(name, zone):
    """Two or three to a pack (world/dungeon_packs pads them to the level-60 size), two packs a room that has a boss,
    three in a room that doesn't, none on the boss or by the doors. Seeded, so the map's the same every time."""
    from tools.sea_dungeons_data import TRASH
    rng = random.Random(f"sea-dungeon:{name}")
    spec = FLOOR[name]
    kinds = sorted(TRASH[name])
    bosses = [(x, y) for (x, y, _n) in zone.boss_positions]
    keep_off = bosses + [spec["door"], spec["exit"]]
    reach = KIT.E._reach(zone, spec["start"])
    packs = []
    for r in spec["rooms"].values():
        if r[0] == "rect":
            cx, cy = (r[1] + r[3]) // 2, (r[2] + r[4]) // 2
            rx, ry = (r[3] - r[1]) // 2, (r[4] - r[2]) // 2
        else:
            cx, cy, rx, ry = (int(v) for v in r[1][0])
        has_boss = any(abs(bx - cx) <= rx + 2 and abs(by - cy) <= ry + 2 for (bx, by) in bosses)
        for _i in range(2 if has_boss else 3):
            for _try in range(60):
                x = cx + rng.randint(-max(1, rx - 3), max(1, rx - 3))
                y = cy + rng.randint(-max(1, ry - 2), max(1, ry - 2))
                if (x, y) in reach and all(abs(x - a) + abs(y - b) > 9 for (a, b) in keep_off) and all(abs(x - p[0][0]) + abs(y - p[0][1]) > 9 for p in packs):
                    n = rng.randint(2, 3)
                    picks = [rng.choice(kinds) for _ in range(n)]
                    packs.append([(x + dx, y, m) for dx, m in zip((0, 2, -2), picks)])
                    break
    return packs


def generate_floor(name):
    zone = KIT.generate(name)
    from world.dungeon_packs import attach_packs
    avoid = [DOOR[name], FAST_EXIT[name]] + [tuple(b[:2]) for b in zone.boss_positions]
    attach_packs(zone, [KIT._stand(zone, name, 60, p) for p in _trash(name, zone)], avoid=avoid)
    from world import underwater_effects as UW
    UW.apply(zone, TIER[name])
    return zone


if __name__ == "__main__":
    for n in FLOORS:
        z = generate_floor(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
