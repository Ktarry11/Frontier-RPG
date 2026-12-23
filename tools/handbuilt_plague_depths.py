"""
Hand-built PLAGUE DEPTHS: the Royal Apothecary Society's old plague vaults beneath the Undercity, where a cabal of Forsaken alchemists is
breeding a plague to overthrow Sylvanas and crown one of their own. Plagueweaver Vex 31, The Infected Noble 32, Plague Keeper Voss 32, Vile Plague
Abomination 33 and Dark Sorcerer Zul'keth 34. Trash 30-32.

The ladder it always was: two sides, the Court on the west and the Laboratory on the east, with three ways across between them, and the Plague
Heart at the top past the Antechamber. You pick a side and it's two bosses either way. It had been small green caves on thin tunnels, and these are
people who build in stone. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: every laboratory's brewing its own colour, violet, red, yellow and green, and the vat in the last room has all four in it.

HARD CONTRACTS (world/portal_manager.py)
  portal (120,205) <-> Undercity Deeps Gate (100,185); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Plague Depths"
REGION = "Undercity"
BAKED = "assets/tiles/plague_depths/baked"
PORTAL = (120, 205)
SLUG = {NAME: "plague_depths"}
DESC = {NAME: "The Royal Apothecary Society's old vaults under the Undercity. There are four laboratories with a vat of something different in each, and at "
              "the far end is the room where somebody's been pouring them together."}
EFFECTS = {}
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


UM = "plaguelands/ground/pl_"
KS = "durotar_caves/materials/"
_LAB = [("uc_alchemy_table", 4), ("uc_jar_shelf", 4), ("uc_copper_still", 5), ("scholo_specimen_jars", 5), ("uc_crate_stack", 4)]
_COURT = [("uc_royal_banner", 6), ("uc_skull_pillar", 7), ("uc_bench", 4), ("uc_lantern_post", 6)]
_MORGUE = [("uc_operating_table", 4), ("uc_coffin_stack", 5), ("uc_bone_heap", 4), ("uc_cage_cell", 5)]
PLANS = {
    NAME: dict(
        seed=1301, size=(240, 220), start=(120, 199),
        rooms={"The Deeps Gate": room(rect(98, 192, 142, 211, 4), "stone", edge=_COURT), "The Outer Cistern": room(poly((70, 158), (170, 158), (182, 168), (182, 182), (170, 190), (70, 190), (58, 182), (58, 168)), "stone", edge=[("uc_skull_pillar", 7), ("uc_pipe_cluster", 5), ("uc_lantern_post", 6)]), "The Weaving Hall": room(rect(14, 120, 80, 154, 5), "stone", edge=_LAB), "The Throne of Rot": room(rect(14, 72, 80, 110, 5), "court", edge=_COURT), "The Blight Archive": room(rect(160, 120, 226, 154, 5), "stone", edge=[("bbc_bookshelf", 6), ("scholo_desk", 4), ("sm_bookshelf", 6), ("uc_lectern", 5)]), "The Vault of Flesh": room(rect(160, 72, 226, 110, 5), "flesh", edge=_MORGUE),
               "The Mid Conduit": room(rect(96, 112, 144, 138, 4), "grate", edge=[]), "The Antechamber": room(rect(88, 56, 152, 82, 4), "stone", edge=_COURT), "The Plague Heart": room(poly((94, 4), (146, 4), (166, 16), (166, 34), (146, 46), (94, 46), (74, 34), (74, 16)), "court", edge=[]), "The Quarantine Ward": room(rect(6, 160, 28, 176, 2), "grate", **_quiet), "The Specimen Cellar": room(rect(212, 160, 234, 176, 2), "grate", **_quiet), "The Overflow Sump": room(lobes((40, 196, 15, 11)), "stone", **_quiet), "The Cadaver Chute": room(lobes((200, 196, 15, 11)), "flesh", **_quiet), "The Alchemist's Closet": room(rect(42, 20, 60, 34, 2), "stone", **_quiet), "The Reagent Stores": room(rect(180, 20, 198, 34, 2), "stone", **_quiet),
               "_cis": room(rect(92, 168, 148, 180, 3), "yellow_green", **_quiet), "_cisb": room(rect(116, 164, 124, 184, 0), "grate", **_quiet), "_vio": room(lobes((46, 134, 12, 8)), "violet", **_quiet), "_red": room(lobes((46, 98, 11, 6)), "red", **_quiet), "_yel": room(lobes((194, 134, 12, 8)), "yellow", **_quiet), "_grn": room(lobes((194, 98, 11, 6)), "green", **_quiet),
               "_h1": room(poly((120, 11), (120, 24), (102, 24), (106, 15)), "violet", **_quiet), "_h2": room(poly((120, 11), (134, 15), (138, 24), (120, 24)), "yellow", **_quiet), "_h3": room(poly((102, 24), (120, 24), (120, 37), (106, 33)), "red", **_quiet), "_h4": room(poly((120, 24), (138, 24), (134, 33), (120, 37)), "green", **_quiet)},
        links=[([(120, 206), (120, 184)], 13, "stone"), ([(66, 164), (50, 148)], 11, "stone"), ([(174, 164), (190, 148)], 11, "stone"), ([(30, 124), (30, 104)], 11, "stone"), ([(210, 124), (210, 104)], 11, "stone"), ([(76, 128), (100, 126)], 10, "grate"), ([(164, 128), (140, 126)], 10, "grate"), ([(76, 80), (92, 70)], 11, "stone"), ([(164, 80), (148, 70)], 11, "stone"), ([(120, 60), (120, 42)], 13, "court"), ([(24, 150), (18, 164)], 8, "stone"), ([(216, 150), (222, 164)], 8, "stone"), ([(66, 184), (50, 194)], 8, "stone"), ([(174, 184), (190, 194)], 8, "stone"), ([(78, 26), (56, 27)], 8, "stone"), ([(162, 26), (184, 27)], 8, "stone")],
        solid_floors=("violet", "red", "yellow", "green", "yellow_green"), glows=[("violet", (180, 90, 255), 3.0, .38), ("red", (255, 70, 60), 3.0, .34), ("yellow", (255, 220, 70), 3.0, .30), ("green", (110, 240, 70), 3.0, .34), ("yellow_green", (170, 220, 80), 2.4, .20)],
        floors={"stone": (KS + "scholo_crypt_dgsl", .84), "court": (KS + "scholo_flag_dgsl", .84), "grate": (UM + "ash_soil", 1.05), "flesh": (UM + "corpse_pit", 1.10), "violet": (DS + "foulspore_poison", .84), "red": ("deadwind/ground/dw_rust_water", 1.30), "yellow": (CG + "sap_glaze", .84), "green": ("deadwind/ground/dw_toxic_water", .84), "yellow_green": (UM + "plague_water", 1.25)}, walls={"wall": (KS + "scholo_wall_dgsl", .56)}, cfg=dict(ao=0.42, lip_col=(0.54, 0.62, 0.50), deep_dark=0.40, foam_col=(190, 210, 150)),
        bosses=[(62, 144, "Plagueweaver Vex"), (46, 84, "The Infected Noble"), (178, 144, "Plague Keeper Voss"), (194, 84, "Vile Plague Abomination"), (120, 42, "Dark Sorcerer Zul'keth")], final="Dark Sorcerer Zul'keth",
        dressing=[*_rows("uc_skull_pillar", 8, (74, 166), (164, 184)), *_rows("uc_plague_vat", 7, (26, 66), (132,)), *_rows("uc_plague_vat", 7, (174, 214), (132,)), ("uc_throne", 46, 78, 8, "core"), ("uc_royal_banner", 36, 78, 7, "core"), ("uc_royal_banner", 56, 78, 7, "core"), ("uc_skull_arch", 194, 77, 8, "core"), *_rows("uc_operating_table", 5, (176, 212), (92, 104)), ("uc_sluice_gate", 46, 124, 6, "core"), ("uc_sluice_gate", 194, 124, 6, "core"), *_rows("uc_pipe_cluster", 6, (86, 154), (14, 36)), *_rows("uc_plague_vat", 8, (96, 144), (12, 38)), ("uc_floor_grate", 120, 118, 5, False), ("uc_floor_grate", 120, 132, 5, False), ("uc_sewer_outlet", 104, 116, 5, "core"), ("uc_sewer_outlet", 136, 116, 5, "core"), *_rows("uc_lantern_post", 6, (106, 134), (196,)), ("uc_cage_cell", 12, 166, 5, "core"), ("uc_jar_shelf", 228, 166, 4, "core"), ("dw_body_sacks", 204, 192, 4, "core"), ("uc_alchemy_table", 48, 25, 4, "core"), ("uc_crate_stack", 192, 25, 4, "core")],
        bits=[("bones_2", 1), ("skull_pile", 1)]),
}

CHESTS = [(120, 174), (120, 174), (45, 21), (183, 21), (141, 57), (114, 78), (185, 73), (17, 160), (216, 160), (166, 121), (35, 187)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (30, [(120, 174, "Plague Spore"), (118, 174, "Rot Worm"), (120, 172, "Rot Worm"), (120, 176, "Plagued Rat"), (122, 174, "Plagued Rat")]),
        (30, [(66, 164, "Plagued Hound"), (64, 164, "Plagued Hound"), (66, 162, "Plague Zombie"), (66, 166, "Rot Worm"), (68, 164, "Plague Zombie")]),
        (30, [(174, 165, "Plagued Hound"), (172, 165, "Plague Spore"), (174, 166, "Plague Spore"), (172, 166, "Blight Cultist", 31), (172, 163, "Rot Worm")]),
        (30, [(85, 177, "Forsaken Traitor"), (85, 175, "Plagued Rat"), (86, 177, "Forsaken Traitor"), (83, 175, "Plagued Rat"), (86, 175, "Plagued Rat")]),
        (31, [(210, 120, "Blight Cultist"), (208, 120, "Plague Surgeon"), (210, 118, "Plague Surgeon"), (210, 122, "Plagued Hound"), (212, 120, "Failed Experiment")]),
        (31, [(30, 120, "Forsaken Traitor"), (28, 120, "Plague Zombie"), (30, 118, "Forsaken Traitor"), (30, 122, "Plague Zombie"), (32, 120, "Blighted Courtier")]),
        (31, [(75, 129, "Plague Zombie"), (73, 129, "Rot Worm"), (75, 130, "Plague Spore", 30), (73, 127, "Plague Spore"), (73, 130, "Blighted Courtier")]),
        (31, [(75, 79, "Plague Zombie"), (73, 79, "Forsaken Traitor"), (75, 77, "Forsaken Traitor"), (75, 81, "Blighted Courtier", 32), (77, 79, "Infected Retainer")]),
        (32, [(163, 79, "Blight Cultist"), (161, 79, "Failed Experiment"), (163, 77, "Plague Abomination"), (163, 81, "Plague Abomination"), (165, 79, "Failed Experiment")]),
        (31, [(24, 83, "Infected Retainer"), (22, 83, "Forsaken Witch"), (24, 81, "Infected Retainer"), (24, 85, "Plague Zombie"), (26, 83, "Forsaken Witch")]),
        (32, [(207, 83, "Failed Experiment"), (205, 83, "Plague Surgeon"), (207, 81, "Plague Surgeon"), (207, 85, "Failed Experiment"), (209, 83, "Plague Abomination")]),
        (31, [(112, 119, "Plagued Hound"), (111, 119, "Plagued Hound"), (112, 117, "Rot Worm"), (114, 118, "Failed Experiment"), (111, 117, "Plague Surgeon")]),
        (32, [(64, 99, "Infected Retainer"), (63, 99, "Forsaken Witch"), (64, 97, "Infected Retainer"), (64, 101, "Blighted Courtier", 31)]),
        (32, [(178, 98, "Plague Surgeon"), (178, 96, "Plague Abomination"), (180, 98, "Failed Experiment"), (176, 97, "Blight Cultist")]),
        (32, [(119, 56, "Blighted Courtier"), (117, 56, "Infected Retainer"), (119, 54, "Plague Abomination"), (119, 58, "Blight Cultist"), (121, 56, "Failed Experiment")]),
        (32, [(94, 66, "Plague Abomination"), (93, 66, "Plague Abomination"), (94, 68, "Forsaken Witch"), (96, 66, "Blight Cultist"), (93, 68, "Plague Surgeon")]),
        (32, [(91, 19, "Forsaken Witch"), (89, 19, "Plague Surgeon"), (91, 17, "Forsaken Witch"), (91, 21, "Blight Cultist"), (93, 19, "Plague Abomination")]),
        (32, [(143, 19, "Blight Cultist"), (141, 19, "Plague Abomination"), (143, 17, "Plague Surgeon"), (143, 21, "Failed Experiment"), (145, 19, "Blight Cultist")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(240, 220))
KIT = CaveKit("plague_depths", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_plague_depths():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_plague_depths()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
