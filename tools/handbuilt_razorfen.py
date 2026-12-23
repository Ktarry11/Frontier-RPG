"""
Hand-built RAZORFEN KRAUL: the quilboar thorn-warren under the Southern Barrens. Roogug 28, Aggem Thorncurse 30, Death Speaker Jargba 30, Overlord
Ramtusk 32, Agathelos the Raging 32 and Charlga Razorflank 34; three rares; trash 25-31.

The way in runs north through the Bramble Fork and the Thorn Court to the Boar Pens, where Ramtusk is. Aggem's Pen and Jargba's Chamber stand
either side with a way round through each, Roogug's Platform is off the first fork, and Agathelos's Pit and Charlga's Platform are past the pens.
Same rooms and same ways as it always had, but it was brown caves on brown tunnels. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: you're inside a thorn bush. You can see it going on past every room, and Charlga's sat between two tusks bigger than a house.

HARD CONTRACTS (world/portal_manager.py)
  portal (120,208) <-> Southern Barrens (55,175); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Razorfen Kraul"
REGION = "Southern Barrens"
BAKED = "assets/tiles/razorfen_kraul/baked"
PORTAL = (120, 208)
SLUG = {NAME: "razorfen_kraul"}
DESC = {NAME: "The quilboar's thorn-warren under the Barrens. There's no stone in it anywhere. It's one bramble as big as a town, and every room is a "
              "place where they've kept the thorns back."}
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


RM = "razorfen_kraul/materials/rfk_"
_PEN = [("br_quilboar_hut", 6), ("mu_boar_skull_spike", 5), ("vot_palisade", 4), ("br_thorn_scrub", 4), ("vot_hide_rack", 5)]
_THORN = [("br_thorn_scrub", 5), ("sn_thornbush", 5), ("mu_bone_thorn_bush", 5), ("tan_thorn_scrub", 4)]
#: the bramble itself, seen between the rooms
_WILD = [(104, 206), (136, 208), (70, 200), (170, 206), (190, 180), (150, 178), (90, 160), (152, 154), (170, 116), (176, 150), (66, 106), (82, 118), (12, 116), (14, 180), (70, 66), (90, 50), (150, 60), (184, 70), (196, 40), (230, 70), (206, 102), (180, 12), (80, 12), (14, 10), (234, 116), (150, 126), (92, 128), (12, 30), (90, 60), (76, 26), (170, 24), (206, 60), (222, 130), (160, 104), (78, 96), (72, 150), (16, 146), (160, 164), (200, 170), (92, 196), (150, 196), (12, 204), (226, 202), (90, 118), (184, 92), (20, 70), (222, 24), (186, 200), (84, 178)]
PLANS = {
    NAME: dict(
        seed=1251, size=(240, 220), start=(120, 202),
        rooms={"_under_thorns": room(rect(3, 3, 236, 216, 10), "thorn", **_quiet), "The Thorn Gate": room(lobes((120, 199, 23, 13)), "track", edge=_THORN), "The Bramble Fork": room(lobes((112, 172, 20, 13), (132, 168, 17, 11)), "track", edge=_THORN), "Roogug's Platform": room(lobes((40, 184, 26, 16), (60, 176, 17, 12), (28, 174, 14, 10)), "pen", edge=_PEN), "The Thorn Court": room(lobes((112, 144, 25, 16), (134, 138, 20, 14), (122, 150, 14, 12)), "earth", edge=_PEN), "Aggem's Pen": room(lobes((38, 134, 24, 18), (54, 122, 18, 13), (26, 122, 14, 12)), "pen", edge=_PEN), "Jargba's Chamber": room(lobes((204, 132, 23, 16), (188, 122, 17, 13), (214, 118, 13, 10)), "blood", edge=[("mu_bone_thorn_ring", 5), ("rf_skull_spears", 4), ("mu_boar_skull_spike", 5)]),
               "The Boar Pens": room(lobes((120, 88, 34, 27), (94, 80, 19, 15), (148, 80, 19, 15), (98, 104, 17, 12), (142, 104, 17, 12)), "pen", edge=[]), "Agathelos's Pit": room(lobes((40, 48, 30, 22), (62, 38, 19, 14), (24, 34, 15, 12)), "blood", edge=[("den_leg_bones", 3), ("mu_bone_thorn_bush", 6), ("dw_many_ribs", 5), ("br_kodo_skeleton", 5)]), "Charlga's Platform": room(lobes((120, 24, 32, 18), (92, 30, 16, 11), (148, 30, 16, 11)), "earth", edge=_PEN), "The Hunter's Blind": room(lobes((18, 98, 14, 12)), "track", edge=[]), "Halmgar's Hollow": room(lobes((222, 94, 15, 13)), "earth", edge=[]), "The Gorger's Wallow": room(lobes((164, 48, 18, 13)), "pen", edge=[]),
               "_ring": room(lobes((120, 88, 15, 11)), "blood", **_quiet), "_c1": room(lobes((10, 160, 7, 6)), "track", **_quiet), "_c2": room(lobes((228, 160, 8, 6)), "track", **_quiet), "_c3": room(lobes((200, 20, 9, 7)), "track", **_quiet)},
        links=[([(120, 192), (120, 180)], 13, "track"), ([(120, 162), (120, 154)], 13, "track"), ([(98, 172), (70, 178)], 9, "track"), ([(120, 130), (120, 112)], 13, "track"), ([(94, 142), (68, 134)], 10, "track"), ([(146, 142), (172, 134)], 10, "track"), ([(52, 112), (60, 98), (82, 90)], 10, "track"), ([(190, 112), (178, 98), (158, 90)], 10, "track"), ([(92, 70), (72, 58)], 10, "track"), ([(120, 62), (120, 40)], 12, "track"), ([(30, 116), (20, 106)], 8, "track"), ([(210, 114), (220, 102)], 8, "track"), ([(142, 66), (156, 54)], 8, "track"), ([(22, 170), (12, 162)], 6, "track"), ([(216, 140), (226, 156)], 6, "track"), ([(154, 22), (194, 20)], 6, "track")],
        solid_floors=("thorn",), hide_in=("thorn",), glows=[("blood", (220, 70, 40), 1.4, .06)],
        floors={"thorn": (RM + "bramble_wall", .56), "track": (RM + "packed_earth_wall", 1.0), "earth": (RM + "thorn_tunnel_floor", 1.0), "pen": (RM + "boar_pen_floor", 1.0), "blood": (RM + "beast_pit_wall", .92)}, walls={"wall": (RM + "bramble_wall", .40)}, cfg=dict(ao=0.46, lip_col=(0.62, 0.42, 0.28), deep_dark=0.40, foam_col=(120, 70, 45)),
        bosses=[(40, 180, "Roogug"), (38, 130, "Aggem Thorncurse"), (202, 126, "Death Speaker Jargba"), (120, 86, "Overlord Ramtusk"), (40, 44, "Agathelos the Raging"), (120, 24, "Charlga Razorflank"), (17, 97, "Blind Hunter"), (223, 93, "Earthcaller Halmgar"), (165, 47, "Thornjaw the Gorger")], final="Charlga Razorflank",
        dressing=[("br_kodo_tusk_gate", 120, 14, 15, "core"), ("br_kodo_tusk_gate", 120, 206, 9, False), ("br_razorfen_bramble_gate", 120, 118, 11, False), *_rows("nb_corral", 9, (94, 146), (76, 102)), ("nb_corral", 120, 66, 8, "core"), ("vot_fire_pit", 104, 88, 5, "core"), ("vot_fire_pit", 136, 88, 5, "core"), ("vot_war_drum", 108, 104, 5, "core"), ("br_tauren_totem", 132, 104, 6, "core"), ("dw_carcass_heap", 40, 32, 7, "core"), ("dw_many_ribs", 58, 38, 8, "core"), ("mu_bone_thorn_ring", 202, 114, 7, "core"), ("dw_ogre_cookpot", 188, 124, 5, "core"), ("mu_boar_skull_spike", 212, 120, 6, "core"), ("br_quilboar_hut", 34, 168, 7, "core"), ("br_quilboar_hut", 54, 170, 7, "core"), ("vot_fire_pit", 48, 184, 4, "core"), ("nb_corral", 32, 120, 8, "core"), ("nb_corral", 52, 122, 8, "core"), ("vot_fire_pit", 102, 26, 5, "core"), ("vot_fire_pit", 138, 26, 5, "core"), ("den_nest_mound", 222, 86, 5, "core"),
                  *[(("sn_thornbush", "mu_bone_thorn_bush", "ek_thorn_bush", "br_thorn_scrub")[i % 4], x, y, 9 + i % 5, "wall") for i, (x, y) in enumerate(_WILD)]],
        bits=[("den_leg_bones", 1), ("tan_thorn_scrub", 2)]),
}

CHESTS = [(10, 160), (228, 160), (200, 20), (155, 21), (89, 34), (39, 28), (30, 95), (29, 103), (211, 88), (143, 127)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (25, [(115, 164, "Kraul Bristleboar"), (115, 162, "Razorfen Spearhide"), (115, 166, "Kraul Bristleboar"), (116, 164, "Razorfen Handler")]),
        (26, [(95, 173, "Razorfen Handler"), (94, 173, "Razorfen Spearhide"), (95, 171, "Thornback Sow", 27), (95, 175, "Razorfen Geomancer", 27)]),
        (27, [(121, 128, "Razorfen Beast Trainer", 26), (120, 128, "Razorfen Beast Trainer"), (121, 126, "Razorfen Geomancer", 28), (121, 130, "Razorfen Geomancer")]),
        (27, [(23, 172, "Razorfen Handler"), (21, 172, "Razorfen Ward-Keeper", 29), (23, 174, "Razorfen Spearhide")]),
        (29, [(144, 67, "Razorfen Ward-Keeper"), (143, 67, "Thornback Sow"), (144, 65, "Kraul Bristleboar", 28), (144, 69, "Razorfen Beast Trainer")]),
        (27, [(188, 109, "Death's Head Acolyte"), (186, 109, "Death's Head Acolyte", 29), (188, 111, "Razorfen Spearhide")]),
        (28, [(62, 175, "Razorfen Defender"), (60, 175, "Razorfen Spearhide"), (62, 173, "Razorfen Spearhide", 27)]),
        (28, [(216, 125, "Death's Head Acolyte"), (214, 125, "Razorfen Defender"), (218, 125, "Death's Head Cultist")]),
        (29, [(86, 68, "Razorfen Geomancer"), (86, 66, "Kraul Bristleboar"), (86, 70, "Razorfen Totemic", 30), (87, 68, "Razorfen Handler", 30)]),
        (29, [(108, 70, "Thornback Sow"), (107, 70, "Razorfen Totemic", 30), (108, 68, "Razorfen Ward-Keeper"), (108, 72, "Razorfen Geomancer")]),
        (29, [(192, 134, "Death's Head Cultist", 30), (190, 134, "Death's Head Acolyte"), (192, 132, "Death's Head Cultist")]),
        (30, [(152, 46, "Raging Agam'ar"), (150, 46, "Thornback Sow"), (154, 46, "Kraul Bristleboar")]),
        (30, [(133, 17, "Razorfen Beast Trainer"), (132, 17, "Raging Agam'ar"), (133, 15, "Razorfen Totemic", 31), (133, 19, "Razorfen Defender", 31)]),
        (29, [(22, 106, "Thornback Sow"), (21, 106, "Razorfen Handler"), (22, 104, "Razorfen Geomancer"), (22, 108, "Razorfen Geomancer")]),
        (30, [(218, 103, "Razorfen Totemic"), (218, 101, "Razorfen Handler", 29), (220, 103, "Death's Head Cultist"), (216, 102, "Death's Head Acolyte")]),
        (31, [(106, 19, "Razorfen Spearhide"), (104, 19, "Razorfen Defender"), (106, 17, "Razorfen Totemic")]),
        (30, [(17, 32, "Razorfen Ward-Keeper"), (15, 32, "Raging Agam'ar", 31), (19, 32, "Razorfen Ward-Keeper")]),
        (31, [(119, 38, "Razorfen Totemic"), (117, 38, "Razorfen Geomancer"), (119, 36, "Razorfen Defender", 32)]),
        (28, [(53, 112, "Razorfen Handler"), (53, 110, "Razorfen Defender"), (55, 112, "Raging Agam'ar", 29)]),
        (31, [(68, 38, "Raging Agam'ar"), (66, 38, "Thornback Sow"), (68, 36, "Razorfen Ward-Keeper")]),
        (29, [(25, 129, "Razorfen Beast Trainer"), (23, 129, "Razorfen Geomancer"), (25, 127, "Razorfen Beast Trainer")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(240, 220))
KIT = CaveKit("razorfen", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_razorfen_kraul():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_razorfen_kraul()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
