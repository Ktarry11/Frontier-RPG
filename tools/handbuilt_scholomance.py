"""
Hand-built Scholomance, the Cult of the Damned's school of necromancy in the crypts under Caer Darrow
(docs/plaguelands_design.md: "Scholomance, classic and full"). Two floors, two maps, one dungeon, levels 56-60.

Kyle, 16 Nov 2026: "Ensure that scholomance and Stratholme live up to their wow parts. Multiple bosses". So this one
breaks the four-to-six rule the way Hearthglen does: it has CLASSIC'S WHOLE ROSTER, thirteen bosses in twelve
fights, in classic's rooms and classic's order (warcraft.wiki.gg's subzone list; the classic guides for who stands
where). Trash is fixed, in packs of four or five. The head token of the T0 set drops here (20% a boss, always from
Gandling). Scourge kills pay the Argent Dawn.

The door is on Caer Darrow in South WPL (tools/handbuilt_wpl_south.LATER_PORTALS, (156,128)).

UPPER SCHOLOMANCE (120x100), 56-58: the school's working floor.
    stair down from Caer Darrow (south) -> the Reliquary -> the Herald's Balcony (east, Kirtonos) -> the Hall of
    Secrets (west, Jandice) -> the Chamber of Summoning -> the Great Ossuary (Rattlegore in the bone pit) -> the
    Viewing Room over it (Marduk and Vectus) -> the Laboratory (Ras Frostwhisper) -> the stair down
        the Herald's Balcony           1 Kirtonos the Herald         a gargoyle on the wing: dives, silences
        the Hall of Secrets            2 Jandice Barov               splits into illusions: find the real one
        the Great Ossuary              3 Rattlegore                  a bone giant: knocks the tank flat
        the Viewing Room               4 Marduk Blackpool            a death knight: shadow and fear
                                       5 Vectus                      a student with a flamethrower: fire on the floor
        the Laboratory                 6 Ras Frostwhisper            a lich: freezes, then shatters

LOWER SCHOLOMANCE (120x100), 58-60: the faculty. A great hall with the masters' rooms round it, classic's six.
    stair from the Laboratory (north) -> the Great Hall -> the Coven, the Shadow Vault, the Hall of the Damned
    (west), the Vault of the Ravenian, the Barov Family Vault (east) -> the Headmaster's Study (south)
        the Coven                      7 Instructor Malicia          calls her students in waves
        the Shadow Vault               8 Doctor Theolen Krastinov    the butcher: bleeds and rends
        the Hall of the Damned         9 Lorekeeper Polkelt          plague and corrosive bile: cleanse
        the Vault of the Ravenian     10 The Ravenian                cleaves the whole front line
        the Barov Family Vault        11 Lord Alexei Barov and Lady Illucia Barov, one fight: he rots, she charms
        the Headmaster's Study        12 Darkmaster Gandling         sends you to a cell and fights you alone

Rebuilt 22 Dec 2026 on tools/cave_kit.py. What you remember: upstairs there's a room of empty chairs facing a window, and the window looks down on the
bone pit. Downstairs it's a classroom. The desks are still in rows, and something's sitting at every one of them.

HARD CONTRACTS (world/portal_manager.py)
  Upper's DOOR (78,127) <-> Western Plaguelands South (156,128); its STAIR_DOWN (130,9) <-> Lower's STAIR_UP (78,4);
  Lower's FAST_EXIT (78,127) -> Western Plaguelands South, past Gandling
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

UPPER, LOWER = "Scholomance", "Scholomance: Lower Halls"
FLOORS = (UPPER, LOWER)
REGION = "Western Plaguelands South"
SLUG = {UPPER: "upper", LOWER: "lower"}
BAKED = {UPPER: "assets/tiles/scholomance/baked_upper", LOWER: "assets/tiles/scholomance/baked_lower"}
DOOR = (78, 127)                      # Upper's south edge; Caer Darrow (156,128) lands here
STAIR_DOWN = (130, 9)                 # Upper's Laboratory -> Lower's stair
STAIR_UP = (78, 4)                    # Lower's stair -> back up to the Laboratory
FAST_EXIT = (78, 127)                 # past Gandling, one way out (Kyle: a fast exit at the end of every multi-tiered dungeon)
DESC = {
    UPPER: "The working floor of the Cult's school under Caer Darrow: the reliquary, the libraries, the bone pit with its viewing room, and the "
           "laboratory where the dead are taught to stand.",
    LOWER: "Scholomance's lower halls. The masters keep their rooms round the great hall, where the desks are still in rows and the class is still "
           "sitting at them, and the Headmaster keeps his study at the end.",
}
EFFECTS = {f: dict(shade={"layer": "shade_cave_vignette", "strength": 0.34}, light={"layer": "light_crystal_cave", "strength": 0.10, "breathe": 0.3},
                   particles={"sprites": ["p_dust_puff"], "count": 4, "size": 0.3, "fall": 1, "wind": 0, "sway": 4, "spin": 0}) for f in FLOORS}
DS, CG, SK, UD, GV = "desolace/ground/ds_", "caelora/ground/cs_", "sky/ground/", "underdark/materials/ud_", "glittervein/_materials/"
_quiet = dict(edge=[], bits=[])


def _ring(prop, h, cx, cy, rx, ry, degs, how="core"):
    return [(prop, round(cx + rx * math.cos(math.radians(d))), round(cy + ry * math.sin(math.radians(d))), h, how) for d in degs]


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


def _line(x0, y0, x1, y1, w=2.0):
    """A straight line on the floor, from one point to another."""
    far = math.hypot(x1 - x0, y1 - y0)
    dx, dy = (y1 - y0) / far * w / 2, -(x1 - x0) / far * w / 2
    return poly((x0 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1 - dx, y1 - dy), (x0 - dx, y0 - dy))


_BOOKS = [("sm_bookshelf", 6), ("bbc_bookshelf", 6), ("scholo_desk", 4), ("sm_bookshelf", 6)]
_DEAD = [("scholo_iron_cage", 5), ("dw_ossuary", 5), ("skull_pile", 3), ("sm_candelabra", 5)]
PL_, KS = "plaguelands/ground/pl_", "durotar_caves/materials/"          # KS: Kyle's own Scholomance floors
PLANS = {
    UPPER: dict(
        seed=1561, size=(156, 130), door=DOOR, start=(78, 122), more_doors=[STAIR_DOWN],
        rooms={"The Reliquary": room(poly((60, 92), (96, 92), (102, 98), (102, 118), (96, 124), (60, 124), (54, 118), (54, 98)), "flags", edge=[]), "The Herald's Balcony": room(poly((112, 94), (138, 94), (148, 102), (148, 116), (138, 122), (112, 122)), "slab", edge=[]), "Hall of Secrets": room(rect(6, 84, 48, 122, 4), "boards", edge=_BOOKS), "Chamber of Summoning": room(poly((18, 38), (38, 38), (48, 47), (48, 66), (38, 75), (18, 75), (8, 66), (8, 47)), "slab", edge=[]),
               "The Great Ossuary": room(lobes((79, 60, 26, 23)), "bone", edge=[("dw_ossuary", 6), ("dw_bone_heap", 4), ("dw_ossuary", 6), ("uc_bone_heap", 4)]), "The Viewing Room": room(rect(113, 40, 150, 82, 4), "boards", edge=[]), "The Laboratory": room(rect(52, 5, 146, 29, 4), "grate", edge=[("scholo_specimen_jars", 5), ("scholo_alchemy_table", 4), ("scholo_iron_cage", 5), ("dw_vial_rack", 4)]),
               "_pit": room(lobes((79, 60, 12, 10)), "pit", **_quiet), "_run": room(rect(75, 88, 81, 127, 0), "carpet", **_quiet), "_circ": room(lobes((28, 57, 10, 9)), "rune", **_quiet), "_glass": room(rect(106, 52, 113, 70, 0), "glass", **_quiet),
               "_c1": room(rect(3, 24, 14, 32, 2), "slab", **_quiet), "_c2": room(rect(144, 84, 153, 90, 1), "slab", **_quiet), "_c3": room(rect(20, 6, 32, 15, 2), "flags", **_quiet)},
        links=[([(78, 124), (78, 127)], 9, "flags"), ([(98, 108), (116, 108)], 9, "flags"), ([(58, 104), (44, 104)], 9, "flags"), ([(28, 88), (28, 70)], 9, "flags"), ([(44, 57), (58, 59)], 9, "slab"), ([(78, 96), (78, 78)], 10, "flags"), ([(98, 74), (118, 78)], 8, "slab"), ([(79, 42), (79, 24)], 10, "slab"), ([(136, 44), (136, 24)], 8, "slab"), ([(130, 12), (130, 9)], 7, "grate"), ([(14, 46), (9, 28)], 5, "slab"), ([(146, 78), (148, 87)], 5, "slab"), ([(56, 14), (28, 11)], 5, "flags")],
        solid_floors=("glass",), glows=[("rune", (170, 100, 255), 2.4, .30), ("glass", (150, 180, 230), 2.0, .22)],
        floors={"flags": (KS + "scholo_flag_dgsl", .86), "slab": (KS + "scholo_crypt_dgsl", .92), "boards": (KS + "mh_library_dgsl", .84), "bone": (KS + "scholo_ossuary_dgsl", .86), "pit": ("deadwind/ground/dw_bone_crust", .84), "grate": (PL_ + "ash_soil", 1.05), "carpet": (CG + "carpet_silver", .62), "rune": (PL_ + "scourge_slab", 1.1), "glass": (SK + "ae_crystal_stone", .80)}, walls={"wall": (KS + "scholo_wall_dgsl", .62)}, cfg=dict(ao=0.42, lip_col=(0.60, 0.58, 0.60), deep_dark=0.42, foam_col=(150, 160, 185)),
        bosses=[(132, 108, "Kirtonos the Herald"), (22, 104, "Jandice Barov"), (79, 60, "Rattlegore"), (126, 56, "Marduk Blackpool"), (138, 56, "Vectus"), (100, 16, "Ras Frostwhisper")], final="Ras Frostwhisper", chests=[(8, 27), (149, 87), (25, 10)],
        dressing=[("hg_reliquary", 66, 98, 7, "core"), ("hg_reliquary", 90, 98, 7, "core"), *_rows("sm_stone_column", 7, (62, 94), (108, 119)), ("sm_altar", 70, 104, 5, "core"), ("sm_candelabra", 87, 104, 5, "core"), ("rf_sacrificial_altar", 140, 102, 6, "core"), *_rows("dw_rotted_angel", 7, (120, 142), (117,)), ("dw_rotted_angel", 120, 99, 7, "core"), ("scholo_ritual_stone", 28, 57, 7, False), *_ring("sm_candelabra", 5, 28, 56, 14, 12, (0, 60, 120, 180, 240, 300)),
                  ("dw_bone_rock", 72, 56, 6, "core"), ("dw_many_ribs", 88, 55, 7, "core"), *_ring("dw_iron_fence", 4, 79, 62, 15, 13, (20, 160, 200, 340)), *_rows("sm_pew", 4, (122, 132, 142), (66, 72)), ("sm_lectern", 118, 48, 5, "core"), ("scholo_desk", 144, 48, 5, "core"), ("sm_bookshelf", 124, 44, 6, "core"), ("sm_bookshelf", 146, 62, 6, "core"), *_rows("scholo_golem_table", 5, (66, 90, 112), (22,)), ("dw_containment_spire", 100, 10, 7, "core"), ("dw_laboratory", 78, 11, 7, "core"), ("dw_copper_still", 122, 11, 6, "core"), ("scholo_desk", 14, 104, 4, "core"), ("sm_lectern", 34, 96, 5, "core")],
        bits=[("skull_pile", 2), ("bones_1", 1)]),
    LOWER: dict(
        seed=1581, size=(156, 130), door=STAIR_UP, start=(78, 9), more_doors=[FAST_EXIT],
        rooms={"The Stairwell": room(rect(64, 3, 92, 20, 3), "flags", edge=[]), "The Great Hall": room(rect(48, 32, 108, 88, 5), "flags", edge=[]), "The Coven": room(rect(4, 26, 40, 50, 3), "boards", edge=_BOOKS), "The Shadow Vault": room(poly((8, 58), (36, 58), (40, 62), (40, 80), (36, 84), (8, 84), (4, 80), (4, 62)), "blood", edge=[]), "Hall of the Damned": room(rect(4, 92, 42, 124, 4), "slab", edge=_BOOKS), "Vault of the Ravenian": room(poly((122, 24), (146, 24), (152, 30), (152, 46), (146, 52), (122, 52), (116, 46), (116, 30)), "bone", edge=_DEAD),
               "Barov Family Vault": room(rect(116, 62, 153, 92, 4), "carpetf", edge=[]), "The Headmaster's Study": room(poly((60, 98), (96, 98), (102, 104), (102, 119), (96, 125), (60, 125), (54, 119), (54, 104)), "boards", edge=[]), "_run": room(rect(75, 12, 81, 104, 0), "carpet", **_quiet), "_rug": room(rect(66, 106, 90, 120, 2), "carpetf", **_quiet), "_well": room(lobes((22, 71, 7, 5)), "gore", **_quiet),
               "_c1": room(rect(140, 100, 151, 109, 2), "slab", **_quiet), "_c2": room(rect(4, 6, 15, 15, 2), "slab", **_quiet), "_c3": room(rect(108, 6, 119, 15, 2), "slab", **_quiet)},
        links=[([(78, 16), (78, 38)], 11, "flags"), ([(52, 40), (36, 40)], 8, "flags"), ([(52, 70), (36, 70)], 8, "flags"), ([(56, 84), (56, 94), (40, 106)], 8, "flags"), ([(104, 40), (120, 40)], 8, "flags"), ([(104, 76), (120, 76)], 8, "flags"), ([(78, 84), (78, 104)], 11, "flags"), ([(78, 122), (78, 127)], 7, "boards"), ([(142, 88), (145, 104)], 5, "slab"), ([(10, 30), (9, 12)], 5, "slab"), ([(122, 28), (113, 11)], 5, "slab")],
        solid_floors=("gore",), glows=[("gore", (220, 60, 50), 1.8, .20)],
        floors={"flags": (KS + "scholo_flag_dgsl", .86), "slab": (KS + "scholo_crypt_dgsl", .92), "boards": (KS + "mh_library_dgsl", .84), "bone": (KS + "scholo_ossuary_dgsl", .86), "blood": (PL_ + "corpse_pit", 1.15), "gore": ("deadwind/ground/dw_rust_water", .80), "carpet": (CG + "carpet_silver", .62), "carpetf": ("frontier_town/interiors/floor_carpet_red", .58)}, walls={"wall": (KS + "scholo_wall_dgsl", .62)}, cfg=dict(ao=0.42, lip_col=(0.60, 0.58, 0.60), deep_dark=0.42, foam_col=(150, 90, 80)),
        bosses=[(20, 38, "Instructor Malicia"), (22, 78, "Doctor Theolen Krastinov"), (22, 108, "Lorekeeper Polkelt"), (134, 38, "The Ravenian"), (130, 76, "Lord Alexei Barov"), (78, 114, "Darkmaster Gandling")], final="Darkmaster Gandling", pack={"Lord Alexei Barov": [(138, 76, "Lady Illucia Barov")]}, chests=[(145, 104), (9, 10), (113, 10)],
        dressing=[*_rows("sm_candelabra", 5, (69, 87), (8,)), *_rows("sm_stone_column", 7, (52, 104), (37, 52, 64, 83)),
                  # the class: desks in rows, and what's left of the students at them
                  *_rows("scholo_desk", 4, (60, 68, 88, 96), (48, 58, 68)), *_rows("skull_pile", 2, (60, 68, 88, 96), (51, 61, 71)), ("sm_lectern", 70, 80, 5, "core"), ("cs_chalkboard", 86, 81, 6, "core"),
                  ("dw_candle_shrine", 20, 30, 5, "core"), ("rf_tool_rack", 10, 63, 5, "core"), ("dw_exam_table", 32, 64, 5, "core"), ("rf_shackle_frame", 10, 78, 5, "core"), ("dw_exam_table", 32, 78, 5, "core"), ("scholo_iron_cage", 22, 62, 5, "core"), *_rows("scholo_specimen_jars", 5, (12, 34), (97,)), ("dw_wash_trough", 30, 118, 4, "core"), ("dw_bone_rock", 142, 34, 6, "core"),
                  *_rows("sm_sarcophagus", 6, (122, 147), (68, 86)), ("hg_reliquary", 134, 67, 7, "core"), ("sm_candelabra", 128, 67, 5, "core"), ("sm_candelabra", 140, 67, 5, "core"), ("ab_banquet_table", 134, 87, 6, "core"), ("hg_throne", 78, 101, 7, "core"), *_rows("sm_bookshelf", 7, (62, 94), (102, 121)), ("scholo_desk", 70, 105, 5, "core"), ("scholo_desk", 86, 105, 5, "core"), ("sm_candelabra", 60, 112, 5, "core"), ("sm_candelabra", 97, 112, 5, "core")],
        bits=[("bones_3", 1)]),
}
PACKS = {
    UPPER: [
            (56, [(74, 113, "Scholomance Student"), (82, 113, "Scholomance Neophyte"), (78, 110, "Scholomance Student")]),
            (56, [(60, 113, "Plagued Hatchling"), (64, 111, "Plagued Hatchling")]),
            (56, [(96, 113, "Plagued Hatchling"), (92, 111, "Plagued Hatchling")]),
            (57, [(114, 111, "Scholomance Necrolyte"), (118, 113, "Scholomance Student")]),
            (57, [(36, 112, "Scholomance Neophyte"), (40, 104, "Scholomance Necrolyte")]),
            (57, [(14, 93, "Scholomance Student"), (14, 99, "Scholomance Neophyte")]),
            (57, [(26, 62, "Scholomance Dark Summoner"), (28, 60, "Risen Guard"), (30, 63, "Scholomance Necrolyte")]),
            (57, [(60, 63, "Reanimated Corpse"), (64, 73, "Risen Guard")]),
            (57, [(95, 56, "Reanimated Corpse"), (93, 48, "Necrofiend")]),
            (58, [(133, 73, "Scholomance Dark Summoner"), (127, 63, "Risen Guard")]),
            (58, [(62, 15, "Necrofiend"), (70, 13, "Scholomance Dark Summoner")]),
            (58, [(117, 16, "Risen Guard"), (123, 20, "Scholomance Necrolyte")]),
    ],
    LOWER: [
            (58, [(74, 16, "Spectral Tutor"), (82, 16, "Spectral Researcher")]),
            (58, [(74, 28, "Risen Construct"), (82, 28, "Bone Minion")]),
            (58, [(56, 40, "Scholomance Necromancer"), (60, 44, "Risen Aberration")]),
            (58, [(100, 40, "Spectral Researcher"), (96, 44, "Scholomance Necromancer")]),
            (59, [(55, 76, "Risen Construct"), (61, 80, "Spectral Tutor")]),
            (59, [(101, 76, "Risen Aberration"), (95, 80, "Bone Minion")]),
            (59, [(33, 43, "Scholomance Necromancer"), (27, 45, "Spectral Tutor")]),
            (59, [(17, 73, "Risen Aberration"), (11, 71, "Bone Minion")]),
            (59, [(37, 109, "Unstable Corpse"), (31, 111, "Unstable Corpse")]),
            (59, [(123, 46, "Risen Construct"), (129, 42, "Spectral Researcher")]),
            (60, [(121, 82, "Spectral Tutor"), (127, 82, "Scholomance Necromancer")]),
            (60, [(58, 116, "Risen Construct"), (66, 116, "Scholomance Necromancer")]),
    ],
}
for _n, _p in PLANS.items():
    _p.update(region=REGION, slug=SLUG[_n], baked=BAKED[_n], desc=DESC[_n], effects=EFFECTS[_n], packs=PACKS[_n])
KIT = CaveKit("scholomance", PLANS)
SKIPPED = KIT.E.SKIPPED
#: the shape the content builder and the quests read: the bosses all have to die, and the trash is by the pack
FLOOR = {n: dict(p, bosses=[(x, y, b, True) for (x, y, b) in p["bosses"]], pack=p.get("pack", {}),
                 trash=[[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in p["packs"]]) for n, p in PLANS.items()}
BOSSES = KIT.BOSSES

def build_floor(name):
    zone, b = KIT.build(name)
    return zone, b


def build_all():
    SKIPPED.clear()
    return {f: build_floor(f)[0] for f in FLOORS}


def generate_floor(name):
    zone = KIT.generate(name)
    zone.boss_pack = {k: list(v) for k, v in FLOOR[name]["pack"].items()}      # the Barovs: one fight
    return zone


def trash(name):
    """The packs as (x, y, creature, level)."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLANS[name]["packs"]]


def trash_names():
    return {m for f in FLOORS for p in trash(f) for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    for n in PLANS:
        z = KIT.generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED if k[0] == n])
