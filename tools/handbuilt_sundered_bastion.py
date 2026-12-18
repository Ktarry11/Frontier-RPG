"""
Hand-built THE SUNDERED BASTION, levels 39-43: the Veyrward March's dungeon, two wings, filling Caelora's 40-42 gap
(Kyle, 17 Dec 2026: "Gap first", "The fallen bastion", "Two wings").

The canon: the wall's south bastion broke off when the Veyr took its undercroft, and dropped a hand's width below the
rest of the wall. Ysolde's people took the Undercroft back (the March's story cave, 38-39) and stand on the bastion
again, but not in its keep. When the bastion broke, its own garrison was sealed inside, and they've held the keep all
season against everyone, Veyr and Wardenrise alike, sure that Ysolde left them to die. Underneath, in the footings,
is why it broke: the Ascendancy's engineers cut them, to drop the bastion before the Veyr could use it, and never
told the wall.

THE SUNDERED BASTION: THE KEEP (160x130, 39-41), in at the bastion's north end
    the Gatehouse ............. 1 Sergeant-at-Arms Brunn Halloway      holds the gate against the wall it belongs to
    the Bailey ................ the yard, split by the Sundering, crossed only by the Span
    the Kennels, the Stores ... 2 Quartermaster Wynne Harrow           has rationed a garrison for a season
    the Chapel Tower .......... Brother Anselm Croy (heroic only)      keeps the infirmary nobody leaves
    the Great Hall
    the Broken Tower .......... 3 Skyreaver Talvesh                    a Veyr war-chief who came in with the fall
    the Solar ................. 4 Castellan Odo Brevard                the bastion's commander, who won't surrender
                                then the fast exit, east, out onto the bastion
THE SUNDERED BASTION: THE FOOTINGS (150x150, 41-43), in by the stair at the bastion's middle
    the Stair Foot -> the Sappers' Gallery
                                1 Chief Sapper Maudie Renn             still cutting
    the Cistern ............... 2 The Cistern Keeper                   what the flooded cistern woke
    the Brink ................. the ledge along the open crack; the Windward Ledge beyond it
                                The Wind in the Crack (heroic only)
    the Keystone Vault ........ 3 The Cracked Keystone                 the bastion's own anchor stone, split and angry
    the Demolition Works ...... 4 Engineer-Commander Lysander Quell    who gave the order
                                then the fast exit, east, out past the crack

HARD CONTRACTS (world/portal_manager.py)
  the Keep's DOOR (80,0) <-> the March (139,150); the Keep's FAST_EXIT (159,118) -> the March
  the Footings' DOOR (75,0) <-> the March (131,178); the Footings' FAST_EXIT (149,128) -> the March
The wings are separate runs: no portal joins them.
"""
from world.tilemap import Tilemap
from tools.dungeon_builder import Builder
from tools.handbuilt_lapidary import _path, _shape, _reach, _seal, _dress, _snap  # noqa: F401 (shared helpers)
from tools import handbuilt_lapidary as _LP
from tools.handbuilt_oubliette import _more_props

NAME = "The Sundered Bastion"
KEEP = "The Sundered Bastion: The Keep"
FOOTINGS = "The Sundered Bastion: The Footings"
FLOORS = (KEEP, FOOTINGS)
REGION = "The Veyrward March"
BAKED = {KEEP: "assets/tiles/sky/baked_sundered_keep", FOOTINGS: "assets/tiles/sky/baked_sundered_footings"}
DESC = {
    KEEP: "The south bastion's keep, sealed since the bastion broke off the wall. A crack runs right through it, and the "
          "garrison that was shut in with it has held it all season against everyone who came.",
    FOOTINGS: "The footings the whole bastion stands on: great square piers, a flooded cistern, and the vault where its "
              "anchor stone sits. The stone is split, and the piers on the east side are cut clean through.",
}

DOOR = {KEEP: (80, 0), FOOTINGS: (75, 0)}
FAST_EXIT = {KEEP: (159, 118), FOOTINGS: (149, 128)}

#: the Sundering in the Keep: where the crack runs, baked as a drop. Walls already, apart from the Span at x 78-82
CRACK = [(36, 63, 56, 69), (54, 65, 77, 73), (83, 64, 102, 71), (100, 61, 124, 67)]
SPAN = (77, 58, 83, 82)
#: the crack in the Footings, east: the cut piers and the open sky under the bastion
OPEN_CRACK = (121, 52, 149, 112)


def _grid(xs, ys):
    return [(x, y) for x in xs for y in ys]


FLOOR = {
    KEEP: dict(
        size=(160, 130), start=(80, 4), levels=(39, 41),
        rooms={
            "The Gatehouse":    ("rect", 62, 3, 98, 20, 2),
            "The Bailey":       ("rect", 36, 30, 124, 58, 3),
            "The Kennels":      ("rect", 6, 32, 30, 52, 2),
            "The Stores":       ("rect", 6, 62, 32, 86, 2),
            "The Chapel Tower": ("rect", 132, 18, 154, 40, 5),
            "The Great Hall":   ("rect", 46, 82, 114, 104, 2),
            "The Broken Tower": ("rect", 126, 72, 152, 100, 4),
            "The Solar":        ("rect", 62, 112, 98, 126, 2),
        },
        passages=[([(80, 0), (80, 4)], 5),
                  ([(80, 20), (80, 31)], 5),                    # the gate passage into the Bailey
                  ([(36, 42), (30, 42)], 4),                    # west to the Kennels
                  ([(18, 52), (18, 62)], 4),                    # the Kennels to the Stores
                  ([(32, 80), (40, 90), (46, 90)], 4),          # the Stores to the Great Hall
                  ([(80, 58), (80, 82)], 4),                    # the Span, over the Sundering
                  ([(124, 36), (132, 30)], 4),                  # the Chapel Tower's stair
                  ([(114, 88), (126, 86)], 4),                  # the Great Hall to the Broken Tower
                  ([(138, 72), (138, 58), (124, 50)], 3),       # the Broken Tower's back way to the Bailey
                  ([(80, 104), (80, 112)], 5),                  # up to the Solar
                  ([(98, 118), (159, 118)], 4)],                # the fast exit
        cells=[(10, 92, 18, 98), (116, 108, 124, 114), (140, 46, 148, 54)],
        cell_links=[([(14, 86), (14, 92)], 2), ([(110, 104), (118, 108)], 2), ([(140, 58), (144, 54)], 2)],
        pillars=_grid((54, 66, 94, 106), (86, 98)) + [(68, 8), (90, 8)],
        bosses=[(80, 12, "Sergeant-at-Arms Brunn Halloway"), (19, 74, "Quartermaster Wynne Harrow"),
                (139, 86, "Skyreaver Talvesh"), (80, 119, "Castellan Odo Brevard")],
        heroic_bosses=[(143, 29, "Brother Anselm Croy")],
        doors=[DOOR[KEEP], FAST_EXIT[KEEP]],
        dressing=[("uf_shield_rack", 66, 4, 3, True), ("ab_lance_rack", 94, 4, 3, True),
                  ("tiragarde_barrel_crate_cluster", 64, 16, 3, True), ("war_banner", 96, 16, 3, True),
                  ("tiragarde_rubble_pile", 44, 34, 3, False), ("sm_weapon_rack", 60, 32, 3, True),
                  ("dh_bedrolls", 92, 34, 2, False), ("dh_camp_hearth", 70, 46, 3, True),
                  ("tiragarde_rubble_beam", 116, 54, 3, False), ("ab_knight_statue", 118, 34, 3, True),
                  ("tiragarde_scaffold", 42, 52, 4, True), ("sm_supply_crates", 88, 52, 3, True),
                  ("ab_war_table", 98, 36, 3, True), ("dh_bedrolls", 74, 36, 2, False),
                  ("tiragarde_banner_pole", 62, 54, 3, True), ("dh_weapon_rack", 112, 40, 3, True),
                  ("kennel_cage_empty", 8, 34, 3, True), ("kennel_cage_worg", 26, 34, 3, True),
                  ("hg_kennel", 8, 48, 3, True), ("bones_2", 22, 46, 2, False),
                  ("crate_stack", 8, 64, 3, True), ("dh_barrels", 28, 64, 3, True), ("mail_sacks", 8, 82, 2, False),
                  ("goods_table", 26, 82, 3, True), ("sm_supply_crates", 14, 70, 3, True),
                  ("sm_pew", 136, 22, 3, True), ("sm_altar", 143, 20, 3, True), ("sm_pew", 148, 34, 3, True),
                  ("wm_bunks", 136, 34, 3, True),
                  ("banquet_table", 74, 90, 3, True), ("ab_banquet_table", 84, 96, 3, True),
                  ("uc_royal_banner", 50, 84, 3, True), ("uc_royal_banner", 110, 84, 3, True),
                  ("dh_camp_hearth", 60, 92, 3, True),
                  ("tiragarde_rubble_pile", 130, 76, 3, False), ("bbc_rubble", 148, 92, 3, False),
                  ("vy_rune_pillar_broken", 146, 76, 3, True), ("na_torn_banner", 130, 96, 3, True),
                  ("hg_war_table", 72, 114, 3, True), ("hg_throne", 80, 113, 3, True),
                  ("tiragarde_war_table", 90, 122, 3, True), ("ab_officer_chair", 66, 122, 3, True),
                  ("coin_chest", 94, 114, 2, True)],
    ),
    FOOTINGS: dict(
        size=(150, 150), start=(75, 4), levels=(41, 43),
        rooms={
            "The Stair Foot":         ("rect", 60, 3, 90, 16, 2),
            "The Sappers' Gallery":   ("rect", 14, 24, 134, 46, 2),
            "The Cistern":            ("rect", 8, 58, 48, 100, 3),
            "The Keystone Vault":     ("rect", 58, 62, 94, 96, 6),
            "The Brink":              ("rect", 104, 58, 118, 104, 1),
            "The Windward Ledge":     ("rect", 120, 74, 134, 88, 2),
            "The Demolition Works":   ("rect", 30, 112, 124, 140, 2),
        },
        passages=[([(75, 0), (75, 4)], 5),
                  ([(75, 16), (75, 25)], 5),                    # down off the stair into the gallery
                  ([(28, 46), (28, 58)], 4),                    # the gallery to the Cistern
                  ([(112, 46), (112, 58)], 4),                  # the gallery to the Brink
                  ([(48, 80), (58, 80)], 4),                    # the Cistern to the Keystone Vault
                  ([(104, 80), (94, 80)], 4),                   # the Brink to the Keystone Vault
                  ([(76, 96), (76, 112)], 5),                   # down to the Demolition Works
                  ([(28, 100), (36, 112)], 3),                  # the Cistern's overflow, a loop to the Works
                  ([(112, 104), (112, 112)], 3),                # the Brink's end, down to the Works
                  ([(118, 81), (120, 81)], 3),                  # out onto the Windward Ledge
                  ([(124, 128), (149, 128)], 4)],               # the fast exit
        cells=[(6, 106, 14, 112), (136, 30, 144, 38), (70, 143, 80, 148)],
        cell_links=[([(14, 100), (10, 106)], 2), ([(134, 34), (136, 34)], 2), ([(75, 140), (75, 143)], 2)],
        pillars=_grid(range(26, 123, 12), (28, 40)) + _grid((16, 38), (66, 90)) + _grid((44, 108), (118, 132)),
        bosses=[(74, 35, "Chief Sapper Maudie Renn"), (28, 79, "The Cistern Keeper"),
                (76, 79, "The Cracked Keystone"), (77, 126, "Engineer-Commander Lysander Quell")],
        heroic_bosses=[(127, 81, "The Wind in the Crack")],
        doors=[DOOR[FOOTINGS], FAST_EXIT[FOOTINGS]],
        dressing=[("st_powder_kegs", 64, 6, 3, True), ("gz_shaft_winch", 86, 6, 3, True),
                  ("gob_dynamite_crate", 18, 26, 3, True), ("st_powder_kegs", 46, 42, 3, True),
                  ("na_tool_table", 56, 26, 3, True), ("gob_explosive_barrels", 92, 42, 3, True),
                  ("wm_dig_scaffold", 128, 26, 3, True), ("rf_tool_rack", 104, 26, 3, True),
                  ("cs_pump_stone", 12, 60, 3, True), ("uc_pipe_cluster", 44, 60, 3, True),
                  ("kf_air_pump", 44, 96, 3, True),
                  ("cracked_pillar", 62, 66, 3, True), ("cracked_pillar", 90, 66, 3, True),
                  ("cs_wellstone_cracked", 76, 70, 4, True), ("ud_masonry_rubble", 62, 92, 3, False),
                  ("gz_cave_in_rubble", 88, 92, 3, False),
                  ("tiragarde_rubble_beam", 106, 62, 3, False), ("sk_sky_chain", 116, 70, 3, True),
                  ("rf_fallen_pillar", 108, 100, 3, False), ("wm_broken_winch", 130, 76, 3, True),
                  ("ff_command_table", 70, 116, 3, True), ("uf_blueprint_lectern", 84, 116, 3, True),
                  ("gob_dynamite_crate", 34, 114, 3, True), ("st_powder_kegs", 34, 136, 3, True),
                  ("na_cable_winch", 120, 114, 3, True), ("gob_explosive_barrels", 120, 136, 3, True),
                  ("na_drafting_table", 60, 136, 3, True), ("na_gear_crate", 94, 136, 3, True),
                  ("sn_scaffold", 46, 126, 4, True), ("na_cable_winch", 104, 128, 3, True),
                  ("st_powder_kegs", 86, 132, 3, True), ("gz_tool_rack", 66, 128, 3, True),
                  ("na_scaffold_tower", 22, 36, 4, True), ("gob_dynamite_crate", 122, 34, 3, True)],
    ),
}

#: every boss in both wings (tools/build_sundered_bastion_content.py checks it)
BOSSES = {}
SKIPPED = []


def _rock_rect(zone, x0, y0, x1, y1, keep=None):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if keep and keep[0] <= x <= keep[2] and keep[1] <= y <= keep[3]:
                continue
            zone.collision_layer[y][x] = "rock"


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
    if name == KEEP:                                   # the Sundering: nobody walks in it but on the Span
        for r in CRACK:
            _rock_rect(zone, *r, keep=SPAN)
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
        _k, x0, y0, x1, y1 = r[:5]
        zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    return zone, b


def build_all():
    BOSSES.clear()
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def build_keep_baked():
    return build_floor(KEEP)[0], None


def build_footings_baked():
    return build_floor(FOOTINGS)[0], None


def trash(name):
    """Packs of four and five. The Keep: the garrison that held it, its hounds and hedge-priests, and the Veyr who came
    in with the fall. The Footings: the Ascendancy's sappers still at work, what the cistern woke, the loose stone of
    the cut piers, and the shrikes that come in through the crack."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    if name == KEEP:
        BH, HC, WH = "Bastion Holdout", "Holdout Crossbowman", "Hungry War-Hound"
        HP, TV = "Holdout Hedge-Priest", "Trapped Veyr Raider"
        pack(39, (50, 36, BH), (56, 40, HC), (48, 46, BH), (58, 50, HC))
        pack(39, (104, 38, BH), (110, 44, WH), (100, 50, HC), (114, 52, WH), (106, 48, BH))
        pack(40, (12, 40, WH), (20, 40, WH), (14, 44, BH), (24, 48, WH))
        pack(40, (58, 92, BH), (62, 90, HP), (58, 101, HC), (50, 94, HP))
        pack(40, (130, 78, TV), (136, 76, TV), (146, 80, TV), (148, 86, TV))
        pack(41, (98, 92, BH), (104, 90, HP), (100, 101, HC), (110, 95, BH))
    else:
        AS, AD, CS = "Ascendancy Sapper", "Ascendancy Demolitionist", "Cistern Seep"
        FG, WS = "Footing Golem", "Wind Shrike"
        pack(41, (22, 32, AS), (30, 35, AD), (20, 42, AS), (34, 37, AS))
        pack(41, (96, 33, AS), (104, 36, AD), (108, 32, AS), (116, 36, AD), (101, 43, AS))
        pack(42, (14, 72, CS), (22, 64, CS), (40, 72, CS), (32, 94, FG))
        pack(42, (108, 64, WS), (113, 70, WS), (108, 96, FG), (114, 100, WS))
        pack(42, (66, 68, FG), (86, 68, FG), (66, 90, CS), (86, 90, FG))
        pack(43, (40, 117, AS), (50, 124, AD), (40, 133, AS), (56, 136, AD), (60, 116, AS))
        pack(43, (100, 116, AD), (110, 124, AS), (98, 134, FG), (114, 136, AS))
    return T


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


EFFECTS = {
    KEEP: dict(shade={"layer": "shade_cave_vignette", "strength": 0.22},
               light={"layer": "light_crystal_cave", "strength": 0.08, "breathe": 0.2},
               particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 1, "sway": 4,
                          "spin": 0}),
    FOOTINGS: dict(shade={"layer": "shade_cave_vignette", "strength": 0.3},
                   light={"layer": "light_crystal_cave", "strength": 0.12, "breathe": 0.3},
                   particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 2, "wind": 2,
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
    for f, z in zs.items():
        bad = [(x, y, m) for p in trash(f) for (x, y, m, _l) in p if not z.is_walkable(x, y)]
        print(f, "packs in rock:", bad)
