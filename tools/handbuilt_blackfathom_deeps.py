"""
Hand-built BLACKFATHOM DEEPS: the drowned temple of Elune on Ashenvale's coast. Ghamoo-ra, Lady Sarevess, Gelihast, Lorgus Jett, Old Serra'kis,
Twilight Lord Kelris and Aku'mai.

The Entrance Caverns open on the Pool of Ask'ar. West is Sarevess's Grotto, south-east Gelihast's Pool, north-east the Twilight Gauntlet, and
straight ahead the processional runs north over open water, past Serra'kis, to the Drowned Sacellum and its four braziers, and then Aku'mai. It
had been a long thin zigzag that didn't look like a temple. Rebuilt 22 Dec 2026 on tools/cave_kit.py.

What you remember: walking up the middle of a cathedral with no floor either side, only columns going down into black water.

HARD CONTRACTS (world/portal_manager.py)
  portal (120,205) <-> Ashenvale West (30,20). The four braziers of Kelris's rite stand at (108,4), (132,4), (108,16) and (132,16).
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

NAME = "Blackfathom Deeps"
REGION = "Ashenvale West"
BAKED = "assets/tiles/blackfathom_deeps/baked"
PORTAL = (120, 205)
SLUG = {NAME: "blackfathom_deeps"}
DESC = {NAME: "A night elf temple the sea came into and never left. The great walk down the middle of it still stands clear of the water, with the "
              "columns going down into the dark on both sides. The naga have it now, and what they're praying to is at the far end."}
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


AZ, MG = "azshara/ground/az_", "moonglade/ground/mg_"
_REEF = [("grotto_glow_coral", 4), ("grotto_barnacle_pillar", 6), ("grotto_kelp_stalks", 5), ("grotto_giant_clam", 4), ("grotto_tide_pool", 4)]
_NAGA = [("grotto_naga_column", 7), ("grotto_naga_warrior_statue", 7), ("grotto_shell_altar", 4), ("grotto_naga_rune_stone", 5)]
PLANS = {
    NAME: dict(
        seed=1241, size=(240, 220), start=(120, 199),
        rooms={"_under_sea": room(lobes((120, 84, 50, 58), (96, 58, 34, 30), (150, 118, 34, 26)), "deep", **_quiet), "Entrance Caverns": room(lobes((120, 196, 25, 14)), "sand", edge=_REEF), "Pool of Ask'ar": room(lobes((128, 152, 44, 24), (104, 164, 18, 13)), "silt", edge=_REEF), "Sarevess's Grotto": room(lobes((44, 104, 30, 22)), "sand", edge=_NAGA), "Gelihast's Pool": room(lobes((200, 198, 30, 17)), "sand", edge=_REEF),
               "Twilight Gauntlet": room(rect(158, 70, 210, 102, 4), "temple", edge=[("pl_necro_obelisk", 6), ("rf_cult_banner", 5), ("temple_column", 7)]), "The Sunken Grotto": room(lobes((128, 64, 21, 13)), "temple", edge=[]), "Drowned Sacellum": room(rect(96, 1, 144, 27, 3), "temple", edge=[]), "Aku'mai's Chamber": room(lobes((38, 17, 30, 15)), "temple", edge=[("grotto_naga_column", 7), ("grotto_kelp_stalks", 5), ("grotto_naga_priestess_statue", 7)]),
               "_walk": room(rect(113, 22, 127, 136, 0), "mosaic", **_quiet), "_pool": room(lobes((134, 150, 23, 11)), "shallow", **_quiet), "_gp": room(lobes((204, 198, 15, 8)), "shallow", **_quiet), "_ap": room(lobes((34, 16, 14, 7)), "deep", **_quiet), "_sw": room(lobes((44, 104, 13, 8)), "shallow", **_quiet), "_moon": room(lobes((120, 11, 8, 6)), "moon", **_quiet),
               "_c1": room(lobes((226, 60, 8, 7)), "temple", **_quiet), "_c2": room(lobes((12, 130, 8, 7)), "sand", **_quiet)},
        links=[([(120, 188), (120, 170)], 13, "sand"), ([(94, 150), (68, 114)], 12, "sand"), ([(166, 162), (184, 184)], 12, "sand"), ([(156, 136), (172, 98)], 11, "temple"), ([(162, 82), (144, 70)], 9, "temple"), ([(98, 14), (64, 16)], 11, "temple"), ([(48, 86), (44, 28)], 9, "temple"), ([(204, 76), (224, 62)], 6, "temple"), ([(24, 114), (14, 128)], 6, "sand")],
        solid_floors=("deep",), glows=[("deep", (40, 120, 170), 3.0, .16), ("shallow", (90, 200, 220), 2.0, .16), ("moon", (170, 200, 255), 3.0, .26)],
        floors={"sand": (AZ + "shell_silt", .72), "silt": (AZ + "tidepool_rock", .86), "temple": (AZ + "seaweed_marble", .74), "mosaic": (AZ + "wet_marble", .70), "shallow": (MG + "shallows_stone", .82), "deep": (MG + "lake_deepest", .62), "moon": (MG + "moon_flags", .92)}, walls={"wall": ("ashenvale/materials/av_cliff_b", 1.10)}, cfg=dict(ao=0.42, lip_col=(0.46, 0.60, 0.68), deep_dark=0.38, foam_col=(120, 180, 200)),
        bosses=[(136, 160, "Ghamoo-ra"), (40, 98, "Lady Sarevess"), (198, 206, "Gelihast"), (184, 86, "Lorgus Jett"), (132, 63, "Old Serra'kis"), (120, 12, "Twilight Lord Kelris"), (48, 14, "Aku'mai")], final="Aku'mai",
        dressing=[*_rows("temple_column", 9, (111, 129), (36, 48, 84, 96, 108, 120)), *[("temple_column", x, y, 8, "wall") for x in (96, 144) for y in (42, 88, 104)], *[("temple_column", x, y, 7, "wall") for x in (82, 158) for y in (56, 112)], ("temple_archway", 120, 134, 10, False), ("naga_statue", 105, 24, 7, "core"), ("naga_statue", 135, 24, 7, "core"), ("grotto_naga_throne", 38, 92, 8, "core"), ("grotto_shell_altar", 58, 104, 5, "core"), ("fw_fallen_statue", 142, 138, 7, "core"), *_rows("temple_column", 8, (170, 184, 198), (78, 97)), ("rf_summoning_circle", 184, 87, 6, False), ("grotto_serpent_skeleton", 22, 24, 7, "core"), ("grotto_ship_bow", 220, 190, 8, "core"), ("grotto_anchor", 180, 202, 5, "core"),
                  *[(n, x, y, h, "wall") for n, x, y, h in (("naga_statue", 88, 72, 9), ("grotto_kelp_stalks", 92, 116, 6), ("grotto_kelp_stalks", 150, 58, 6), ("grotto_glow_coral", 100, 62, 5), ("grotto_glow_coral", 140, 112, 5))]],
        bits=[("grotto_tide_pool", 2), ("bones_2", 1)]),
}

CHESTS = [(226, 60), (12, 130)]
PACKS = [        # (level, [(x, y, who[, a level of their own])])
        (None, [(118, 191, "Naga Warrior"), (116, 191, "Naga Warrior"), (118, 189, "Naga Warrior"), (120, 190, "Murloc Hydra")]),
        (None, [(135, 196, "Murloc Hydra"), (134, 196, "Murloc Hydra"), (135, 194, "Murloc Hydra"), (135, 198, "Naga Warrior")]),
        (None, [(119, 135, "Naga Warrior"), (118, 135, "Naga Warrior"), (119, 133, "Naga Warrior"), (119, 137, "Naga Warrior")]),
        (None, [(185, 186, "Murloc Hydra"), (183, 186, "Murloc Hydra"), (185, 184, "Naga Warrior")]),
        (None, [(207, 190, "Murloc Hydra"), (205, 190, "Naga Warrior"), (207, 192, "Murloc Hydra")]),
        (None, [(156, 136, "Naga Warrior"), (155, 136, "Murloc Hydra"), (156, 134, "Naga Warrior"), (156, 138, "Naga Warrior")]),
        (None, [(167, 85, "Naga Warrior"), (167, 87, "Naga Warrior"), (169, 85, "Murloc Hydra"), (166, 83, "Murloc Hydra")]),
        (None, [(197, 86, "Murloc Hydra"), (197, 84, "Murloc Hydra"), (199, 86, "Murloc Hydra"), (195, 84, "Naga Warrior")]),
        (None, [(47, 88, "Naga Warrior"), (47, 86, "Murloc Hydra"), (49, 88, "Murloc Hydra"), (45, 87, "Murloc Hydra")]),
        (None, [(171, 101, "Naga Warrior"), (171, 103, "Murloc Hydra"), (173, 101, "Murloc Hydra")]),
        (None, [(119, 53, "Naga Warrior"), (118, 53, "Murloc Hydra"), (119, 51, "Naga Warrior"), (119, 55, "Naga Warrior")]),
        (None, [(120, 76, "Murloc Hydra"), (118, 76, "Murloc Hydra"), (120, 74, "Naga Warrior")]),
        (None, [(144, 70, "Murloc Hydra"), (144, 68, "Naga Warrior"), (146, 70, "Murloc Hydra"), (142, 69, "Murloc Hydra")]),
        (None, [(112, 64, "Murloc Hydra"), (111, 64, "Murloc Hydra"), (112, 62, "Naga Warrior"), (112, 66, "Naga Warrior")]),
        (None, [(99, 14, "Naga Warrior"), (98, 14, "Murloc Hydra"), (99, 12, "Naga Warrior"), (99, 16, "Murloc Hydra")]),
        (None, [(120, 26, "Murloc Hydra"), (118, 26, "Naga Warrior"), (120, 24, "Murloc Hydra")]),
        (None, [(140, 11, "Naga Warrior"), (138, 11, "Naga Warrior"), (140, 9, "Murloc Hydra")]),
        (None, [(62, 16, "Naga Warrior"), (60, 16, "Naga Warrior"), (64, 16, "Naga Warrior"), (58, 16, "Murloc Hydra")]),
]
PLANS[NAME].update(region=REGION, slug=SLUG[NAME], baked=BAKED, desc=DESC[NAME], effects=EFFECTS, packs=PACKS, chests=CHESTS, fixed_spawns=True,
                   door=PORTAL, size=(240, 220))
KIT = CaveKit("blackfathom_deeps", PLANS)
SKIPPED = KIT.E.SKIPPED


def build(name=NAME):
    return KIT.build(name)


def generate_blackfathom_deeps():
    return KIT.generate(NAME)


if __name__ == "__main__":
    z = generate_blackfathom_deeps()
    print(NAME, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in SKIPPED])
