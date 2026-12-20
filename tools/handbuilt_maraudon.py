"""
Hand-built MARAUDON, levels 44-52: Desolace South's dungeon, under the ravine where the Maraudine guard the crystal door
(claude/desolace_brief.md; Kyle, 20 Dec 2026: "Maraudon as three wings at 44-52 (Orange, Purple, then Inner Maraudon down
to Princess Theradras), counted separately like Scarlet Monastery"). The way Scarlet Monastery is built: a small mouth with
no monsters and three doors, and each wing behind its own door is a dungeon of its own.

The canon is WoW's. Zaetar, son of Cenarius, loved Theradras, the earth princess, and the centaur were their children.
The centaur killed Zaetar, and Theradras keeps his body under Desolace, in the caves her children call Maraudon. The
Maraudine are the clan that never left her, and the satyrs came down later and poisoned the water. Integration twist
(the brief): the graft's salt and borax are in Maraudon's stone, white seams through the violet and orange crystal.

Kyle, 20 Dec 2026 on caves: "No spirals or half spirals", "Try some more creative builds", and his page of cave maps.
Every room here is a cavern: lobed chambers with islands and fingers of rock to go round, narrow necks between them,
side chambers, and the routes loop, so a party can take the first bosses of each wing in more than one order.

MARAUDON (96x72, no monsters) .... the mouth, under the crystal door. The Wicked Grotto's door west, Foulspore Cavern's
                                     east, and the long stair down to Earth Song Falls north.

MARAUDON: THE WICKED GROTTO (210x174 as built, 44-47), the orange wing, where the satyrs twisted the Maraudine's halls
    The Orange Pool ......... the way in
    The Khans' Rest ......... west, the old khans' barrow       1 The Shrouded Khan
    The Old Kraal ........... north-west, above the rest         2 Kolk, the First Khan's Ghost (optional)
    The Harvest Hollow ...... east                               3 Meshlok the Harvester (optional)
    The Satyr Pens .......... north-east, above the hollow       4 Thessala the Thorn-Wed
    Vyletongue's Court ...... the middle, satyr camp            5 Lord Vyletongue
    The Twisted Grove ....... north                              6 Celebras the Cursed
    Maraudos's Barrow ....... north-east, off the grove          Maraudos, Last of the Four Khans (heroic only)

MARAUDON: FOULSPORE CAVERN (210x174 as built, 46-49), the purple wing, where the poison runs
    The Spore Mouth ......... the way in
    The Noxious Pools ....... east                               1 Noxxion
    The Thorn Gallery ....... west                               2 Razorlash
    The Sunken Pool ......... east, above the pools              3 The Sludge Tyrant (optional)
    The Rotting Gallery ..... the middle, every way meets here
    Veshka's Garden ......... north-west                         4 Veshka, the Blighted Daughter
    The Rot Shrine .......... north, between garden and heart   5 Ashkesh the Rot-Shaman
    The Foulspore Heart ..... north-east                         6 The Foulspore Heart
    The Mire ................ far north-west, off the garden     Old Sporethroat (heroic only)

MARAUDON: EARTH SONG FALLS (238x210 as built, 49-52), inner Maraudon, the great cavern
    The Falls Approach ...... the way in
    Gizlock's Camp .......... west                               1 Tinkerer Gizlock
    The Crystal Shelf ....... north-west, above the camp         2 Glimmerback (optional)
    The Stone Deep .......... east                               3 Landslide
    The Weeping Ledge ....... east, above the deep               4 Meliora, Daughter of the Falls (optional)
    Earth Song Falls ........ the great cavern round the lake    5 Rotgrip, on the lake's shore
    The Seat of Theradras ... north                              6 Princess Theradras
    Zaetar's Grave .......... north-east, off the falls          The Echo of Zaetar (heroic only)

HARD CONTRACTS (world/portal_manager.py). The wings are built at SCALE (1.4) times the plan below, so their doors are
  the mouth's DOOR (48,71) <-> Desolace South (36,34)
  the mouth's west (1,36) <-> the Wicked Grotto (105,173); east (95,36) <-> Foulspore Cavern (105,173);
  north (48,1) <-> Earth Song Falls (119,209)
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP
from tools.handbuilt_oubliette import _more_props
from tools.handbuilt_desolace_caves import chamber, rock
from tools.handbuilt_echo_caves import tube

MOUTH = "Maraudon"
ORANGE = "Maraudon: The Wicked Grotto"
PURPLE = "Maraudon: Foulspore Cavern"
INNER = "Maraudon: Earth Song Falls"
WINGS = (ORANGE, PURPLE, INNER)
FLOORS = (MOUTH,) + WINGS
REGION = "Desolace South"
SLUG = {MOUTH: "maraudon_mouth", ORANGE: "maraudon_wicked_grotto", PURPLE: "maraudon_foulspore",
        INNER: "maraudon_earth_song_falls"}
BAKED = {f: f"assets/tiles/desolace/baked_{SLUG[f]}" for f in FLOORS}
LEVELS = {MOUTH: (44, 52), ORANGE: (44, 47), PURPLE: (46, 49), INNER: (49, 52)}
MOUTH_DOOR = (48, 71)
MOUTH_DOORS = {ORANGE: (1, 36), PURPLE: (95, 36), INNER: (48, 1)}
#: Kyle, 20 Dec 2026: "Feel free to make the wings bigger bro." The layouts below are the plan, drawn small; every wing
#: is built at SCALE times the plan (rooms, positions, packs and props), tubes and fingers of rock a little wider.
SCALE = 1.4
PLAN_DOOR = {ORANGE: (75, 123), PURPLE: (75, 123), INNER: (85, 149)}


def _s(v):
    return int(round(v * SCALE))


def _pt(p):
    return (_s(p[0]), _s(p[1]))


def _size(f):
    w, h = FLOOR[f]["size"]
    return _s(w), _s(h)


def _door(f):
    """A wing's door, on the bottom edge of its scaled map."""
    return (_s(PLAN_DOOR[f][0]), _size(f)[1] - 1)
DESC = {
    MOUTH: "The mouth of Maraudon, under the crystal door: a cavern of violet and orange crystal with white salt seams "
           "through the stone. One way goes down into the Wicked Grotto, one into Foulspore Cavern, and a long stair "
           "goes down to Earth Song Falls.",
    ORANGE: "The orange wing, where the satyrs came down and twisted the Maraudine's halls. Orange crystal, cursed "
            "growth and the barrow where the old khans were laid.",
    PURPLE: "The purple wing, where Maraudon's water was poisoned. Violet crystal, spore and slime, and pools you "
            "shouldn't drink from.",
    INNER: "Inner Maraudon: a cavern so big it has weather, round a lake fed by falls, and at the far end the seat "
           "where Theradras keeps Zaetar's body.",
}

FLOOR = {
    ORANGE: dict(
        size=(150, 124), start=(75, 120),
        rooms={},
        caverns=[(75, 104, 16, 5, 911, 1.0), (30, 94, 15, 4, 912, 1.1), (124, 80, 14, 4, 913, 1.2),
                 (78, 64, 22, 6, 914, 0.85), (70, 24, 20, 6, 915, 0.75), (42, 20, 11, 3, 916, 1.0),
                 (128, 24, 11, 4, 917, 1.0), (22, 48, 11, 4, 918, 1.0), (128, 50, 11, 4, 919, 1.1)],
        subzones={"The Orange Pool": (58, 88, 36, 34), "The Khans' Rest": (14, 80, 34, 30),
                  "The Harvest Hollow": (108, 62, 34, 36), "Vyletongue's Court": (56, 44, 46, 40),
                  "The Twisted Grove": (32, 4, 62, 34), "Maraudos's Barrow": (116, 12, 28, 26),
                  "The Old Kraal": (10, 36, 24, 24), "The Satyr Pens": (116, 38, 24, 24)},
        tubes=[([(75, 104), (52, 100), (30, 94)], 3.0, 3.4), ([(75, 104), (76, 84), (78, 64)], 3.4, 3.8),
               ([(30, 94), (44, 74), (78, 64)], 2.8, 3.0), ([(78, 64), (104, 72), (124, 80)], 3.0, 3.0),
               ([(75, 104), (106, 96), (124, 80)], 2.8, 3.0), ([(78, 64), (74, 44), (70, 24)], 3.2, 3.4),
               ([(70, 24), (100, 22), (128, 24)], 2.6, 2.8), ([(70, 24), (42, 20)], 3.0, 3.0),
               ([(30, 94), (22, 48)], 2.8, 3.0), ([(22, 48), (42, 20)], 2.6, 2.8),
               ([(124, 80), (128, 50)], 2.8, 3.0), ([(128, 50), (128, 24)], 2.4, 2.6)],
        passages=[([(75, 123), (75, 112)], 4)],
        cells=[(6, 60, 14, 68), (136, 104, 144, 112), (96, 4, 104, 10)],
        cell_links=[([(30, 94), (10, 64)], 2), ([(124, 80), (140, 108)], 2), ([(70, 24), (100, 7)], 2)],
        rocks=[([(70, 62), (76, 58), (80, 62)], 2.2, 921), ([(88, 70), (92, 68)], 1.6, 922),
               ([(66, 108), (70, 110)], 1.5, 923), ([(28, 100), (34, 102)], 1.4, 924),
               ([(120, 72), (126, 74)], 1.5, 925), ([(64, 24), (68, 20), (74, 22)], 2.0, 926)],
        pools=[(80, 108, 6.0, 3.0, 0.0), (60, 16, 5.0, 3.0, 0.4)],
        bosses=[(30, 94, "The Shrouded Khan"), (22, 48, "Kolk, the First Khan's Ghost"),
                (126, 80, "Meshlok the Harvester"), (128, 50, "Thessala the Thorn-Wed"), (80, 54, "Lord Vyletongue"),
                (74, 18, "Celebras the Cursed")],
        final="Celebras the Cursed",
        heroic_bosses=[(130, 24, "Maraudos, Last of the Four Khans")],
        dressing=[("mu_rift_crystal", 66, 98, 4, True), ("sk_crystal_gold", 86, 98, 4, True),
                  ("ds_burial_marker", 22, 90, 3, True), ("ds_spirit_cairn", 36, 88, 4, True),
                  ("ds_kodo_skull_giant", 26, 100, 3, False), ("ps_barrow_mound", 20, 96, 4, True),
                  ("ek_thorn_bush", 118, 76, 3, True), ("fe_vine_tangle", 130, 86, 3, False),
                  ("cs_root_cocoon", 132, 76, 3, True),
                  ("bbc_fel_bonfire", 70, 70, 2, True), ("satyr_throne", 80, 50, 4, True),
                  ("bbc_fel_brazier", 88, 58, 3, True), ("sk_crystal_gold", 66, 56, 4, True),
                  ("twisted_root_arch", 72, 30, 5, False), ("fr_root_throne", 66, 14, 4, True),
                  ("ash_glow_mushrooms", 56, 24, 2, False), ("cs_root_heart", 82, 14, 4, True),
                  ("ds_spirit_cairn", 128, 18, 4, True), ("ds_burial_marker", 136, 26, 3, True),
                  ("ds_horn_ring", 16, 44, 3, False), ("ds_gelkis_stones", 28, 42, 4, True),
                  ("satyr_throne", 132, 46, 3, True), ("fw_fel_mushrooms", 122, 56, 2, False)],
    ),
    PURPLE: dict(
        size=(150, 124), start=(75, 120),
        rooms={},
        caverns=[(75, 104, 15, 5, 931, 1.0), (118, 96, 16, 5, 932, 0.9), (32, 88, 15, 4, 933, 1.1),
                 (75, 64, 14, 5, 934, 1.0), (40, 40, 17, 5, 935, 1.0), (108, 32, 20, 6, 936, 0.8),
                 (16, 16, 10, 4, 937, 1.0), (140, 62, 11, 4, 938, 1.0), (75, 22, 10, 4, 939, 1.0)],
        subzones={"The Spore Mouth": (60, 90, 32, 32), "The Noxious Pools": (102, 80, 34, 32),
                  "The Thorn Gallery": (16, 72, 32, 32), "The Rotting Gallery": (60, 50, 30, 28),
                  "Veshka's Garden": (22, 22, 36, 36), "The Foulspore Heart": (86, 12, 46, 40),
                  "The Mire": (4, 4, 24, 24), "The Sunken Pool": (128, 50, 24, 24), "The Rot Shrine": (64, 10, 22, 24)},
        tubes=[([(75, 104), (118, 96)], 3.0, 3.4), ([(75, 104), (32, 88)], 3.0, 3.2),
               ([(75, 104), (75, 64)], 3.2, 3.6), ([(75, 64), (40, 40)], 3.0, 3.0),
               ([(75, 64), (108, 32)], 3.0, 3.2), ([(32, 88), (36, 64), (40, 40)], 2.8, 3.0),
               ([(118, 96), (120, 64), (108, 32)], 2.8, 3.0), ([(40, 40), (16, 16)], 2.6, 2.8),
               ([(118, 96), (140, 62)], 2.8, 3.0), ([(40, 40), (75, 22)], 2.6, 2.8), ([(75, 22), (108, 32)], 2.6, 2.8)],
        passages=[([(75, 123), (75, 112)], 4)],
        cells=[(140, 108, 148, 116), (4, 96, 12, 104), (136, 6, 144, 12)],
        cell_links=[([(118, 96), (144, 112)], 2), ([(32, 88), (8, 100)], 2), ([(108, 32), (140, 9)], 2)],
        rocks=[([(112, 92), (118, 88)], 1.8, 941), ([(28, 84), (34, 86)], 1.5, 942),
               ([(72, 62), (78, 66)], 1.8, 943), ([(36, 36), (42, 34)], 1.6, 944),
               ([(104, 28), (110, 24), (116, 28)], 2.0, 945)],
        pools=[(124, 100, 7.0, 4.0, 0.4), (110, 104, 4.0, 2.5, 0.0), (114, 38, 6.0, 3.5, 0.5),
               (12, 12, 4.0, 3.0, 0.4), (143, 58, 4.0, 3.0, 0.4)],
        bosses=[(114, 93, "Noxxion"), (30, 87, "Razorlash"), (137, 66, "The Sludge Tyrant"),
                (44, 40, "Veshka, the Blighted Daughter"), (75, 22, "Ashkesh the Rot-Shaman"),
                (102, 30, "The Foulspore Heart")],
        final="The Foulspore Heart",
        heroic_bosses=[(18, 18, "Old Sporethroat")],
        dressing=[("ud_crystal_violet", 66, 98, 4, True), ("pl_plague_mushrooms", 84, 110, 3, False),
                  ("fr_spore_vent", 122, 90, 3, False), ("ud_spore_vent", 130, 104, 3, False),
                  ("fw_fel_mushrooms", 106, 100, 2, False),
                  ("ek_thorn_bush", 24, 82, 3, True), ("ashx_nightmare_thorns", 38, 94, 3, True),
                  ("mu_bone_thorn_bush", 26, 96, 3, True),
                  ("cs_crystal_tree_violet", 80, 60, 5, True), ("wd_violet_mushrooms", 68, 70, 2, False),
                  ("cs_root_arch", 40, 30, 5, False), ("ash_glow_mushroom_ring", 34, 46, 2, False),
                  ("cs_tree_shrine", 50, 36, 4, True),
                  ("fr_spore_vent", 96, 24, 3, False), ("fe_giant_mushrooms", 120, 28, 4, True),
                  ("rf_void_crystals", 112, 18, 3, True), ("pl_plague_mushrooms", 100, 40, 3, False),
                  ("bog_reeds_cluster", 16, 22, 3, False),
                  ("pl_plague_mushrooms", 132, 60, 3, False), ("ud_spore_vent", 146, 68, 3, False),
                  ("ashx_demon_skull_altar", 75, 16, 4, True), ("pl_plague_mushrooms", 68, 28, 3, False)],
    ),
    INNER: dict(
        size=(170, 150), start=(85, 146),
        rooms={},
        caverns=[(85, 128, 14, 5, 951, 1.0), (34, 118, 14, 4, 952, 1.0), (136, 112, 15, 5, 953, 1.0),
                 (85, 72, 36, 8, 954, 0.8), (85, 22, 19, 6, 955, 0.75), (148, 40, 11, 4, 956, 1.0),
                 (24, 60, 12, 4, 957, 1.0), (150, 84, 10, 4, 958, 1.0)],
        subzones={"The Falls Approach": (70, 114, 30, 34), "Gizlock's Camp": (18, 102, 34, 32),
                  "The Stone Deep": (120, 96, 34, 34), "Earth Song Falls": (50, 44, 72, 56),
                  "The Seat of Theradras": (64, 4, 44, 34), "Zaetar's Grave": (136, 28, 26, 26),
                  "The Crystal Shelf": (10, 46, 28, 28), "The Weeping Ledge": (138, 72, 24, 24)},
        tubes=[([(85, 128), (34, 118)], 3.0, 3.4), ([(85, 128), (136, 112)], 3.0, 3.4),
               ([(85, 128), (85, 72)], 3.6, 4.0), ([(34, 118), (50, 96), (64, 84)], 2.8, 3.0),
               ([(136, 112), (122, 96), (108, 84)], 2.8, 3.0), ([(85, 60), (85, 22)], 3.4, 3.6),
               ([(110, 56), (148, 40)], 2.6, 2.8), ([(60, 66), (24, 60)], 2.8, 3.0),
               ([(34, 118), (24, 60)], 2.6, 2.8), ([(112, 80), (150, 84)], 2.6, 2.8), ([(150, 84), (136, 112)], 2.6, 2.8)],
        passages=[([(85, 149), (85, 136)], 4)],
        cells=[(6, 130, 14, 138), (156, 128, 164, 136), (40, 10, 48, 16)],
        cell_links=[([(34, 118), (10, 134)], 2), ([(136, 112), (160, 132)], 2), ([(85, 22), (44, 13)], 2)],
        rocks=[([(70, 60), (74, 56)], 2.0, 961), ([(100, 88), (106, 86)], 1.8, 962),
               ([(60, 90), (64, 94)], 1.6, 963), ([(30, 112), (36, 110)], 1.4, 964),
               ([(140, 106), (134, 104)], 1.5, 965), ([(78, 16), (82, 12)], 1.6, 966)],
        pools=[(88, 74, 18.0, 10.0, 0.65)],
        bosses=[(34, 118, "Tinkerer Gizlock"), (24, 58, "Glimmerback"), (138, 112, "Landslide"),
                (150, 84, "Meliora, Daughter of the Falls"), (58, 70, "Rotgrip"), (85, 18, "Princess Theradras")],
        final="Princess Theradras",
        heroic_bosses=[(148, 40, "The Echo of Zaetar")],
        dressing=[("mu_rift_crystal", 76, 124, 4, True), ("ud_crystal_violet", 94, 124, 4, True),
                  ("gob_steam_drill", 26, 112, 4, True), ("gob_dynamite_crate", 40, 124, 3, True),
                  ("na_gear_crate", 28, 124, 3, True), ("sk_buried_machine", 42, 112, 4, True),
                  ("sk_crystal_boulder", 130, 106, 4, True), ("mu_rift_crystal", 144, 116, 4, True),
                  ("tw_stepped_falls", 88, 54, 6, True), ("tw_waterfall_pond", 108, 66, 4, True),
                  ("mg_lily_cluster", 70, 80, 2, False), ("tw_reed_marsh", 106, 84, 3, False),
                  ("wt_crystal_shard", 62, 62, 3, True), ("sk_crystal_gold", 112, 74, 4, True),
                  ("ds_earthmother_shrine", 85, 12, 5, True), ("fr_root_throne", 74, 22, 4, True),
                  ("mu_rift_crystal", 96, 24, 4, True), ("cs_root_heart", 100, 16, 4, True),
                  ("ash_druid_altar", 148, 34, 4, True), ("ash_glow_mushrooms", 142, 44, 2, False),
                  ("sk_crystal_gold", 16, 54, 4, True), ("mu_rift_crystal", 32, 66, 4, True),
                  ("mg_lily_cluster", 146, 90, 2, False), ("tw_crystal_lily_pond", 156, 80, 3, False)],
    ),
}

#: each wing's door, on its scaled map's bottom edge
DOOR = {f: _door(f) for f in WINGS}

#: every boss in every wing (tools/build_maraudon_content.py checks it)
BOSSES = {}
SKIPPED = []


def _props():
    import glob
    import os
    _more_props()
    for f in glob.glob("assets/props/interiors/*.png") + glob.glob("assets/props/town/*.png") + \
            glob.glob("assets/tiles/feralas/writhing_deep_props/*.png"):
        _LP._PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)


def build_mouth():
    W, H = 96, 72
    zone = Tilemap(MOUTH, W, H, DESC[MOUTH])
    zone.is_cave = False                       # no monsters: the Scarlet Monastery grounds' way
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    chamber(b, 48, 40, 20, 6, 901, 0.8)
    chamber(b, 30, 32, 8, 3, 902, 1.0)
    chamber(b, 66, 32, 8, 3, 903, 1.0)
    for pts, w0, w1 in ([(48, 64), (48, 46)], 3.6, 4.0), ([(28, 36), (8, 36)], 3.0, 3.4), \
            ([(68, 36), (88, 36)], 3.0, 3.4), ([(48, 24), (48, 8)], 3.4, 3.8):
        tube(b, pts, w0, w1, ph=0.3)
    for pts in ([(48, 71), (48, 62)], [(10, 36), (1, 36)], [(86, 36), (95, 36)], [(48, 10), (48, 1)]):
        b.corridor(pts, width=3)
    rock(zone, [(44, 42), (48, 38), (52, 42)], 2.0, 904)
    doors = [MOUTH_DOOR] + list(MOUTH_DOORS.values())
    for (dx, dy) in doors:
        for d in (-1, 0, 1):
            if 0 <= dy + d < H:
                zone.collision_layer[dy + d][dx] = None
            if 0 <= dx + d < W:
                zone.collision_layer[dy][dx + d] = None
    start = (48, 67)
    _seal(zone, start)
    _LP.SKIPPED.clear()
    _props()
    _dress(b, dict(dressing=[("sk_crystal_gold", 24, 30, 4, True), ("mu_rift_crystal", 34, 46, 4, True),
                             ("ud_crystal_violet", 72, 30, 4, True), ("cs_crystal_tree_violet", 62, 46, 5, True),
                             ("ds_spirit_cairn", 40, 54, 3, True)]))
    SKIPPED.extend((MOUTH,) + s for s in _LP.SKIPPED)
    _seal(zone, start)
    seen = _reach(zone, start)
    missing = [d for d in doors if d not in seen]
    if missing:
        raise AssertionError((MOUTH, "doors unreachable", missing))
    zone.add_subzone(MOUTH, 0, 0, W, H)
    zone.boss_positions = []
    zone.heroic_boss_positions = []
    return zone, b


def scaled(name):
    """The wing's plan at SCALE: every position and room grown, tubes and rock a little wider (sqrt of the scale)."""
    P = FLOOR[name]
    k = SCALE ** 0.5
    W, H = _size(name)
    door = _door(name)
    return dict(
        size=(W, H), start=(door[0], door[1] - 4), door=door, final=P["final"],
        rooms={},
        caverns=[(_s(cx), _s(cy), r * SCALE, lobes, seed, squash) for (cx, cy, r, lobes, seed, squash) in P["caverns"]],
        subzones={n: (_s(x), _s(y), _s(w), _s(h)) for n, (x, y, w, h) in P["subzones"].items()},
        tubes=[([_pt(q) for q in pts], w0 * k, w1 * k) for pts, w0, w1 in P["tubes"]],
        passages=[([door, (door[0], door[1] - _s(14))], 4)] +
                 [([_pt(q) for q in pts], w) for pts, w in P["passages"][1:]],
        cells=[(_s(x0), _s(y0), _s(x0) + (x1 - x0), _s(y0) + (y1 - y0)) for (x0, y0, x1, y1) in P["cells"]],
        cell_links=[([_pt(q) for q in pts], w) for pts, w in P["cell_links"]],
        rocks=[([_pt(q) for q in pts], w * k, seed) for pts, w, seed in P["rocks"]],
        pools=[(_s(cx), _s(cy), rx * SCALE, ry * SCALE, deep) for (cx, cy, rx, ry, deep) in P["pools"]],
        bosses=[(_s(x), _s(y), n) for (x, y, n) in P["bosses"]],
        heroic_bosses=[(_s(x), _s(y), n) for (x, y, n) in P["heroic_bosses"]],
        dressing=[(n, _s(x), _s(y), h, solid) for (n, x, y, h, solid) in P["dressing"]],
    )


def _nearest_floor(zone, x, y, seen, rad=6):
    if (x, y) in seen:
        return (x, y)
    best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1) for dx in range(-rad, rad + 1)
                if (x + dx, y + dy) in seen), default=None)
    return None if best is None else (best[1], best[2])


def build_floor(name):
    if name == MOUTH:
        return build_mouth()
    spec = scaled(name)
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (cx, cy, r, lobes, seed, squash) in spec["caverns"]:
        chamber(b, cx, cy, r, lobes, seed, squash)
    for pts, w0, w1 in spec["tubes"]:
        for a, c in zip(pts, pts[1:]):                 # a bent tube comes out broken: one straight tube a leg
            tube(b, [a, c], w0, w1, ph=0.4)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for pts, w, seed in spec["rocks"]:
        rock(zone, pts, w, seed)
    from tools.handbuilt_vot_caves import _apply_pools
    _apply_pools(zone, spec["pools"], shallow_only=False)
    door = spec["door"]
    for d in (-1, 0, 1):
        if 0 <= door[1] + d < H:
            zone.collision_layer[door[1] + d][door[0]] = None
        if 0 <= door[0] + d < W:
            zone.collision_layer[door[1]][door[0] + d] = None
    _seal(zone, spec["start"])
    _LP.SKIPPED.clear()
    _props()
    _dress(b, spec)
    SKIPPED.extend((name,) + s for s in _LP.SKIPPED)
    _seal(zone, spec["start"])
    fixed, heroic = [], []
    seen = _reach(zone, spec["start"])
    for out, key in ((fixed, "bosses"), (heroic, "heroic_bosses")):
        for (x, y, n) in spec[key]:
            spot = _nearest_floor(zone, x, y, seen)      # the plan's spot, grown: the nearest floor to it
            if spot is None:
                raise AssertionError((name, "boss with no floor near its spot", n, x, y))
            out.append((spot[0], spot[1], n))
    zone.heroic_boss_positions = heroic
    for (x, y, n) in fixed + heroic:
        BOSSES[n] = (name, x, y)
    final = next(f for f in fixed if f[2] == spec["final"])
    zone.boss_position = final[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    missing = [t for t in fixed + heroic + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(door[0], door[1], "door")] if (t[0], t[1]) not in seen]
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


def build_mouth_baked():
    return build_floor(MOUTH)[0], None


def build_orange_baked():
    return build_floor(ORANGE)[0], None


def build_purple_baked():
    return build_floor(PURPLE)[0], None


def build_inner_baked():
    return build_floor(INNER)[0], None


def trash(name):
    """The plan's packs, grown to the wing's scale."""
    return [[(_s(x), _s(y), m, lvl) for (x, y, m, lvl) in p] for p in _plan_trash(name)]


def _plan_trash(name):
    """Packs of four and five. The Wicked Grotto: the Maraudine who stayed, the satyrs who came down, and the cursed
    growth. Foulspore Cavern: spore, slime and thorn, and the poisoned water's creatures. Earth Song Falls: Theradras's
    own stone children, the lake's crocolisks and Gizlock's diggers."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    if name == ORANGE:
        SC, MR, GS, GT = "Deep Maraudine Stonecaller", "Deep Maraudine Raider", "Grotto Satyr", "Grotto Trickster"
        TL, OS = "Cursed Thornlasher", "Orange Crystal Shardling"
        pack(44, (70, 108, MR), (76, 112, MR), (83, 107, SC), (72, 100, OS))
        pack(44, (40, 98, MR), (35, 104, SC), (42, 92, MR), (34, 90, OS), (44, 98, SC))
        pack(45, (111, 92, TL), (107, 96, TL), (116, 89, OS), (102, 98, TL))
        pack(45, (118, 72, TL), (122, 86, TL), (128, 70, OS), (114, 82, TL), (132, 84, OS))
        pack(45, (70, 76, GS), (78, 74, GT), (84, 78, GS), (74, 82, GS))
        pack(46, (66, 68, GS), (62, 60, GT), (68, 52, GS), (60, 70, GT), (64, 64, GS))
        pack(46, (92, 64, GS), (95, 61, GT), (90, 72, GS), (98, 68, GT))
        pack(46, (50, 72, MR), (46, 74, SC), (54, 72, GT), (42, 78, MR))
        pack(47, (60, 26, TL), (54, 20, GT), (62, 14, TL), (56, 28, GS), (49, 16, TL))
        pack(47, (84, 26, GS), (90, 22, GT), (88, 30, TL), (82, 32, GS))
        pack(45, (16, 53, MR), (28, 54, SC), (18, 42, MR), (28, 44, OS))
        pack(46, (120, 56, GS), (133, 56, GT), (122, 44, GS), (134, 44, GT), (128, 58, GS))
    elif name == PURPLE:
        FC, SS, FO, NS = "Foulspore Creeper", "Spore Shambler", "Foulspore Ooze", "Noxious Slime"
        RB, MT = "Rot Beetle", "Bloated Mire Toad"
        pack(46, (70, 106, SS), (78, 108, SS), (82, 100, RB), (68, 98, RB))
        pack(46, (104, 98, FO), (108, 92, NS), (112, 100, FO), (120, 88, NS), (126, 92, FO))
        pack(47, (128, 104, NS), (122, 108, FO), (132, 98, MT), (118, 100, MT))
        pack(47, (44, 92, FC), (40, 86, FC), (36, 96, RB), (45, 84, FC))
        pack(47, (24, 92, FC), (20, 86, RB), (28, 98, FC), (22, 80, RB), (34, 80, FC))
        pack(48, (70, 68, SS), (80, 70, RB), (76, 58, SS), (68, 60, FO))
        pack(48, (32, 46, FC), (36, 52, SS), (48, 48, FC), (52, 42, SS), (30, 38, FC))
        pack(48, (40, 28, MT), (48, 30, SS), (34, 30, MT), (44, 25, FC))
        pack(49, (96, 38, FO), (102, 44, NS), (92, 30, FO), (100, 22, NS), (108, 44, FO))
        pack(49, (118, 30, SS), (124, 24, NS), (122, 36, RB), (112, 20, SS))
        pack(47, (132, 68, FO), (146, 66, NS), (136, 56, NS), (148, 60, FO))
        pack(48, (68, 26, SS), (82, 24, FC), (70, 17, RB), (80, 30, SS), (76, 28, FC))
    else:
        GD, SG, SH, BH = "Gizlock's Digger", "Theradrim Guardian", "Theradrim Shardling", "Deepstone Behemoth"
        FC, CL = "Falls Crocolisk", "Constrictor Vine"
        pack(49, (78, 132, SH), (84, 124, SH), (92, 132, SG), (88, 136, SH))
        pack(49, (44, 120, GD), (40, 126, GD), (46, 114, GD), (30, 126, GD))
        pack(50, (23, 112, GD), (30, 107, GD), (22, 120, SH), (38, 108, GD), (28, 107, SH))
        pack(50, (126, 112, SG), (130, 118, SH), (144, 108, SH), (134, 120, SG))
        pack(50, (140, 100, BH), (146, 112, SH), (132, 102, SH), (148, 106, SG))
        pack(51, (70, 92, FC), (64, 86, FC), (76, 96, CL), (60, 82, CL))
        pack(51, (104, 92, FC), (110, 86, CL), (98, 96, FC), (114, 80, CL), (102, 84, FC))
        pack(51, (66, 56, SG), (72, 52, SH), (60, 62, CL), (64, 50, SH), (76, 56, SG))
        pack(52, (110, 58, BH), (105, 64, SG), (116, 62, SH), (104, 54, SH))
        pack(52, (74, 28, SG), (96, 28, SG), (79, 34, SH), (92, 34, SH), (86, 38, BH))
        pack(50, (16, 64, SH), (32, 63, SG), (19, 52, SH), (30, 54, BH))
        pack(51, (144, 90, CL), (156, 88, FC), (144, 78, CL), (156, 80, SH), (150, 92, FC))
    return T


def trash_names():
    return {m for f in WINGS for p in trash(f) for (_x, _y, m, _l) in p}


EFFECTS = {
    MOUTH: dict(shade={"layer": "shade_cave_vignette", "strength": 0.24},
                light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.3},
                particles={"sprites": ["p_mote_arcane"], "count": 4, "size": 0.35, "fall": -2, "wind": 0,
                           "sway": 5, "spin": 0}),
    ORANGE: dict(shade={"layer": "shade_cave_vignette", "strength": 0.32},
                 light={"layer": "light_crystal_cave", "strength": 0.18, "breathe": 0.3},
                 particles={"sprites": ["p_ember"], "count": 4, "size": 0.3, "fall": -2, "wind": 0, "sway": 5,
                            "spin": 0}),
    PURPLE: dict(shade={"layer": "shade_cave_vignette", "strength": 0.34},
                 light={"layer": "light_crystal_cave", "strength": 0.2, "breathe": 0.3},
                 particles={"sprites": ["p_spore_fel"], "count": 5, "size": 0.35, "fall": -1, "wind": 1,
                            "sway": 6, "spin": 0}),
    INNER: dict(shade={"layer": "shade_cave_vignette", "strength": 0.26},
                light={"layer": "light_crystal_cave", "strength": 0.22, "breathe": 0.25},
                particles={"sprites": ["p_mote_arcane"], "count": 5, "size": 0.4, "fall": -3, "wind": 0,
                           "sway": 6, "spin": 0}),
}


def generate_floor(name):
    zone, _b = build_floor(name)
    if name != MOUTH:
        from world.dungeon_packs import attach_packs
        avoid = [DOOR[name]] + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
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
        print(f, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions),
              "| heroic", len(z.heroic_boss_positions))
    print("skipped", SKIPPED)
    for f in WINGS:
        z = zs[f]
        bad = [(x, y, m) for p in trash(f) for (x, y, m, _l) in p if not z.is_walkable(x, y)]
        print(f, "packs in rock:", bad)
