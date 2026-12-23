"""
Hand-built RAGEFIRE CHASM: the volcanic warren under Orgrimmar. Oggleflint, Taragaman the Hungerer, Jergosh the Invoker and Bazzalan, with
Grulgash, Zhurra Bloodhex and Cinderfang on the way.

The Cleft Gate, then the Trogg Warrens with the Ore Spur off them, then the Searing Blade's hall on the lip of the chasm. West is Oggleflint's
Den; north is the lake of fire, crossed on bridges of rock, and past it Jergosh's Chamber and Bazzalan's Walkway. It used to be a string of
small rooms with no chasm in it anywhere. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: there's a chasm now, and it's on fire, and it's beside you the whole way.

HARD CONTRACTS (world/portal_manager.py)
  portal (120,214) <-> Orgrimmar (34,184). The Horde's people stand at (112,205) and (128,205), and at (65,108) and (96,176).
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Ragefire Chasm"
REGION = "Orgrimmar"
BAKED = "assets/tiles/ragefire_chasm/baked"
PORTAL = (120, 214)
SLUG = {NAME: "ragefire_chasm"}
DESC = {NAME: "The burning crack under Orgrimmar. Everything in it hangs off one side of a river of fire: the troggs in the caves, and the Searing "
              "Blade on the ledges, with Taragaman on an island in the middle of it."}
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


_TROGG = [("rf_trogg_nest", 5), ("rf_trogg_totem", 5), ("rf_skull_spears", 4), ("den_rock_rubble", 4), ("rf_trogg_tent", 6)]
_BLADE = [("rf_cult_banner", 6), ("rf_brazier", 5), ("rf_obsidian_spikes", 5), ("rf_supply_crates", 4)]
PLANS = {
    NAME: dict(
        seed=1131, size=(240, 220), start=(120, 208),
        rooms={"_under_fire": room(poly((150, 219), (150, 196), (140, 178), (146, 158), (160, 140), (158, 112), (142, 94), (136, 78), (120, 88), (88, 94), (54, 82), (44, 60), (54, 40), (88, 28), (122, 34), (146, 44), (158, 28), (158, 1), (206, 1), (196, 40), (210, 80), (198, 120), (212, 160), (200, 219)), "lava", **_quiet),
               "The Cleft Gate": room(poly((98, 190), (140, 190), (146, 198), (146, 212), (138, 218), (102, 218), (94, 210), (94, 198)), "stone", edge=[("vot_war_banner", 6), ("rf_supply_crates", 4), ("orc_brazier", 5)]), "The Trogg Warrens": room(lobes((94, 166, 32, 18), (72, 156, 15, 12), (122, 158, 14, 12)), "earth", edge=_TROGG), "The Ore Spur": room(lobes((42, 170, 20, 13)), "earth", edge=[("rf_ore_cart", 4), ("gob_ore_pile", 4), ("rf_tool_rack", 5)]),
               "Searing Blade Antechamber": room(poly((98, 110), (150, 110), (164, 120), (164, 134), (150, 144), (104, 144), (92, 134), (92, 118)), "slab", edge=_BLADE), "Oggleflint's Den": room(lobes((52, 112, 27, 18), (38, 104, 15, 13)), "earth", edge=_TROGG), "Taragaman's Chamber": room(lobes((92, 60, 17, 13)), "slab", edge=[]), "Jergosh's Chamber": room(rect(38, 3, 90, 27, 4), "slab", edge=_BLADE), "Bazzalan's Walkway": room(poly((98, 4), (150, 4), (170, 10), (170, 20), (150, 26), (98, 26)), "slab", edge=_BLADE),
               "_east": room(lobes((130, 60, 11, 9)), "slab", **_quiet), "_west": room(lobes((52, 62, 9, 8)), "slab", **_quiet), "_circ": room(lobes((62, 14, 10, 7)), "ember", **_quiet),
               "_c1": room(lobes((180, 100, 9, 7)), "slab", **_quiet), "_c2": room(lobes((16, 172, 8, 6)), "earth", **_quiet)},
        links=[([(116, 192), (108, 176)], 13, "earth"), ([(66, 166), (54, 170)], 10, "earth"), ([(116, 152), (120, 140)], 12, "earth"), ([(96, 126), (74, 116)], 11, "earth"), ([(120, 114), (126, 96), (130, 64)], 9, "slab"), ([(130, 60), (104, 60)], 9, "slab"), ([(80, 60), (56, 62)], 9, "slab"), ([(92, 52), (88, 24)], 9, "slab"), ([(54, 58), (56, 24)], 9, "slab"), ([(56, 66), (54, 98)], 9, "slab"), ([(86, 14), (102, 14)], 11, "slab"), ([(132, 54), (134, 22)], 9, "slab"), ([(158, 118), (178, 102)], 6, "slab"), ([(26, 172), (18, 172)], 6, "earth")],
        solid_floors=("lava",), glows=[("lava", (255, 110, 30), 4.4, .44), ("ember", (255, 80, 40), 1.8, .16)],
        floors={"stone": ("deadwind/ground/dw_gorge_floor", 1.15), "earth": (DS + "ash_warm", .74), "slab": ("deadwind/ground/dw_black_rock", 1.20), "ember": ("ashenvale/materials/av_ember_ash", 1.15), "lava": (SK + "ab_molten_crystal", .86)}, walls={"wall": ("deadwind/ground/dw_rock_wall", .82)}, cfg=dict(ao=0.42, lip_col=(0.70, 0.42, 0.28), deep_dark=0.40, foam_col=(255, 190, 110)),
        bosses=[(44, 104, "Oggleflint"), (92, 60, "Taragaman the Hungerer"), (62, 12, "Jergosh the Invoker"), (134, 14, "Bazzalan"), (40, 170, "Grulgash the Pitbreaker"), (132, 128, "Acolyte Zhurra Bloodhex"), (131, 60, "Cinderfang")], final="Taragaman the Hungerer",
        dressing=[("rf_summoning_circle", 62, 15, 7, False), ("rf_obsidian_throne", 62, 6, 7, "core"), *_rows("rf_brazier", 5, (46, 80), (9, 22)), ("rf_sacrificial_altar", 154, 14, 6, "core"), ("rf_cult_circle", 134, 126, 7, False), ("rf_cult_circle", 134, 15, 6, False), ("rf_trogg_totem", 44, 96, 8, "core"), ("rf_trogg_tent", 60, 122, 6, "core"), ("vot_fire_pit", 90, 168, 4, "core"), ("rf_trogg_tent", 84, 156, 6, "core"), ("vot_war_drum", 104, 196, 5, "core"), *_ring("rf_obsidian_spikes", 5, 92, 60, 13, 10, (45, 135, 225, 315)),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("rf_lava_stalagmite", 172, 180, 9), ("rf_lava_stalagmite", 186, 140, 8), ("rf_golem_husk", 178, 60, 8), ("rf_lava_stalagmite", 180, 24, 9), ("rf_fallen_pillar", 74, 80, 6), ("rf_lava_stalagmite", 72, 42, 7), ("rf_lava_stalagmite", 112, 76, 7))]],
        bits=[("den_rock_rubble", 1), ("den_leg_bones", 1)]),
}

CHESTS = [(62, 14), (180, 100), (16, 172), (148, 5), (103, 52)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (None, [(96, 155, "Ragefire Digger"), (94, 155, "Ragefire Digger"), (96, 157, "Ragefire Shaman")]),
        (None, [(118, 147, "Trogg Skullcrusher"), (117, 147, "Ragefire Shaman"), (118, 145, "Cinder Salamander"), (118, 149, "Ragefire Shaman")]),
        (None, [(70, 154, "Searing Blade Ward-Priest"), (68, 154, "Searing Blade Pyromancer"), (70, 152, "Searing Blade Invoker"), (68, 152, "Earthborer")]),
        (None, [(112, 170, "Molten Elemental"), (112, 168, "Earthborer"), (112, 172, "Searing Blade Cultist")]),
        (None, [(122, 112, "Ragefire Trogg"), (122, 114, "Searing Blade Fanatic"), (124, 112, "Searing Blade Cultist"), (120, 114, "Searing Blade Cultist")]),
        (None, [(143, 122, "Ragefire Shaman"), (143, 120, "Earthborer"), (145, 122, "Searing Blade Cultist"), (141, 120, "Ragefire Trogg")]),
        (None, [(58, 101, "Earthborer"), (56, 101, "Molten Elemental"), (57, 99, "Searing Blade Cultist"), (57, 103, "Searing Blade Invoker")]),
        (None, [(105, 60, "Molten Elemental"), (105, 58, "Ragefire Shaman"), (105, 62, "Cinder Salamander")]),
        (None, [(79, 60, "Searing Blade Pyromancer"), (77, 60, "Ragefire Digger"), (79, 59, "Ragefire Shaman"), (81, 60, "Ragefire Trogg")]),
        (None, [(93, 48, "Earthborer"), (91, 48, "Searing Blade Invoker"), (93, 46, "Searing Blade Fanatic")]),
        (None, [(110, 59, "Searing Blade Ward-Priest"), (108, 59, "Voidwalker Minion"), (110, 61, "Ragefire Trogg")]),
        (None, [(74, 61, "Ragefire Trogg"), (74, 59, "Searing Blade Cultist"), (76, 61, "Ragefire Trogg")]),
        (None, [(107, 60, "Cinder Salamander"), (105, 60, "Ragefire Digger"), (107, 61, "Voidwalker Minion"), (109, 60, "Searing Blade Fanatic")]),
        (None, [(86, 13, "Ragefire Digger"), (84, 13, "Searing Blade Invoker"), (88, 13, "Cinder Salamander")]),
        (None, [(56, 22, "Ragefire Digger"), (54, 22, "Molten Elemental"), (56, 24, "Cinder Salamander")]),
        (None, [(109, 14, "Ragefire Trogg"), (107, 14, "Molten Elemental"), (109, 12, "Molten Elemental")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(240, 220))
KIT = CaveKit("ragefire_chasm", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_ragefire_chasm():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_ragefire_chasm()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
