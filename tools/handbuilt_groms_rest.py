"""
Hand-built GROM'S REST: the felled forest's throne, under Ashenvale East. Kyle's own first dungeon idea, kept as he drew it: six bosses. The
Satyr Warlord 28 and the Void Handmaiden 29 in the two wings, which you can leave alone, then the Doomguard Sentinel 29, the Corrupted Ancient 30,
the Felguard Overseer 31 and Lord Nightmare 32 one after the other. Trash 26-30.

The same hub, wings and climb it always had, but it was purple caves on thin tunnels with no fallen forest in it. Now the whole place is a tree.
Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: you walk the length of a fallen tree over a pit of green fire. The roots are the door, the boughs are the wings, and he's
at the top of it.

HARD CONTRACTS (world/portal_manager.py)
  portal (120,205) <-> Ashenvale East (165,175); you arrive two north of it.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Grom's Rest"
REGION = "Ashenvale East"
BAKED = "assets/tiles/groms_rest/baked"
PORTAL = (120, 205)
SLUG = {NAME: "groms_rest"}
DESC = {NAME: "The biggest tree in Ashenvale came down here and never touched the bottom. It's lying across a pit of fel fire, and the demons have made "
              "their home along it, from the roots by the door to the crown where Lord Nightmare sits."}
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


WT = "worldtree/ground/wt_"
_FELL = [("fw_fel_crystals", 5), ("fw_fel_mushrooms", 4), ("fw_corrupted_log", 4), ("bbc_fel_brazier", 5)]
_SATYR = [("ek_thorn_bush", 5), ("fw_cult_tent", 7), ("bbc_fel_brazier", 5), ("fw_deadwood_totem", 6)]
_VOID = [("rf_void_crystals", 5), ("fw_fel_obelisk", 6), ("ashx_nightmare_thorns", 5), ("rf_void_crystals", 6)]
PLANS = {
    NAME: dict(
        seed=1281, size=(240, 220), start=(120, 199),
        rooms={"_under_fire": room(lobes((120, 120, 112, 78), (120, 60, 90, 56), (120, 176, 96, 38)), "fel", **_quiet),
               # the trunk, roots to crown, and its boughs
               "_under2_trunk": room(poly((84, 217), (96, 196), (100, 176), (97, 150), (102, 124), (104, 96), (107, 66), (110, 40), (113, 8), (127, 8), (130, 40), (133, 66), (136, 96), (138, 124), (143, 150), (140, 176), (144, 196), (156, 217), (136, 210), (120, 219), (104, 210)), "bark", **_quiet), "_under2_r1": room(poly((98, 196), (72, 208), (52, 219), (70, 219), (90, 212), (102, 204)), "bark", **_quiet), "_under2_r2": room(poly((142, 196), (168, 208), (188, 219), (170, 219), (150, 212), (138, 204)), "bark", **_quiet),
               "The Ashen Gate": room(lobes((120, 199, 25, 13)), "bark", edge=[]), "The Demon Totem Hall": room(lobes((120, 152, 40, 23)), "heart", edge=_FELL), "Satyr's Ritual Hall": room(lobes((38, 142, 30, 20)), "moss", edge=_SATYR), "Void Gathering": room(lobes((202, 142, 30, 20)), "rot", edge=_VOID), "Doomguard's Approach": room(lobes((120, 107, 28, 16)), "burnt", edge=_FELL), "The Corrupted Grove": room(lobes((120, 72, 27, 15)), "moss", edge=[("fw_corrupted_tree", 7), ("fw_dead_ironwood", 6), ("cs_root_arch", 6)]), "The Bone Hall": room(lobes((120, 42, 25, 12)), "burnt", edge=[("dw_bone_heap", 4), ("dw_many_ribs", 5), ("rf_skull_spears", 4)]),
               "The Inner Sanctum": room(lobes((120, 16, 40, 14)), "rot", edge=_VOID), "The Imp Larder": room(lobes((74, 184, 14, 10)), "bark", **_quiet), "The Felhound Kennel": room(lobes((166, 184, 14, 10)), "bark", **_quiet), "The Satyr Cache": room(lobes((18, 112, 13, 10)), "moss", **_quiet), "The Void Cache": room(lobes((222, 112, 13, 10)), "rot", **_quiet), "_lake": room(lobes((120, 152, 9, 6)), "fel", **_quiet)},
        links=[([(120, 192), (120, 170)], 15, "bark"), ([(86, 152), (60, 146)], 11, "bark"), ([(154, 152), (180, 146)], 11, "bark"), ([(120, 134), (120, 118)], 13, "bark"), ([(120, 96), (120, 84)], 13, "bark"), ([(120, 62), (120, 50)], 13, "bark"), ([(120, 34), (120, 26)], 13, "bark"), ([(98, 168), (80, 180)], 8, "bark"), ([(142, 168), (160, 180)], 8, "bark"), ([(26, 128), (20, 118)], 8, "moss"), ([(214, 128), (220, 118)], 8, "rot"), ([(96, 60), (64, 48), (40, 34)], 6, "bark"), ([(144, 60), (176, 48), (200, 34)], 6, "bark"), ([(90, 20), (70, 8)], 6, "bark"), ([(150, 20), (170, 8)], 6, "bark")],
        solid_floors=("fel",), glows=[("fel", (120, 235, 60), 4.0, .30), ("rot", (150, 100, 255), 1.6, .10)],
        floors={"bark": (WT + "branch_bark", .66), "heart": (WT + "heartwood_floor", .60), "moss": (WT + "bark_moss", .74), "burnt": (WT + "scorched_bark", 1.0), "rot": (WT + "rot_bark", .92), "fel": ("deadwind/ground/dw_toxic_water", .46)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .72)}, cfg=dict(ao=0.44, lip_col=(0.50, 0.62, 0.36), deep_dark=0.36, foam_col=(170, 230, 90)),
        bosses=[(34, 142, "Satyr Warlord"), (206, 142, "Void Handmaiden"), (120, 106, "Doomguard Sentinel"), (120, 72, "Corrupted Ancient"), (120, 42, "Felguard Overseer"), (120, 15, "Lord Nightmare")], final="Lord Nightmare",
        dressing=[*_ring("fw_deadwood_totem", 9, 120, 152, 20, 14, (45, 135, 225, 315)), ("fw_summoning_dais", 34, 132, 7, "core"), ("bbc_idol", 24, 134, 7, "core"), ("bbc_fel_bonfire", 48, 142, 6, "core"), ("fw_demon_portal", 206, 129, 10, "core"), ("rf_summoning_circle", 206, 144, 7, False), ("fw_demon_bones", 104, 106, 5, "core"), ("fw_demon_bones", 136, 104, 5, "core"), ("dw_fused_ogre_tree", 104, 70, 9, "core"), ("dw_elder_tree", 136, 68, 9, "core"), ("dw_bone_rock", 104, 42, 6, "core"), ("dw_many_ribs", 136, 40, 7, "core"), ("fr_root_throne", 120, 8, 10, "core"), ("ashx_demon_skull_altar", 104, 14, 6, "core"), ("ashx_demon_skull_altar", 136, 14, 6, "core"), ("bbc_cage", 170, 182, 4, "core"), ("dw_carcass_heap", 70, 182, 4, "core"), ("horde_spike_banner", 108, 200, 6, "core"), ("horde_spike_banner", 132, 200, 6, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("bbc_fel_pylon", 76, 116, 9), ("bbc_fel_pylon", 164, 116, 9), ("fw_fel_crystals", 60, 84, 8), ("fw_fel_crystals", 180, 84, 8), ("dw_floating_rock", 40, 70, 7), ("dw_floating_rock", 200, 70, 7), ("bbc_fel_pylon", 34, 184, 8), ("bbc_fel_pylon", 206, 184, 8))]],
        bits=[("den_leg_bones", 1)]),
}

CHESTS = [(129, 4), (107, 4), (132, 51), (107, 63), (14, 104), (218, 104), (38, 155), (144, 136), (156, 157), (69, 176), (168, 176), (85, 188)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (26, [(123, 163, "Corrupted Felhound"), (123, 161, "Corrupted Felhound"), (125, 163, "Dread Imp", 27), (121, 162, "Corrupted Felhound", 27)]),
        (26, [(120, 129, "Satyr Cultist"), (119, 129, "Dread Imp", 27), (120, 127, "Corrupted Felhound", 27), (120, 131, "Dread Imp")]),
        (27, [(97, 145, "Corrupted Felhound"), (95, 145, "Corrupted Felhound"), (97, 143, "Corrupted Felhound"), (99, 144, "Corrupted Void Construct")]),
        (28, [(119, 91, "Doomguard Warden"), (119, 89, "Corrupted Felhound", 26), (121, 91, "Felguard Legionnaire"), (120, 93, "Doomguard Warden")]),
        (29, [(108, 111, "Doomguard Warden", 28), (107, 111, "Felguard Legionnaire"), (108, 109, "Felguard Legionnaire"), (108, 113, "Doomguard Warden")]),
        (27, [(43, 133, "Dread Imp"), (43, 131, "Corrupted Felhound", 28), (45, 133, "Dread Imp"), (41, 132, "Satyr Cultist", 28)]),
        (27, [(215, 130, "Dread Imp"), (213, 130, "Corrupted Void Construct"), (215, 129, "Corrupted Void Construct", 28), (217, 130, "Corrupted Void Construct", 28)]),
        (28, [(133, 110, "Felguard Legionnaire"), (131, 110, "Corrupted Felhound"), (133, 111, "Doomguard Warden", 29), (135, 110, "Doomguard Warden", 29)]),
        (28, [(21, 141, "Dread Imp"), (20, 141, "Corrupted Felhound"), (21, 139, "Satyr Cultist"), (21, 143, "Satyr Cultist")]),
        (28, [(193, 133, "Corrupted Void Construct"), (192, 133, "Corrupted Felhound"), (193, 131, "Corrupted Void Construct"), (193, 135, "Corrupted Void Construct")]),
        (30, [(120, 57, "Corrupted Treant", 29), (119, 57, "Satyr Cultist"), (120, 55, "Corrupted Treant"), (120, 59, "Satyr Cultist")]),
        (30, [(99, 75, "Dread Imp"), (97, 75, "Corrupted Treant"), (99, 73, "Corrupted Treant")]),
        (28, [(61, 145, "Satyr Cultist"), (60, 145, "Dread Imp"), (61, 143, "Satyr Cultist"), (61, 147, "Dread Imp")]),
        (29, [(135, 74, "Corrupted Treant"), (133, 74, "Satyr Cultist"), (135, 72, "Corrupted Treant")]),
        (28, [(176, 147, "Corrupted Void Construct"), (175, 147, "Dread Imp"), (176, 145, "Corrupted Void Construct"), (176, 149, "Corrupted Void Construct")]),
        (30, [(114, 82, "Corrupted Treant"), (112, 82, "Corrupted Treant"), (114, 84, "Dread Imp")]),
        (30, [(120, 30, "Doomguard Warden"), (119, 30, "Buried Revenant"), (120, 28, "Corrupted Felhound"), (120, 32, "Buried Revenant")]),
        (30, [(141, 41, "Felguard Legionnaire"), (140, 41, "Buried Revenant"), (141, 39, "Buried Revenant"), (141, 43, "Felguard Legionnaire")]),
        (30, [(109, 44, "Buried Revenant"), (108, 44, "Felguard Legionnaire"), (109, 42, "Buried Revenant"), (109, 46, "Felguard Legionnaire")]),
        (30, [(94, 16, "Felguard Legionnaire"), (94, 14, "Buried Revenant"), (96, 16, "Buried Revenant")]),
        (30, [(143, 15, "Corrupted Void Construct"), (141, 15, "Satyr Cultist"), (143, 14, "Felguard Legionnaire"), (145, 15, "Corrupted Void Construct")]),
        (30, [(109, 21, "Felguard Legionnaire"), (107, 21, "Satyr Cultist"), (109, 19, "Corrupted Void Construct")]),
        (30, [(156, 15, "Corrupted Void Construct"), (154, 15, "Satyr Cultist"), (156, 17, "Felguard Legionnaire"), (158, 16, "Satyr Cultist")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(240, 220))
KIT = CaveKit("groms_rest", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_groms_rest():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_groms_rest()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
