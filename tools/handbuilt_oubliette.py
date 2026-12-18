"""
Hand-built THE OUBLIETTE, levels 52-56: the second of Aurelion's three dungeons (project doc
claude/caelora_24_48_brief.md, "Aurelion's three dungeons"; Kyle's pick, 17 Dec 2026). Two floors (Kyle, 17 Dec:
"make bigger dungeons multi-floor"), six bosses and one heroic-only.

The canon: the High Houses' hidden prison under the Council Ring, where the houses put whoever they want forgotten.
The scholar houses kept the Earthborn who woke on sky islands here to be "studied" (sky canon, 20 Nov 2026). An
oubliette is a pit you're dropped into and forgotten, and this one is exactly that: a cell gaol built round the mouth of
a shaft, and at the bottom of the shaft, the Forgetting. Ascendancy agents broke in from outside to free their own and
opened every cell on the way, so the place is mid-breakout. Down at the bottom, the Gnawers have chewed in from below
and found the forgotten.

THE OUBLIETTE (170x130, 52-54), in at the top by the stair beside the Council Hall
    the Receiving Hall ........ where prisoners are signed in
        1 Head Turnkey Jory Crask           keeps the keys, and the cells shut
    the Galleries ............. a walkway all the way round the open shaft, the Oubliette's mouth
    the West Block ............ a comb of cells off one spine, and the Quiet Cell at its far end (heroic only)
        Lieutenant Kessa Marrak             the Breaker-Captain's sister, holding the west block for him
    the East Block, the Breach  a comb of cells, then the hole the Ascendancy blew through the outer wall
        2 Breaker-Captain Isolf Marrak      came in to free the Ascendancy's own, and opened everything
    the Study ................. where the scholar houses "studied" what they kept
        3 Proctor Aldine Sere               the house scholar who studied the Earthborn
    the Chain Lift ............ the cage down the shaft to the floor below
THE OUBLIETTE: THE FORGETTING (170x140, 54-56), the bottom of the shaft
    the Landing -> the Sorting, where the dropped were sorted and stored
        4 The Hollow Warden                 the construct that keeps the forgotten forgotten
    -> the Pit Floor, where everything dropped down the shaft landed -> the Gnawed Warren, south-east
        5 The Bone-Sow                      a Gnawer brood-mother who found the forgotten, and fed on them
    -> back north to the Chamber of Silences
        6 Lord-Keeper Aubrec Thrane         the council's keeper of the Oubliette, who decides who's forgotten
    then the fast exit, one way, back up to the Council Ring

HARD CONTRACTS (world/portal_manager.py)
  the Gaol's DOOR (85,0) <-> Aurelion (115,62), beside the Council Hall; the Gaol's STAIR_DOWN (0,114) <-> the
  Forgetting's STAIR_UP (0,22); the Forgetting's FAST_EXIT (169,26) -> Aurelion
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP

NAME = "The Oubliette"
GAOL = NAME
FORGETTING = "The Oubliette: The Forgetting"
FLOORS = (GAOL, FORGETTING)
REGION = "Aurelion"
BAKED = {GAOL: "assets/tiles/sky/baked_oubliette", FORGETTING: "assets/tiles/sky/baked_oubliette_forgetting"}
DESC = {
    GAOL: "The High Houses' gaol under the Council Ring: cells round the mouth of a shaft, and a study where the scholar "
          "houses kept what they wanted to understand. Every cell door is open now. The Ascendancy blew a hole in the "
          "outer wall to fetch its own and left the rest to run.",
    FORGETTING: "The bottom of the shaft, where the houses dropped whoever they wanted forgotten. It was a store room "
                "once, with a hall for sorting what came down. The Gnawers have since chewed in from below.",
}

DOOR = {GAOL: (85, 0)}
STAIR_DOWN = {GAOL: (0, 114)}
STAIR_UP = {FORGETTING: (0, 22)}
FAST_EXIT = {FORGETTING: (169, 26)}

#: the shaft's mouth on the Gaol: walled off, and baked as a drop
PIT = (63, 47, 107, 79)


def _comb(x_spine, y0, y1, left, right):
    """A cell block: a spine corridor with a cell either side every ten tiles. Returns rooms as rects."""
    out = {}
    for i, y in enumerate(range(y0, y1, 10)):
        if left:
            out[f"cell_l{x_spine}_{i}"] = ("rect", x_spine - 11, y, x_spine - 3, y + 5)
        if right:
            out[f"cell_r{x_spine}_{i}"] = ("rect", x_spine + 3, y, x_spine + 11, y + 5)
    return out


FLOOR = {
    GAOL: dict(
        size=(170, 130), start=(85, 4), levels=(52, 54),
        rooms={
            "The Receiving Hall":  ("rect", 68, 3, 102, 22, 2),
            "The Galleries":       ("rect", 53, 37, 117, 89, 3),
            "The Quiet Cell":      ("rect", 8, 61, 22, 74, 2),
            "The Breach":          ("lobes", [(156, 62, 10, 9), (162, 74, 6, 5), (150, 52, 5, 4)]),
            "The Study":           ("rect", 64, 97, 106, 119, 2),
            "The Chain Lift":      ("rect", 6, 104, 28, 123, 2),
            **_comb(36, 34, 96, True, True),
            **_comb(134, 38, 88, True, True),
        },
        passages=[([(85, 0), (85, 4)], 5),
                  ([(85, 22), (85, 38)], 5),                    # down from the Receiving Hall to the Galleries
                  ([(36, 32), (36, 98)], 4),                    # the West Block's spine
                  ([(36, 50), (54, 50)], 4), ([(36, 78), (54, 78)], 4),
                  ([(22, 67), (36, 67)], 3),                    # the Quiet Cell
                  ([(134, 36), (134, 90)], 4),                  # the East Block's spine
                  ([(116, 63), (134, 63)], 4),
                  ([(134, 62), (148, 62)], 5),                  # through the blown wall
                  ([(85, 88), (85, 98)], 5),                    # down to the Study
                  ([(64, 113), (28, 113)], 4),                  # west to the Chain Lift
                  ([(6, 114), (0, 114)], 4)],                   # the lift down
        cells=[(150, 82, 158, 88), (108, 104, 116, 110), (40, 102, 48, 108)],
        cell_links=[([(156, 78), (154, 82)], 2), ([(106, 107), (108, 107)], 2), ([(36, 98), (44, 102)], 2)],
        pillars=[(74, 8), (94, 8), (74, 16), (94, 16), (72, 102), (96, 102), (72, 112), (96, 112)],
        bosses=[(85, 13, "Head Turnkey Jory Crask"), (157, 63, "Breaker-Captain Isolf Marrak"),
                (85, 108, "Proctor Aldine Sere")],
        heroic_bosses=[(15, 67, "Lieutenant Kessa Marrak")],
        doors=[DOOR[GAOL], STAIR_DOWN[GAOL]],
        dressing=[("cs_notetaking_desk", 78, 18, 3, True), ("ab_officer_chair", 92, 18, 3, True),
                  ("scholo_iron_cage", 70, 6, 3, True), ("scholo_iron_cage", 100, 6, 3, True),
                  ("uc_cage_cell", 26, 36, 3, True), ("rf_shackle_frame", 44, 46, 3, True),
                  ("dh_bedrolls", 26, 56, 2, False), ("na_shackle_stake", 44, 66, 3, True),
                  ("uc_cage_cell", 26, 86, 3, True), ("dh_bedrolls", 44, 86, 2, False),
                  ("na_iron_cage", 128, 40, 3, True), ("rf_shackle_frame", 140, 50, 3, True),
                  ("dh_bedrolls", 128, 70, 2, False), ("ae_rubble", 146, 60, 3, False),
                  ("di_rubble", 160, 56, 3, False), ("az_relic_crate", 164, 70, 3, True),
                  ("ae_rubble", 152, 72, 3, False),
                  ("cs_lab_bench", 70, 100, 3, True), ("cs_specimen_case", 100, 100, 4, True),
                  ("scholo_specimen_jars", 68, 116, 3, True), ("cs_assay_table", 102, 116, 3, True),
                  ("uc_jar_shelf", 78, 100, 3, True), ("ab_interrogation_chair", 92, 116, 3, True),
                  ("cs_scholar_desk", 80, 116, 3, True),
                  ("az_dig_cart", 12, 108, 3, True), ("az_relic_crate", 22, 120, 3, True),
                  ("ab_cage", 14, 64, 3, True)],
    ),
    FORGETTING: dict(
        size=(170, 140), start=(4, 22), levels=(54, 56),
        rooms={
            "The Landing":         ("lobes", [(10, 22, 9, 9), (16, 30, 5, 4)]),
            "The Sorting":         ("rect", 26, 12, 86, 34, 2),
            "The Pit Floor":       ("lobes", [(80, 68, 18, 12), (64, 78, 10, 7), (98, 80, 11, 8), (84, 54, 8, 5)]),
            "The Gnawed Warren":   ("lobes", [(114, 94, 8, 6), (128, 102, 9, 7), (116, 112, 7, 6),
                                              (140, 116, 12, 9), (132, 126, 6, 5)]),
            "The Chamber of Silences": ("rect", 118, 10, 160, 44, 3),
        },
        passages=[([(0, 22), (4, 22)], 4),
                  ([(18, 22), (26, 22)], 5),                    # into the Sorting
                  ([(64, 34), (68, 48), (76, 60)], 5),          # down to the Pit Floor
                  ([(104, 84), (114, 92)], 4),                  # into the warren
                  ([(120, 96), (124, 106)], 3), ([(122, 108), (134, 112)], 3),   # the warren's braids
                  ([(118, 116), (130, 122)], 3),
                  ([(96, 70), (112, 60), (124, 48), (130, 44)], 5),  # back up north to the Chamber
                  ([(160, 26), (169, 26)], 4)],                 # the fast exit
        cells=[(38, 44, 46, 52), (138, 52, 146, 60), (40, 96, 48, 104)],
        cell_links=[([(42, 34), (42, 44)], 2), ([(128, 46), (140, 56)], 2), ([(64, 82), (48, 100)], 2)],
        pillars=[(36, 17), (36, 28), (50, 17), (50, 28), (64, 17), (64, 28), (78, 17), (78, 28),
                 (126, 16), (152, 16), (126, 36), (152, 36)],
        bosses=[(57, 23, "The Hollow Warden"), (141, 116, "The Bone-Sow"), (139, 26, "Lord-Keeper Aubrec Thrane")],
        heroic_bosses=[],
        doors=[STAIR_UP[FORGETTING], FAST_EXIT[FORGETTING]],
        dressing=[("na_sorted_bones", 30, 14, 3, True), ("ab_lectern", 44, 32, 3, True),
                  ("uc_cage_cell", 82, 14, 3, True), ("cs_notetaking_desk", 70, 32, 3, True),
                  ("bones_2", 74, 64, 2, False), ("bone_pile", 86, 74, 3, False), ("bones_3", 62, 80, 2, False),
                  ("uc_bone_heap", 100, 82, 3, True), ("bones_1", 90, 58, 2, False),
                  ("cs_gnawer_burrow", 110, 98, 3, True), ("cs_gnawed_root", 132, 100, 4, True),
                  ("cs_mite_eggs", 146, 122, 3, True), ("cs_gnawed_crystal_boulder", 118, 114, 3, True),
                  ("bones_4", 136, 110, 2, False), ("cs_gnawer_burrow", 130, 128, 3, True),
                  ("sm_lectern", 139, 14, 3, True), ("ab_officer_chair", 130, 30, 3, True),
                  ("cs_scholar_desk", 148, 30, 3, True), ("scholo_iron_cage", 122, 40, 3, True),
                  ("scholo_iron_cage", 156, 40, 3, True)],
    ),
}

def _more_props():
    """The shared prop lookup (tools/handbuilt_lapidary._path) only reads assets/tiles/*/props: this dungeon also uses
    the cave props' bones, Ragefire's shackles and Scholomance's cages and jars."""
    import glob
    import os
    for pat in ("assets/tiles/*/props/*.png", "assets/tiles/cave_props/*.png", "assets/tiles/dungeon_props/*.png",
                "assets/tiles/plaguelands/dungeon_props/*.png"):
        for f in glob.glob(pat):
            _LP._PROP_INDEX.setdefault(os.path.basename(f)[:-4], f)


#: every boss in the run, both floors (tools/build_oubliette_content.py checks it)
BOSSES = {}
SKIPPED = []


def build_floor(name):
    spec = FLOOR[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    if name == GAOL:                                   # the shaft's mouth: nobody walks on it
        x0, y0, x1, y1 = PIT
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                zone.collision_layer[y][x] = "rock"
    for (x, y) in spec["pillars"]:
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    for (dx, dy) in spec["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
        for xx in (dx - 1, dx, dx + 1):
            if 0 <= xx < W:
                zone.collision_layer[dy][xx] = None
    _seal(zone, spec["start"])
    _LP.SKIPPED.clear()
    _more_props()
    _dress(b, spec)
    SKIPPED.extend((name,) + s for s in _LP.SKIPPED)
    _seal(zone, spec["start"])
    fixed, heroic = [], []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((name, "boss standing in rock", n, x, y))
        fixed.append((x, y, n))
    for (x, y, n) in spec["heroic_bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((name, "heroic boss standing in rock", n, x, y))
        heroic.append((x, y, n))
    zone.heroic_boss_positions = heroic
    for (x, y, n) in fixed + heroic:
        BOSSES[n] = (name, x, y)
    zone.boss_position = fixed[-1][:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + heroic + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in spec["doors"]] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
    for rname, r in spec["rooms"].items():
        if rname.startswith("cell_"):
            continue
        if r[0] == "rect":
            _k, x0, y0, x1, y1 = r[:5]
        else:
            x0 = min(cx - rx for (cx, cy, rx, ry) in r[1])
            x1 = max(cx + rx for (cx, cy, rx, ry) in r[1])
            y0 = min(cy - ry for (cx, cy, rx, ry) in r[1])
            y1 = max(cy + ry for (cx, cy, rx, ry) in r[1])
        zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    if name == GAOL:
        zone.add_subzone("The West Block", 22, 32, 30, 68)
        zone.add_subzone("The East Block", 120, 36, 28, 56)
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def build_gaol_baked():
    return build_floor(GAOL)[0], None


def build_forgetting_baked():
    return build_floor(FORGETTING)[0], None


def trash(name):
    """Packs of four and five. Up top: the gaolers holding what's left, the Ascendancy's breakers in the east block, the
    loosed convicts and the Study's staff. Down below: what the Warden keeps, the forgotten, and the Gnawers."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    if name == GAOL:
        TK, GL, CV = "Gaol Turnkey", "Council Gaoler", "Loosed Convict"
        BR, LB = "Ascendancy Breaker", "Ascendancy Lockbreaker"
        AT, SW = "Study Attendant", "Specimen Warden"
        pack(52, (80, 28, TK), (90, 28, GL), (84, 32, TK), (88, 24, GL))
        pack(52, (58, 44, GL), (62, 40, CV), (56, 50, CV), (64, 42, TK), (58, 56, CV))
        pack(53, (36, 42, CV), (34, 48, GL), (38, 58, CV), (34, 62, CV))
        pack(53, (112, 44, BR), (106, 40, LB), (114, 52, BR), (110, 40, LB))
        pack(53, (134, 46, BR), (132, 56, LB), (136, 72, BR), (134, 80, CV), (130, 76, LB))
        pack(54, (60, 84, AT), (70, 86, SW), (100, 84, AT), (110, 82, SW))
        pack(54, (40, 112, AT), (48, 114, SW), (52, 112, AT), (34, 112, SW), (44, 110, AT))
    else:
        HT, SK = "Hollow Turnkey", "Silence-Keeper"
        FG = "Forgotten Prisoner"
        GN, BR = "Gnawer Bonegnasher", "Gnawer Brood-Runner"
        pack(54, (30, 15, HT), (31, 30, FG), (29, 22, FG), (42, 23, HT))
        pack(55, (80, 52, FG), (86, 52, FG), (84, 56, HT), (88, 56, SK))
        pack(55, (72, 70, GN), (80, 66, BR), (88, 72, GN), (78, 76, BR), (94, 78, BR))
        pack(55, (110, 92, GN), (118, 96, BR), (126, 100, GN), (120, 104, BR))
        pack(56, (104, 66, SK), (112, 58, HT), (116, 54, SK), (108, 62, FG))
        pack(56, (124, 18, SK), (154, 20, HT), (128, 40, SK), (150, 40, HT), (136, 36, SK))
    return T


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


EFFECTS = {
    GAOL: dict(shade={"layer": "shade_cave_vignette", "strength": 0.26},
               light={"layer": "light_crystal_cave", "strength": 0.12, "breathe": 0.2},
               particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 0, "sway": 4,
                          "spin": 0}),
    FORGETTING: dict(shade={"layer": "shade_cave_vignette", "strength": 0.34},
                     light={"layer": "light_crystal_cave", "strength": 0.1, "breathe": 0.3},
                     particles={"sprites": ["p_dust_puff"], "count": 3, "size": 0.3, "fall": 2, "wind": 0,
                                "sway": 3, "spin": 0}),
}


def generate_floor(name):
    zone, _b = build_floor(name)
    from world.dungeon_packs import attach_packs
    spec = FLOOR[name]
    avoid = list(spec["doors"]) + [tuple(b[:2]) for b in zone.boss_positions + zone.heroic_boss_positions]
    attach_packs(zone, [_snap(zone, p) for p in trash(name)], avoid=avoid)
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    for k, v in EFFECTS[name].items():
        setattr(zone, k, dict(v))
    return zone


def generate():
    return {f: generate_floor(f) for f in FLOORS}


if __name__ == "__main__":
    zs = build_all()
    for f, z in zs.items():
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(f, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions),
              "| heroic", len(z.heroic_boss_positions))
    print("skipped", SKIPPED)
