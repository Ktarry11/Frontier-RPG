"""
Hand-built THE HOLLOW BELOW, level 60, heroic only: under the Bone Fields in Desolace Middle (claude/hollow_below_brief.md).

Kyle, 20 Dec 2026: "I kind of want a kodo graveyard one too. This one can be lvl 60 + heroic one only", and his spec:
three layers under the oldest part of the graveyard, four bosses each, older, stranger and more corrupted the deeper the
party goes. (The Barrens already has a Kodo Graveyard, so Desolace's is the Bone Fields, and the door is there.)

Kyle on caves (20 Dec 2026): "No spirals or half spirals", "Try some more creative builds", and his page of cave maps:
lobed chambers, rock islands you can go round, narrow necks, side chambers. Each layer is its own run, like Maraudon's
wings: the way down from one layer is the door into the next, and the last layer's far end is the way back up.

THE HOLLOW BELOW: THE ANCIENT BURIAL GROUNDS (150x130), natural caverns and burial chambers, bones in the walls
    The Bone Gate ........... the way in                          1 Gravemaw
    The Ossuary Field ....... west, round a ridge of skulls       2 The Bone Collector
    The Warlord's Barrow .... east                                3 Kharzul the Unburied
    The Spirit Well ......... north, the way down behind it       4 Spiritcaller Yorga
THE HOLLOW BELOW: THE HIDDEN DEPTHS (160x140), springs, roots and crystal, a world under the world
    The Root Hall ........... west                                5 The Deep Tangle
    The Spring Shrine ....... the middle, round the sacred pool   6 High Shaman Tharok
    The Crystal Gallery ..... east                                7 The Crystal Devourer
    The Warden's Gate ....... north, the way down behind it       8 Stonewarden Korgath
THE HOLLOW BELOW: THE FORGOTTEN SANCTUARY (160x150), the old centaur city, blackened and lit green
    The Throne of Tharaz .... west                                9 King Tharaz
    The Oracle's Temple ..... east                                10 The Blackened Oracle
    The Chained Pit ......... the middle                          11 The Chained Abomination
    The Heart's Chamber ..... north, the way up behind it         12 The Heart Below

HARD CONTRACTS (world/portal_manager.py)
  the Ancient Burial Grounds' door (70,129) <-> Desolace Middle's Bone Fields (DOOR_IN)
  the Burial Grounds' way down (78,0)        <-> the Hidden Depths' door (86,139)
  the Hidden Depths' way down (80,0)         <-> the Forgotten Sanctuary's door (76,149)
  the Forgotten Sanctuary's way up (80,0)    ->  Desolace Middle's Bone Fields, beside the door
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP
from tools.handbuilt_oubliette import _more_props
from tools.handbuilt_desolace_caves import chamber, rock
from tools.handbuilt_echo_caves import tube

BURIAL = "The Hollow Below: The Ancient Burial Grounds"
DEPTHS = "The Hollow Below: The Hidden Depths"
SANCTUARY = "The Hollow Below: The Forgotten Sanctuary"
FLOORS = (BURIAL, DEPTHS, SANCTUARY)
REGION = "Desolace Middle"
SLUG = {BURIAL: "hollow_below_burial", DEPTHS: "hollow_below_depths", SANCTUARY: "hollow_below_sanctuary"}
BAKED = {f: f"assets/tiles/desolace/baked_{SLUG[f]}" for f in FLOORS}
LEVELS = {f: (60, 60) for f in FLOORS}
DESC = {
    BURIAL: "Under the oldest part of the Bone Fields: natural caverns and burial chambers, with the bones of kodo set "
            "into the walls and pale blue spirit lights drifting through the dark.",
    DEPTHS: "A world under the world: springs, roots as thick as towers, crystal in violet and amber, and old centaur "
            "shrines built into all of it.",
    SANCTUARY: "The deepest layer, the ruins of a centaur city older than any clan. The stone is blackened, the crystals "
               "have gone dark, and a sickly green light comes up from underneath.",
}

#: Kyle, 20 Dec 2026: "each layer looks same???". So each layer has a shape of its own, not just its own paint:
#:   the Burial Grounds are one long winding gallery with tomb niches cut into both sides and the bigger rooms off it;
#:   the Hidden Depths are one huge open cavern round the spring lake, root pillars and rock islands instead of tunnels;
#:   the Forgotten Sanctuary is a city: straight streets, a plaza, halls with rows of pillars, and rubble where it fell in.
FLOOR = {
    BURIAL: dict(
        size=(150, 130), door=(70, 129), down=(78, 0),
        caverns=[(68, 106, 13, 4, 1201, 0.85), (72, 58, 10, 3, 1204, 1.1), (78, 22, 16, 5, 1205, 0.75),
                 (28, 70, 18, 6, 1202, 0.85), (26, 32, 10, 4, 1206, 1.0), (120, 26, 10, 4, 1207, 1.0),
                 (48, 96, 5, 3, 1221, 1.0), (46, 74, 6, 3, 1222, 1.0), (52, 48, 5, 2, 1223, 1.0),
                 (52, 30, 5, 3, 1224, 1.0), (92, 92, 5, 3, 1225, 1.0), (94, 68, 6, 3, 1226, 1.0),
                 (96, 40, 5, 3, 1227, 1.0), (90, 112, 4, 2, 1228, 1.0)],
        #: the winding gallery, south to north: it turns, but it never curls back on itself
        tubes=[([(70, 118), (66, 100)], 4.4, 4.8), ([(66, 100), (74, 84)], 4.2, 4.6), ([(74, 84), (68, 66)], 4.2, 4.6),
               ([(68, 66), (76, 50)], 4.0, 4.4), ([(76, 50), (70, 34)], 4.0, 4.4), ([(70, 34), (78, 22)], 4.2, 4.6),
               ([(46, 74), (34, 72)], 2.6, 2.8), ([(26, 54), (26, 40)], 2.4, 2.6)],
        rects=[(106, 60, 132, 86, 3)],                    # Kharzul's tomb, walled and squared off
        #: short cuts from the gallery into each niche, and the niches that lead on
        passages=[([(70, 129), (70, 116)], 4), ([(78, 10), (78, 0)], 3),
                  ([(66, 98), (48, 96)], 2), ([(70, 76), (46, 74)], 2), ([(74, 50), (52, 48)], 2),
                  ([(72, 32), (52, 30)], 2), ([(52, 30), (32, 32)], 2), ([(70, 90), (92, 92)], 2),
                  ([(70, 70), (94, 68)], 2), ([(94, 68), (106, 72)], 3), ([(76, 44), (96, 40)], 2),
                  ([(96, 40), (114, 30)], 2), ([(120, 36), (120, 60)], 2), ([(74, 108), (90, 112)], 2),
                  ([(28, 86), (46, 96)], 2)],
        cells=[(4, 104, 12, 112), (138, 104, 146, 112), (40, 4, 48, 10)],
        cell_links=[([(28, 80), (8, 108)], 2), ([(132, 80), (142, 108)], 2), ([(78, 22), (44, 7)], 2)],
        rocks=[([(24, 68), (30, 64), (34, 72)], 2.4, 1211), ([(64, 104), (72, 100)], 1.8, 1213),
               ([(72, 18), (84, 16)], 1.8, 1214)],
        #: stone coffins down the middle of Kharzul's tomb
        pillars=[(112, 66), (112, 72), (112, 78), (126, 66), (126, 72), (126, 78)],
        pools=[(78, 14, 5.0, 3.0, 0.5)],
        subzones={"The Bone Gate": (52, 92, 34, 30), "The Ossuary Field": (8, 52, 40, 40),
                  "The Warlord's Barrow": (104, 58, 30, 30), "The Hall of Lights": (60, 48, 24, 22),
                  "The Spirit Well": (60, 2, 38, 34), "The Calf Graves": (14, 22, 24, 22),
                  "The Old Kraal Tombs": (108, 16, 24, 22), "The Burial Gallery": (56, 26, 30, 92)},
        bosses=[(68, 104, "Gravemaw"), (28, 70, "The Bone Collector"), (119, 74, "Kharzul the Unburied"),
                (78, 24, "Spiritcaller Yorga")],
        final="Spiritcaller Yorga",
        dressing=[("sn_kodo_skull", 60, 110, 3, True), ("sn_rib_bones", 76, 112, 3, True),
                  ("dragon_bones", 20, 78, 6, True), ("vot_beast_ribcage", 36, 62, 3, True),
                  ("ds_burial_marker", 108, 62, 3, True), ("ds_burial_marker", 130, 84, 3, True),
                  ("ds_spirit_cairn", 70, 26, 4, True), ("ds_spirit_cairn", 88, 26, 4, True),
                  ("sn_kodo_skull", 22, 30, 3, True), ("ds_burial_marker", 120, 22, 3, True),
                  ("sn_rib_bones", 48, 94, 2, True), ("ds_burial_marker", 46, 72, 2, True),
                  ("sn_kodo_skull", 52, 46, 2, True), ("ds_burial_marker", 92, 90, 2, True),
                  ("ds_spirit_cairn", 96, 38, 2, True), ("ds_spirit_cairn", 72, 56, 3, True)],
    ),
    DEPTHS: dict(
        size=(160, 140), door=(86, 139), down=(80, 0),
        #: one cavern, not rooms: the big lumps overlap into a single open space round the lake
        caverns=[(84, 118, 13, 4, 1301, 0.9), (80, 82, 30, 7, 1302, 0.65), (52, 74, 20, 5, 1303, 0.9),
                 (110, 74, 20, 5, 1304, 0.9), (80, 58, 18, 5, 1305, 0.8), (44, 82, 10, 3, 1309, 1.0),
                 (28, 88, 18, 6, 1306, 0.9), (122, 66, 10, 3, 1310, 1.0), (136, 58, 16, 5, 1307, 0.9),
                 (80, 18, 15, 5, 1308, 0.8), (24, 42, 10, 4, 1311, 1.0), (136, 106, 10, 4, 1312, 1.0)],
        tubes=[([(80, 44), (80, 30)], 2.2, 2.4), ([(28, 76), (24, 52)], 2.6, 2.8), ([(108, 96), (130, 104)], 2.6, 2.8)],
        rects=[],
        passages=[([(86, 139), (86, 128)], 4), ([(80, 10), (80, 0)], 3), ([(84, 106), (82, 96)], 4)],
        cells=[(4, 118, 12, 126), (148, 120, 156, 126), (140, 8, 148, 14)],
        cell_links=[([(28, 96), (8, 122)], 2), ([(136, 110), (152, 123)], 2), ([(88, 16), (144, 11)], 2)],
        #: root pillars and rock islands standing in the open water-cave, and the roots choking the west
        rocks=[([(58, 66), (62, 62)], 2.0, 1321), ([(100, 92), (104, 88)], 2.0, 1322), ([(64, 94), (66, 98)], 1.8, 1323),
               ([(104, 62), (100, 58)], 1.8, 1324), ([(48, 82), (52, 78)], 1.6, 1325), ([(116, 80), (120, 84)], 1.6, 1326),
               ([(22, 82), (26, 78), (32, 80)], 1.6, 1327), ([(20, 96), (26, 98)], 1.4, 1328),
               ([(34, 94), (36, 88)], 1.4, 1329), ([(132, 54), (138, 50)], 1.6, 1330), ([(74, 16), (86, 16)], 1.6, 1331)],
        pillars=[],
        pools=[(80, 80, 13.0, 7.0, 0.6), (24, 38, 4.0, 3.0, 0.3), (136, 108, 3.0, 2.0, 0.2)],
        subzones={"The Spring Stair": (72, 104, 26, 34), "The Root Hall": (10, 72, 36, 34),
                  "The Spring Shrine": (50, 50, 62, 50), "The Crystal Gallery": (120, 42, 34, 32),
                  "The Warden's Gate": (62, 4, 36, 32), "The Amber Seep": (12, 30, 24, 24),
                  "The Mineral Shelf": (124, 94, 24, 24)},
        bosses=[(28, 88, "The Deep Tangle"), (80, 66, "High Shaman Tharok"), (138, 58, "The Crystal Devourer"),
                (80, 20, "Stonewarden Korgath")],
        final="Stonewarden Korgath",
        dressing=[("cs_root_arch", 18, 90, 5, True), ("fr_root_throne", 38, 98, 4, True),
                  ("cs_root_heart", 30, 78, 4, True), ("ud_crystal_violet", 128, 50, 4, True),
                  ("sk_crystal_gold", 144, 64, 4, True), ("mu_rift_crystal", 126, 66, 3, True),
                  ("ds_earthmother_shrine", 80, 62, 4, True), ("ds_spirit_cairn", 66, 74, 3, True),
                  ("ud_statue_armless", 70, 24, 5, True), ("ud_statue_armless", 90, 24, 5, True),
                  ("fe_giant_mushrooms", 28, 46, 4, True), ("sk_crystal_boulder", 138, 102, 3, True),
                  ("cs_root_arch", 50, 64, 4, True), ("sk_crystal_boulder", 112, 66, 3, True)],
    ),
    SANCTUARY: dict(
        size=(160, 150), door=(76, 149), down=(80, 0),
        caverns=[(80, 22, 18, 6, 1405, 0.75)],             # the Heart's chamber: the one place the city broke open
        tubes=[],
        #: the city: a plaza, the throne hall, the temple, the pit court, the tombs and the library
        rects=[(56, 112, 100, 132, 2), (14, 72, 50, 104, 1), (104, 70, 144, 104, 1), (58, 62, 100, 86, 4),
               (12, 34, 38, 56, 1), (122, 34, 148, 56, 1)],
        #: the streets, all straight: the steps, the great avenue, the two side streets and the back ways
        passages=[([(76, 149), (76, 130)], 5), ([(78, 112), (78, 84)], 6), ([(56, 122), (40, 122), (40, 102)], 4),
                  ([(100, 122), (122, 122), (122, 102)], 4), ([(80, 64), (80, 36)], 5), ([(28, 74), (28, 54)], 3),
                  ([(132, 72), (132, 54)], 3), ([(36, 44), (64, 28)], 3), ([(124, 44), (96, 28)], 3),
                  ([(80, 10), (80, 0)], 3)],
        cells=[(4, 122, 12, 130), (148, 112, 156, 120), (40, 6, 48, 12)],
        cell_links=[([(16, 100), (8, 126)], 2), ([(142, 100), (152, 116)], 2), ([(66, 22), (44, 9)], 2)],
        #: rubble where the city fell in: across the avenue's edge, a corner of the plaza, the temple's east side
        rocks=[([(58, 128), (62, 130)], 2.0, 1411), ([(84, 98), (86, 102)], 1.6, 1412),
               ([(140, 94), (142, 100)], 2.0, 1413), ([(16, 36), (20, 38)], 1.8, 1414), ([(92, 64), (98, 66)], 1.6, 1415)],
        #: the halls' columns, two rows in each, and a ring round the plaza
        pillars=[(24, 82), (24, 90), (24, 98), (40, 82), (40, 90), (40, 98),
                 (112, 80), (112, 88), (112, 96), (136, 80), (136, 88), (136, 96),
                 (62, 116), (94, 116), (62, 128), (94, 128), (130, 40), (140, 40), (130, 50), (140, 50)],
        pools=[(79, 70, 6.0, 3.0, 0.7)],
        subzones={"The Sanctuary Steps": (66, 132, 20, 18), "The Grand Plaza": (56, 112, 45, 21),
                  "The Throne of Tharaz": (14, 72, 37, 33), "The Oracle's Temple": (104, 70, 41, 35),
                  "The Chained Pit": (58, 62, 43, 25), "The Heart's Chamber": (60, 2, 42, 36),
                  "The Royal Tombs": (12, 34, 27, 23), "The Blackened Library": (122, 34, 27, 23)},
        bosses=[(32, 76, "King Tharaz"), (124, 76, "The Blackened Oracle"), (79, 78, "The Chained Abomination"),
                (80, 20, "The Heart Below")],
        final="The Heart Below",
        dressing=[("ud_statue_armless", 70, 136, 4, True), ("ud_statue_armless", 84, 136, 4, True),
                  ("fr_root_throne", 32, 74, 5, True), ("ud_rune_stone", 20, 102, 3, True),
                  ("ashx_demon_skull_altar", 124, 74, 4, True), ("rf_void_crystals", 108, 100, 3, True),
                  ("stv_chain_heap", 68, 70, 3, True), ("rf_shackle_frame", 90, 70, 3, True),
                  ("rf_void_crystals", 70, 16, 4, True), ("rf_void_crystals", 92, 16, 4, True),
                  ("ud_rune_stone", 18, 50, 3, True), ("ud_statue_armless", 146, 36, 4, True),
                  ("ud_statue_armless", 72, 106, 4, True), ("ud_statue_armless", 86, 106, 4, True)],
    ),
}
#: each floor's door, on its bottom edge; and its way on, on its top edge
DOOR = {f: FLOOR[f]["door"] for f in FLOORS}
DOWN = {f: FLOOR[f]["down"] for f in FLOORS}
#: Desolace Middle's door into the Burial Grounds, and where the last layer's way up comes out (both on the Bone Fields)
DOOR_IN = (156, 58)
DOOR_IN_ARRIVE = (156, 61)
WAY_UP_ARRIVE = (161, 61)
BOSSES = {}
SKIPPED = []


def _props():
    import glob
    import os
    _more_props()
    for d in ("southern_needles/props", "cave_landmarks", "underdark/props", "stranglethorn/props", "desolace/props",
              "caelora/props", "dungeon_props", "ashenvale_corruption/props", "feralas/writhing_deep_props"):
        for f in glob.glob(f"assets/tiles/{d}/*.png"):
            _LP._PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)


def _nearest_floor(seen, x, y, rad=6):
    if (x, y) in seen:
        return (x, y)
    best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1) for dx in range(-rad, rad + 1)
                if (x + dx, y + dy) in seen), default=None)
    return None if best is None else (best[1], best[2])


def build_floor(name):
    spec = FLOOR[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for (cx, cy, r, lobes, seed, squash) in spec["caverns"]:
        chamber(b, cx, cy, r, lobes, seed, squash)
    for pts, w0, w1 in spec["tubes"]:
        for a, c in zip(pts, pts[1:]):                 # a bent tube comes out broken: one straight tube a leg
            tube(b, [a, c], w0, w1, ph=0.4)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for (x0, y0, x1, y1, ch) in spec["rects"]:
        b.rect(x0, y0, x1, y1, chamfer=ch)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for pts, w, seed in spec["rocks"]:
        rock(zone, pts, w, seed)
    for (px, py) in spec["pillars"]:                  # a column, two tiles square
        for yy in (py, py + 1):
            for xx in (px, px + 1):
                zone.collision_layer[yy][xx] = "rock"
                zone.set_tile(xx, yy, "dirt", "base")
    from tools.handbuilt_vot_caves import _apply_pools
    _apply_pools(zone, spec["pools"], shallow_only=False)
    door, down = spec["door"], spec["down"]
    for (px, py) in (door, down):
        for d in (-1, 0, 1):
            if 0 <= py + d < H:
                zone.collision_layer[py + d][px] = None
            if 0 <= px + d < W:
                zone.collision_layer[py][px + d] = None
    start = (door[0], door[1] - 4)
    _seal(zone, start)
    _LP.SKIPPED.clear()
    _props()
    _dress(b, spec)
    SKIPPED.extend((name,) + s for s in _LP.SKIPPED)
    _seal(zone, start)
    seen = _reach(zone, start)
    fixed = []
    for (x, y, n) in spec["bosses"]:
        spot = _nearest_floor(seen, x, y)
        if spot is None:
            raise AssertionError((name, "boss with no floor near its spot", n, x, y))
        fixed.append((spot[0], spot[1], n))
        BOSSES[n] = (name, spot[0], spot[1])
    zone.heroic_boss_positions = []
    final = next(f for f in fixed if f[2] == spec["final"])
    zone.boss_position = final[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    missing = [t for t in fixed + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(door[0], door[1], "door"), (down[0], down[1], "way on")] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
    for rname, (x0, y0, w, h) in spec["subzones"].items():
        zone.add_subzone(rname, x0, y0, w, h)
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def build_burial_baked():
    return build_floor(BURIAL)[0], None


def build_depths_baked():
    return build_floor(DEPTHS)[0], None


def build_sanctuary_baked():
    return build_floor(SANCTUARY)[0], None


def trash(name):
    """Packs of four and five, every one level 60 (the run is heroic only, so the heroic makes them elite). Each pack is
    a centre and its mix; the members stand in a loose knot round it."""
    ring = [(0, 0), (3, 1), (-3, 1), (1, -3), (-1, 3)]
    P = {
        BURIAL: (("Bone-Kept Kodo", "Burial Spirit-Light", "Unburied Rider", "Grave-Singer"), [
            ((70, 120), "RRGW"), ((68, 90), "KWRW"), ((72, 78), "KWGRW"), ((48, 96), "RGRW"), ((46, 74), "KRGW"),
            ((32, 86), "KWRW"), ((92, 92), "WWGR"), ((94, 68), "KRWG"), ((72, 58), "RGWRW"), ((96, 40), "KGRW"),
            ((52, 30), "KWRG"), ((120, 30), "KWRW"), ((26, 34), "RGWW")]),
        DEPTHS: (("Deep Root Lasher", "Spring-Fed Crawler", "Amberglass Stalker", "Shrinekeeper Sentinel"), [
            ((86, 124), "CCSC"), ((64, 100), "LLCL"), ((96, 96), "CCSS"), ((50, 70), "LLCSL"), ((112, 76), "AACS"),
            ((98, 56), "SCSC"), ((62, 54), "SCSS"), ((42, 92), "LLCL"), ((124, 66), "AASA"), ((80, 40), "SLACA"),
            ((24, 44), "LCLS"), ((136, 104), "AACS")]),
        SANCTUARY: (("Sanctuary Lancer", "Blackened Acolyte", "Blackstone Sentinel", "Throne Courtier"), [
            ((76, 138), "LLSA"), ((66, 122), "LATL"), ((90, 122), "AASAT"), ((40, 112), "TLSL"), ((122, 112), "ASAA"),
            ((78, 96), "SSAL"), ((32, 96), "TTLS"), ((124, 96), "AASAT"), ((66, 74), "LSAT"), ((80, 50), "LSALT"),
            ((24, 44), "TLST"), ((136, 46), "ASAA"), ((66, 28), "LSAT")]),
    }
    names, packs = P[name]
    key = dict(zip({BURIAL: "KWRG", DEPTHS: "LCAS", SANCTUARY: "LAST"}[name], names))
    return [[(cx + dx, cy + dy, key[c], 60) for c, (dx, dy) in zip(mix, ring)] for (cx, cy), mix in packs]


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


EFFECTS = {
    BURIAL: dict(shade={"layer": "shade_cave_vignette", "strength": 0.34},
                 light={"layer": "light_crystal_cave", "strength": 0.16, "breathe": 0.35},
                 particles={"sprites": ["p_mote_arcane"], "count": 6, "size": 0.35, "fall": -2, "wind": 0,
                            "sway": 6, "spin": 0}),
    DEPTHS: dict(shade={"layer": "shade_cave_vignette", "strength": 0.3},
                 light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.3},
                 particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.35, "fall": -3, "wind": 0,
                            "sway": 6, "spin": 0}),
    SANCTUARY: dict(shade={"layer": "shade_cave_vignette", "strength": 0.38},
                    light={"layer": "light_crystal_cave", "strength": 0.14, "breathe": 0.4},
                    particles={"sprites": ["p_spore_fel"], "count": 5, "size": 0.35, "fall": -1, "wind": 0,
                               "sway": 6, "spin": 0}),
}


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    avoid = [DOOR[name], DOWN[name]] + [tuple(b[:2]) for b in zone.boss_positions]
    attach_packs(zone, [_snap(zone, p) for p in trash(name)], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[name])
    for (x, y) in getattr(zone, "chest_spots", []):
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    for k, v in EFFECTS[name].items():
        setattr(zone, k, dict(v))
    return zone


if __name__ == "__main__":
    zs = build_all()
    for f, z in zs.items():
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(f, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
    print("skipped", SKIPPED)
    for f in FLOORS:
        z = zs[f]
        bad = [(x, y, m) for p in trash(f) for (x, y, m, _l) in p if not z.is_walkable(x, y)]
        print(f, "packs in rock:", bad)
