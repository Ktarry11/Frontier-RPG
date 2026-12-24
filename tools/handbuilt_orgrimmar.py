"""
Hand-built Orgrimmar (200x200): the Horde capital, in a canyon the Doomhammer made (redrawn 23 Dec 2026).

Kyle, 23 Dec 2026: "Orgrimmar still feels a bit....square in square in square lol", and "I look at other capitals like the timbermaw,
UC, aurelion....then along comes org and I'm like wtf".

WHAT YOU'D TELL A FRIEND: it's built in the dent. There wasn't an Orgrimmar when the Integration was done with this piece of Durotar, only
a cliff, so Thrall walked up to it and hit it once. The market's in the print of the hammer's head, the avenue up from the gate's the
print of the haft, and everywhere the rock cracked is a valley with people living in it.

So there's no wall anywhere inside it and no street that meets another square. Seven valleys run out from the market like the cracks in a
dropped plate, wide enough to ride down four abreast, and a narrow back way joins each one to the next, so there's always another way round.

This module owns the TILE data and the analytic landform fields the baker (tools/bake_orgrimmar.py) paints from, so collision and
painting can't drift apart. Every object is placed at an explicit coordinate (no random scatter).

HARD CONTRACTS
  portal   (100,197) -> Durotar (65,26)        (world/portal_manager.py)
  portal   (134,1) -> West Azshara (120,196), the north gate (17 Nov 2026)
  portal   Ragefire Chasm entrance in the Cleft of Shadow (RAGEFIRE below)
  NPC ids  are referenced by data/quests/*.json - positions are written back to
           data/npcs/*.json by tools/sync_orgrimmar_npcs.py
"""
import os

import numpy as np
from PIL import Image

from tools.zone_shapes import Shapes, kit_zone
from world.tilemap import Tilemap
from world.chunk_paths import exists as _chunk_exists  # noqa: E402  (.webp, .jpg or .png)

DP = "assets/tiles/dungeon_props/"
BLD = "assets/buildings/"
ENT = "assets/tiles/cave_entrances/"
OP = "assets/tiles/orgrimmar/props/"
BAKED_DIR = "assets/tiles/orgrimmar_city/baked"
W, H = 200, 200
GATE_PORTAL = (100, 197)
#: the north gate (17 Nov 2026): the canyon between the Magic Quarter and the Valley of Honor runs on north through the
#: rim to Azshara (tools/handbuilt_azshara_west.py). Arrival = 2 tiles below the tile they give, so (134,5) coming in.
NORTH_PORTAL = (134, 1)

# ------------------------------------------------------------------ the land
S = Shapes(W, H, 300)
_s = S.stroke
#: the print of the hammer: the head (the market) and the haft (the avenue from the gate)
HEAD = S.poly([(66, 86), (69, 77), (124, 65), (131, 70), (138, 108), (135, 117), (80, 129), (73, 124)], 0.35, smooth=False, seed=1)
HAFT = S.poly([(99, 118), (113, 115), (109, 206), (92, 206)], 0.3, smooth=False, seed=2)
#: the cracks: district -> its valley
VALLEYS = {
    "gate":   _s([(100, 206), (100, 186), (98, 166), (101, 146), (103, 124)], [22, 26, 54, 48, 24], 2.2, seed=3),
    "low":    _s([(78, 120), (64, 132), (46, 148), (34, 168), (34, 190)], [13, 24, 37, 38, 28], 2.4, seed=4),
    "pens":   _s([(128, 114), (142, 128), (160, 148), (174, 176)], [13, 28, 42, 34], 2.4, seed=5),
    "forge":  _s([(70, 102), (52, 102), (32, 95), (16, 84)], [13, 31, 39, 24], 2.4, seed=6),
    "wisdom": _s([(76, 80), (62, 64), (44, 46), (26, 24)], [13, 27, 46, 36], 2.6, seed=7),
    "wyvern": _s([(97, 74), (92, 58), (90, 36), (95, 16)], [13, 30, 42, 30], 2.4, seed=8),
    "honor":  _s([(126, 74), (140, 61), (160, 44), (180, 28)], [13, 28, 45, 34], 2.4, seed=9),
    "cleft":  _s([(134, 95), (147, 100), (170, 95), (188, 104)], [10, 21, 39, 28], 3.0, seed=11),
}
#: the back ways between one valley and the next, and the road north to Azshara
BACK_WAYS = S.many([
    _s([(134, -6), (134, 14), (131, 34), (137, 56)], [12, 12, 14, 16], 0.8, seed=10),
    _s([(28, 52), (18, 68), (22, 86)], [11, 10, 12], 1.0, seed=12), _s([(20, 100), (14, 122), (30, 150)], [12, 17, 13], 1.0, seed=13),
    _s([(58, 40), (76, 30)], 11, 1.0, seed=14), _s([(104, 40), (118, 34), (132, 34)], [11, 10, 11], 1.0, seed=15),
    _s([(174, 54), (187, 71), (180, 88)], [11, 10, 12], 1.0, seed=16), _s([(180, 108), (188, 128), (174, 148)], [12, 10, 12], 1.0, seed=17),
    _s([(48, 172), (66, 178), (84, 166)], [13, 10, 12], 1.0, seed=18), _s([(114, 168), (132, 174), (156, 164)], [12, 10, 13], 1.0, seed=19)])
#: the melt out of Ragefire runs up behind the Low Homes to the Forge Row, and that's what the forges burn
LAVA = _s([(20, 186), (15, 170), (14, 150), (9, 134), (9, 116), (14, 103)], [2.4, 3.6, 4.2, 4.6, 4.2, 3.0], 0.7, seed=21)
#: the land the city stands on: everything else is rock
_FLOOR = S.many(list(VALLEYS.values()) + [HEAD, HAFT, BACK_WAYS, LAVA.grow(0.8)])
#: rainwater the shamans asked for
POOL = S.ell(54, 40, 5.2, 3.6, 20, 0.7, seed=22)
CRACKS = S.many([_s([(x, y), (x + dx * .5 + wx, y + dy * .5 + wy), (x + dx, y + dy)], [2.2, 1.3, 0.4], 0.3, smooth=False, seed=30 + i) for i, (x, y, dx, dy, wx, wy) in enumerate([
    (68, 80, -20, -18, 3, 1), (97, 71, -5, -24, 3, 0), (127, 68, 24, -20, -2, -3), (137, 95, 26, 2, 0, 4), (134, 114, 20, 20, 3, -2), (76, 126, -20, 18, 2, 3), (68, 100, -26, -4, 0, -4),
    (112, 67, 6, -14, 2, 0), (110, 122, 14, 26, -3, 2), (88, 128, -8, 26, 3, 0)])])

# painted routes (waypoints, width in tiles)
ROADS = {
    "gate":   ([(100, 199), (101, 170), (104, 140), (106, 118)], 9.0),
    "north":  ([(134, 0), (134, 14), (131, 34), (137, 54), (134, 66), (124, 78)], 6.0),
    "wisdom": ([(78, 84), (62, 64), (44, 46), (30, 37)], 6.0),
    "wyvern": ([(98, 78), (92, 58), (91, 40), (92, 33)], 6.0),
    "honor":  ([(134, 66), (150, 52), (166, 42), (176, 34)], 6.0),
    "cleft":  ([(130, 96), (147, 101), (168, 98), (186, 104)], 5.0),
    "pens":   ([(128, 112), (142, 128), (160, 150), (172, 176)], 6.0),
    "low":    ([(80, 118), (64, 132), (46, 150), (35, 168), (34, 184)], 6.0),
    "forge":  ([(74, 102), (52, 103), (34, 98), (20, 90)], 6.0),
    "b_wf":   ([(38, 42), (24, 58), (18, 70), (22, 90)], 4.0),
    "b_fl":   ([(24, 94), (18, 112), (19, 128), (30, 146), (42, 154)], 4.0),
    "b_ww":   ([(46, 47), (60, 39), (76, 30), (90, 34)], 4.0),
    "b_wn":   ([(91, 42), (106, 40), (118, 34), (132, 36)], 4.0),
    "b_hc":   ([(168, 42), (177, 56), (187, 71), (180, 88), (172, 98)], 4.0),
    "b_cp":   ([(178, 100), (184, 114), (188, 128), (176, 146), (164, 154)], 4.0),
    "b_lg":   ([(38, 164), (50, 172), (66, 178), (84, 166), (100, 162)], 4.0),
    "b_gp":   ([(101, 166), (118, 170), (132, 174), (152, 165), (164, 156)], 4.0),
}

BUILDING_SCALE = 1.3   # a capital's buildings are bigger than a hamlet's
RIM = 5.0           # the rock is never thinner than this at the map's edge


# ORGRIMMAR WAS BUILT OUT OF STARTER ARCHITECTURE. Kyle, 7 Nov: "you can also
# replace some buildings in org with better Horde buildings if you want. Not
# all, just some..logically."
#
# The capital of the Horde had four generic_tent_a, six generic_hut_*, two
# shamans_hut, an elders_tent and a hide_tanners_hut in it - exactly the set
# claude/orc_building_prompts.md was commissioned to replace, in its own words:
# "Valley-of-Trials starter architecture... a clan that has just landed and is
# living rough, which was right for Durotar and is wrong everywhere else."
# Thirty proper orc buildings have existed since 1 Nov; Orgrimmar got none.
#
# SOME, LOGICALLY - 24 of 61, matched by FUNCTION: the quartermaster gets the
# quartermaster's post, the leatherworker the tannery hall, the stablemaster the
# warbeast stable, the clan hall becomes a war hall. DELIBERATELY LEFT: the
# bazaar's tents and stall rows, because a market of awnings is right; and the
# smugglers' quarter shacks, because a den that looks like a proper building is
# not a den. Rough is the point in both.
#
# THE TOWN SHEET, 14 Nov (claude/orc_building_prompts_2.md). Sheet 1 was a garrison, so the
# bank, auction house and flight roost were still borrowed (valley_bank, auction_house,
# zep_tower_orc), homes were huts, and the warlocks and rogues lived in Forsaken buildings.
# Those got the town sheet's own: orc_bank, orc_auction_hall, orc_wyvern_roost, orc_houses,
# orc_shadow_den. The bazaar and the smugglers' den stay rough, for the reason above.

_TREES = {}


def road_dist(gx, gy, names=None):
    from scipy.spatial import cKDTree
    from tools.terrain_painter import Painter
    q = np.stack([np.ravel(gx), np.ravel(gy)], 1)
    best = None
    for n in (names or ROADS):
        if n not in _TREES:
            pts, w = ROADS[n]
            _TREES[n] = (cKDTree(Painter.spline(pts)), w)
        tree, w = _TREES[n]
        d, _ = tree.query(q)
        e = (w * 0.5) - d
        best = e if best is None else np.maximum(best, e)
    return best.reshape(np.shape(gx))


def cliff_field(gx, gy):
    """>0 in the rock (tiles)."""
    gx, gy = np.asarray(gx, float), np.asarray(gy, float)
    land = _FLOOR(gx, gy)
    edge = np.minimum(np.minimum(gx, W - gx), np.minimum(gy, H - gy)) - RIM
    gates = np.maximum(np.minimum(8.0 - np.abs(gx - 100.0), gy - 184.0), np.minimum(5.0 - np.abs(gx - 134.0), 14.0 - gy))     # the two ways out
    return np.maximum(-np.maximum(np.minimum(land, edge), gates), -30.0)


def wet_field(gx, gy):
    """>0 in the melt or the shamans' pool: nobody walks there."""
    return np.maximum(LAVA(gx, gy), POOL(gx, gy))


def fields(gx, gy):
    n = np.full(np.shape(gx), -9.0)
    return dict(cliff=cliff_field(gx, gy), shallow=n, deep=n)


_ASPECT = {}


def _aspect(path):
    if path not in _ASPECT:
        with Image.open(path) as im:
            _ASPECT[path] = im.size[0] / im.size[1]
    return _ASPECT[path]


_RIDGE = HEAD.grow(1.4) - HEAD
kit_zone(globals(), sunk=[(HEAD, 1.5), (HAFT, 0.9), (CRACKS, 1.0), (LAVA, 1.6), (POOL, 0.8)], rock_h=3.4,
         ground=[("paved", ("sky/ground/ff_ash_cobbles.png", 0.80, 0.55, (1.14, 0.96, 0.84)), HEAD + HAFT, 5.4, 0.3),
                 ("crack", ("mulgore/ground/mu_burial_earth.png", 0.70), CRACKS - HEAD, 2.4, 0.4),
                 ("rubble", ("mulgore/ground/na_mesa_clay.png", 0.92, 0.9), _RIDGE, 2.6, 0.7),
                 ("bank", ("deadwind/ground/dw_root_soil.png", 0.55), LAVA.grow(1.6), 2.6, 0.7)],
         floor=[("lava", ("searing_gorge/materials/sg_molten.png", 1.75, 1.15, (1.12, 0.86, 0.7)), LAVA), ("pool", ("desolace/ground/ds_spring_water.png", 1.0), POOL)],
         glows=[(LAVA, (255, 110, 30), 8.0, 0.5)])


# ----------------------------------------------------------------- NPC spots
NPC_POSITIONS = {
    # ---- the Gate Ward
    "durotar_thunder_ridge_scout": (106, 191), "durotar_skull_rock_patrol": (94, 190), "durotar_burning_blade_warden": (117, 172),
    "org_alchemist_2": (85, 185), "org_leatherworker": (80, 164), "org_tailor": (117, 153), "org_supplies": (121, 164),
    # ---- the Valley of Wisdom
    "org_thrall": (28, 31), "org_elder_2": (17, 34), "org_scout": (39, 31), "org_shaman_trainer": (47, 27), "org_shaman_trainer_2": (28, 50),
    "org_reagent_vendor": (60, 48), "orgrimmar_quartermaster": (43, 62), "orgrimmar_provisioner": (52, 69), "orgrimmar_elixir_trader": (70, 63),
    "mk_org_weaponsmith": (47, 96), "mk_org_brewer": (77, 48), "mk_org_leather": (87, 156), "mk_org_armourer": (57, 116),
    # ---- the Wyvern Terrace
    "org_mage_trainer": (92, 27), "org_enchanter": (77, 39), "org_engineer": (106, 32), "org_flight_master": (81, 61), "org_innkeeper": (103, 60),
    "mailbox_org_innkeeper": (99, 61), "ak_org": (108, 52), "callboard_orgrimmar": (97, 67), "cbq_orgrimmar": (92, 69), "rq_healer_ushara": (75, 66),
    "mk_org_curio": (99, 21), "mk_black_market": (112, 38),
    # ---- the Valley of Honor
    "org_hunter": (162, 63), "org_stablemaster": (183, 47), "org_beast_vendor": (154, 33),
    # ---- the Forge Row
    "org_smith": (32, 93), "org_warrior_trainer": (46, 115), "org_weaponsmith": (54, 94), "rq_urgha_redmane": (62, 104),
    "spm_smith": (20, 99), "pt_org_forge": (39, 98), "pt_org_wood": (30, 104), "pt_org_herbs": (62, 72), "pt_org_hide": (72, 163),
    # ---- the Cleft of Shadow
    "org_warlock_trainer": (163, 91), "org_summoning_master": (176, 108), "orgrimmar_alchemist": (185, 96), "org_demonic_vendor": (163, 110),
    "org_rogue_trainer": (156, 108), "org_poison_vendor": (148, 93),
    # ---- the Wolf Pens
    "org_mount_vendor": (151, 134), "org_stable_master_2": (166, 146), "org_riding_trainer": (152, 142),
    # ---- the market: the bank and the auction hall face each other across it, and the stalls go round in a ragged ring
    "org_banker": (79, 95), "org_auctioneer": (124, 93), "rq_conor_murphy": (84, 121), "fq_orgrimmar": (93, 82), "cg_orgrimmar": (123, 111),
    "callboard_guild_orgrimmar": (127, 112), "mk_org_butcher": (89, 111),
    "org_market_trader_1": (80, 81), "org_market_food": (106, 77), "org_market_herbs": (82, 105), "org_market_jewelcrafter": (117, 77),
    "org_market_fisher": (130, 90), "org_market_furrier": (76, 110), "org_market_scribe": (118, 101), "org_market_relics": (133, 109),
    "org_market_baker": (95, 120), "org_market_florist": (113, 88), "org_market_spices": (119, 115), "org_market_toys": (88, 90),
}
RECRUITS = {"dan_warrior": (100, 90), "esteban_bloodmage": (187, 124)}
FORGE = (36, 92)
RAGEFIRE = (34, 184)          # portal tile in the Ragefire mouth (arrival = 2 tiles north)


class Layout:
    def __init__(self):
        self.zone = Tilemap("Orgrimmar", W, H,
                            "The great orcish capital. Towering walls, forges burning, "
                            "war banners flying. A true seat of Horde power.")
        self.z = self.zone
        self.z.region = "Durotar"
        self.skipped = []
        self.placed = 0
        self.npc_xy = []

    def road_clear(self, x, y, margin=0.9):
        return road_dist(np.array([x + 0.5]), np.array([y + 0.5]))[0] < -margin

    def _try(self, path, wt, height, cx, base_y, solid, fraction, road_ok, allow_overlap, portal_ok):
        z = self.z
        ax, ay = cx - wt // 2, base_y - height + 1
        core = []
        rows = max(1, round(height * fraction))
        for y in range(ay, ay + height):
            for x in range(ax, ax + wt):
                if solid is True or (solid == "core" and y >= ay + height - rows
                                     and ax + int(wt * 0.2) <= x < max(ax + int(wt * 0.8), ax + int(wt * 0.2) + 1)):
                    core.append((x, y))
        probe = core or [(cx, base_y)]
        for (x, y) in probe:
            if not (0 <= x < W and 0 <= y < H):
                return "off-map", core, ax, ay
            if z.collision_layer[y][x] is not None and not allow_overlap:
                return "overlaps solid", core, ax, ay
            if any(abs(x - nx) <= 1 and abs(y - ny) <= 1 for nx, ny in self.npc_xy):
                return "NPC", core, ax, ay
            if not portal_ok and abs(x - GATE_PORTAL[0]) <= 2 and abs(y - GATE_PORTAL[1]) <= 2:
                return "portal", core, ax, ay
            if not road_ok and not self.road_clear(x, y, 0.6):
                return "road", core, ax, ay
        return None, core, ax, ay

    def prop(self, name, cx, base_y, height, solid="core", fraction=0.4, road_ok=False,
             path_dir=DP, allow_overlap=False, nudge=2, portal_ok=False):
        path = f"{path_dir}{name}.png" if not name.endswith(".png") else f"{path_dir}{name}"
        if not os.path.exists(path):
            raise FileNotFoundError(path)
        z = self.z
        wt = max(1, round(height * _aspect(path)))
        offs = sorted(((dx, dy) for dx in range(-nudge, nudge + 1) for dy in range(-nudge, nudge + 1)),
                      key=lambda d: (d[0] ** 2 + d[1] ** 2, abs(d[0])))
        first_bad = None
        for (dx, dy) in offs:
            bad, core, ax, ay = self._try(path, wt, height, cx + dx, base_y + dy, solid, fraction,
                                          road_ok, allow_overlap, portal_ok)
            if first_bad is None:
                first_bad = bad
            if bad is None:
                z.add_landmark(path, ax, ay, wt, height, solid=False)
                for (x, y) in core:
                    if z.interaction_layer[y][x] is None:
                        z.collision_layer[y][x] = "landmark"
                self.placed += 1
                return True
        self.skipped.append((name, cx, base_y, first_bad))
        return False

    def bld(self, name, cx, base_y, height, **kw):
        height = int(round(height * BUILDING_SCALE))
        kw.setdefault("path_dir", BLD)
        kw.setdefault("fraction", 0.5)
        return self.prop(name, cx, base_y, height, **kw)

    def row(self, name, xs, base_y, height, **kw):
        return sum(bool(self.prop(name, x, base_y, height, **kw)) for x in xs)


def _terrain(L):
    z = L.z
    z.fill("stone", "base")
    ys, xs = np.mgrid[0:H, 0:W]
    F = fields(xs + 0.5, ys + 0.5)
    rd = road_dist(xs + 0.5, ys + 0.5)
    wet = wet_field(xs + 0.5, ys + 0.5)
    for y in range(H):
        for x in range(W):
            if F["cliff"][y, x] > 0:
                z.set_tile(x, y, "cliff", "collision")
            elif wet[y, x] > 0.2:
                z.collision_layer[y][x] = "deep_water"
            elif rd[y, x] > 0:
                z.set_tile(x, y, "path", "base")


def _portals(L):
    z = L.z
    px, py = GATE_PORTAL
    z.collision_layer[py][px] = None
    z.set_tile(px, py, "portal", "interaction")
    nx, ny = NORTH_PORTAL
    z.collision_layer[ny][nx] = None
    z.set_tile(nx, ny, "portal", "interaction")
    rx, ry = RAGEFIRE
    z.collision_layer[ry][rx] = None
    z.set_tile(rx, ry, "portal", "interaction")


def _dress(L):
    p, b, row = L.prop, L.bld, L.row
    z = L.z
    L.npc_xy = list(NPC_POSITIONS.values()) + list(RECRUITS.values()) + [FORGE]
    op = lambda name, cx, by, h, **kw: p(name, cx, by, h, path_dir=OP, **kw)

    def pair(name, x, y, dx, h, **kw):                   # one either side of something
        for q in (-dx, dx):
            op(name, x + q, y, h, road_ok=True, nudge=1, **kw)

    # ================================================================ THE GATE WARD
    b("orgrimmar_gate", 100, 184, 16, solid=False, road_ok=True, allow_overlap=True, nudge=0)
    p("vot_rock_arch", 100, 198, 7, solid=False, road_ok=True, portal_ok=True, allow_overlap=True, nudge=0)
    pair("war_banner", 101, 172, 7, 7)
    pair("orc_brazier", 102, 158, 7, 5)
    pair("war_banner", 104, 144, 8, 7)
    pair("orc_brazier", 105, 131, 8, 5)
    b("orc_healer_house", 82, 181, 7, nudge=3)             # alchemist
    p("vot_crate_stack", 91, 158, 3)
    b("orc_tannery_hall", 78, 160, 8, nudge=3)             # leatherworker
    p("vot_hide_rack", 86, 158, 3)
    p("vot_hide_rack", 84, 153, 3)
    b("orc_house_row", 87, 145, 6, nudge=3)
    b("orc_crafter_house", 117, 150, 7, nudge=3)           # tailor
    p("vot_hide_rack", 122, 153, 3)
    b("orc_storehouse", 121, 161, 6, nudge=3)              # supplies
    p("rf_supply_crates", 116, 164, 4)
    p("vot_broken_cart", 114, 178, 4)
    b("orc_guard_post", 118, 182, 6, nudge=3)
    

    # ================================================================ THE NORTH GATE (the Azshara road)
    p("vot_rock_arch", 134, 3, 7, solid=False, road_ok=True, portal_ok=True, allow_overlap=True, nudge=0)
    op("war_banner", 129, 16, 6, nudge=1)
    op("war_banner", 139, 16, 6, nudge=1)
    b("orc_wall_tower", 126, 29, 6, nudge=3)

    # ================================================================ THE VALLEY OF WISDOM: the Warchief at the top of it
    b("warchiefs_hall", 28, 28, 15, nudge=1)
    pair("orc_brazier", 28, 34, 7, 6)
    pair("war_banner", 28, 38, 9, 7)
    op("skull_tusk_cluster", 14, 30, 6)
    b("orc_earth_lodge", 48, 24, 8, nudge=3)
    p("vot_totem_pole", 40, 26, 7)
    b("orc_spirit_lodge", 26, 47, 8, nudge=3)
    p("vot_totem_pole", 34, 51, 7)
    b("orc_herbalist_house", 64, 46, 7, nudge=3)           # reagents, by the pool
    b("orc_totem_court", 48, 35, 6, nudge=2)
    b("orc_quartermaster_post", 42, 59, 7, nudge=3)
    p("bbc_weapon_rack", 36, 62, 3)
    b("orc_supply_store", 53, 66, 7, nudge=3)              # provisioner
    p("vot_crate_stack", 59, 71, 3)
    b("orc_elder_house", 70, 60, 7, nudge=3)               # elixirs
    b("orc_watch_tower", 60, 62, 7, nudge=9)

    # ================================================================ THE WYVERN TERRACE
    b("orc_training_hall", 93, 24, 11, nudge=2)
    pair("war_banner", 93, 30, 7, 6)
    b("orc_warlock_tower", 77, 36, 9, nudge=3)             # enchanter
    b("orc_engineer_shop", 106, 29, 7, nudge=3)
    p("rf_tool_rack", 111, 30, 3)
    p("wizard_desk", 84, 41, 4)
    p("bbc_bookshelf", 81, 41, 5)
    p("spirit_brazier", 86, 46, 6, road_ok=True)
    p("spirit_brazier", 97, 46, 6, road_ok=True)
    b("orc_wyvern_roost", 81, 58, 11, nudge=2)
    b("orc_inn", 103, 57, 9, nudge=2)
    p("vot_crate_stack", 109, 60, 3)
    b("orc_brew_house", 72, 47, 6, nudge=3)

    # ================================================================ THE VALLEY OF HONOR
    b("orc_war_hall", 178, 31, 12, nudge=2)
    op("skull_tusk_cluster", 168, 32, 6)
    op("skull_tusk_cluster", 190, 34, 6)
    b("orc_kennel_block", 154, 30, 7, nudge=3)             # beast vendor
    p("vot_hide_rack", 160, 33, 3)
    b("orc_fighting_pit", 151, 45, 7, nudge=3)             # everybody ends up watching
    b("orc_barracks_longhouse", 162, 60, 8, nudge=3)       # hunters
    p("vot_archery_target", 153, 65, 4)
    p("vot_archery_target", 147, 67, 4)
    b("orc_warbeast_stable", 183, 45, 8, nudge=3)
    p("kennel_cage_worg", 176, 49, 4)
    b("orc_stone_watch_tower", 143, 47, 8, nudge=3)

    # ================================================================ THE FORGE ROW
    b("orc_war_forge", 30, 90, 13, nudge=2)
    p("rf_ore_cart", 24, 85, 4, nudge=9)
    p("rf_tool_rack", 40, 93, 4)
    p("rf_supply_crates", 20, 97, 4)
    b("orc_armoury", 54, 91, 8, nudge=3)
    b("orc_smokehouse", 26, 110, 6, nudge=3)
    b("orc_siege_workshop", 38, 118, 8, nudge=3)
    p("vot_training_dummy", 44, 109, 4)
    p("vot_training_dummy", 48, 112, 4)
    p("vot_training_dummy", 36, 107, 4)
    b("orc_townhouse", 58, 114, 8, nudge=3)
    op("orc_brazier", 45, 99, 5)
    op("orc_brazier", 45, 107, 5)

    # ================================================================ THE CLEFT OF SHADOW
    b("orc_shadow_den", 166, 88, 10, nudge=3)
    b("orc_house_small", 148, 91, 6, nudge=3)              # poisons
    b("orc_townhouse", 150, 113, 7, nudge=4)               # rogues
    b("orc_supply_store", 163, 113, 7, nudge=3)            # demonic goods
    b("orc_forsaken_apothecary", 185, 94, 8, nudge=3)
    p("bbc_summon_circle", 176, 112, 7)
    for (x, y) in [(156, 95), (174, 91), (170, 106), (180, 112)]:
        p("bbc_fel_brazier", x, y, 6)
    p("bbc_fel_pylon", 191, 103, 6)
    p("rf_skull_spears", 141, 95, 5)
    p("rf_skull_spears", 141, 107, 5)
    p("bbc_idol", 187, 114, 6)

    # ================================================================ THE LOW HOMES, down to Ragefire's mouth
    b("orc_house_large", 62, 126, 7, nudge=3)
    b("orc_house_medium", 48, 138, 6, nudge=3)
    b("orc_house_row", 66, 145, 6, nudge=3)
    b("orc_house_small", 34, 144, 6, nudge=3)
    b("orc_house_medium_b", 56, 157, 6, nudge=3)
    b("orc_mess_hall", 28, 159, 7, nudge=3)
    b("orc_house_small_b", 48, 167, 5, nudge=3)
    b("generic_shack_b", 22, 172, 5, nudge=3)              # a smuggler's den
    p("rf_supply_crates", 27, 173, 3)
    p("vot_hide_rack", 30, 164, 3)
    b("orc_town_well", 52, 148, 4, road_ok=False, nudge=3)
    rx, ry = RAGEFIRE
    p("cave_entrance_banners", 34, 187, 14, path_dir=ENT, solid=False, road_ok=True,
      allow_overlap=True, nudge=0, portal_ok=True)
    for x in list(range(29, 31)) + list(range(38, 40)):    # rock shoulders either side of the mouth
        for y in range(183, 187):
            if z.collision_layer[y][x] is None:
                z.collision_layer[y][x] = "landmark"
    p("rf_obsidian_spikes", 24, 182, 6)
    p("rf_obsidian_spikes", 46, 182, 6)
    p("rf_brazier", 29, 177, 6)
    p("rf_brazier", 40, 177, 6)
    p("rf_lava_fissure", 45, 176, 5)

    # ================================================================ THE WOLF PENS
    b("taurajo_stables", 153, 130, 8, nudge=4)             # mounts
    b("orc_warbeast_stable", 167, 143, 9, nudge=3)
    b("orc_house_small", 150, 158, 6, nudge=3)
    b("orc_warbeast_stable", 181, 163, 8, nudge=3)
    b("taurajo_stables", 160, 178, 8, nudge=3)
    b("orc_bone_yard_shed", 178, 184, 7, nudge=3)
    for (n, x, y) in [("worg", 158, 137), ("worg", 148, 146), ("empty", 172, 158), ("worg", 174, 170), ("worg", 184, 172), ("empty", 170, 186)]:
        p(f"kennel_cage_{n}", x, y, 5)
    op("skull_tusk_cluster", 141, 120, 6)
    p("vot_hide_rack", 178, 148, 3)
    p("rf_supply_crates", 158, 166, 4)

    # ================================================================ THE MARKET, in the print of the hammer's head
    b("orc_bank", 78, 92, 9, nudge=2)
    b("orc_auction_hall", 124, 90, 9, nudge=2)
    for (n, x, y, h) in [("bazaar_stall_row", 82, 78, 6), ("orc_market_stalls", 106, 74, 6), ("generic_tent_a", 117, 74, 6), ("trading_post", 135, 84, 5),
                         ("mixed_trading_post", 82, 102, 6), ("generic_tent_b", 76, 107, 6), ("orc_covered_market", 89, 108, 6), ("trading_post", 118, 98, 6),
                         ("generic_tent_a", 132, 105, 5), ("bazaar_stall_row", 95, 117, 6), ("orc_market_stalls", 113, 85, 5), ("mixed_trading_post", 119, 112, 6),
                         ("generic_tent_b", 89, 87, 5), ("orc_trading_post", 126, 107, 5)]:
        b(n, x, y, h, nudge=2)
    op("skull_tusk_cluster", 101, 100, 14, road_ok=True, nudge=0)      # the Warchief's trophy, where the blow landed
    for (x, y) in [(93, 95), (109, 94), (94, 106), (110, 105)]:
        op("orc_brazier", x, y, 5, road_ok=True, nudge=1)
    for (x, y) in [(86, 82), (112, 79), (125, 117), (84, 115)]:
        p("vot_crate_stack", x, y, 3)
    b("orc_town_well", 98, 84, 4, road_ok=True)
    p("vot_war_drum", 90, 101, 4, road_ok=True)
    p("vot_war_drum", 112, 100, 4, road_ok=True)
    # a banner at the mouth of every valley
    for (x, y) in [(72, 86), (79, 76), (91, 74), (103, 71), (124, 70), (133, 77), (137, 90), (137, 102), (134, 110), (124, 119), (84, 126), (68, 96), (69, 108)]:
        op("war_banner", x, y, 5, nudge=1)

    # fixed interaction tile (smelting) beside the smith
    fx, fy = FORGE
    z.collision_layer[fy][fx] = None


def build_layout():
    L = Layout()
    _terrain(L)
    _portals(L)
    _dress(L)
    return L


def register_baked(zone, baked_dir=BAKED_DIR, chunk=20):
    """Register the baked painting as ground + water + obstacle chunks."""
    for cy in range(0, H, chunk):
        for cx in range(0, W, chunk):
            fn = f"{baked_dir}/ground_{cx}_{cy}.jpg"
            if not _chunk_exists(fn):
                raise FileNotFoundError(f"{fn} - run python3 tools/bake_orgrimmar.py")
            w, h = min(chunk, W - cx), min(chunk, H - cy)
            zone.add_ground_chunk(fn, cx, cy, w, h)
            zone.ground_chunks[-1]["exact"] = True
            zone.add_water_chunk(fn, cx, cy, w, h)
            zone.add_obstacle_chunk(fn, cx, cy, w, h)


#: the districts, where the townsfolk live (Kyle, 22 Nov 2026: "ensure ALL towns are actually populated", and "capitals can
#: be 50+"). Orgrimmar's own valleys where they're known, made-up names for the rest. (key, x, y, w, h, display name)
SUBZONES = [
    ("Orgrimmar", 0, 0, W, H, None),
    ("The Valley of Wisdom", 0, 0, 66, 70, None),
    ("The Wyvern Terrace", 66, 0, 74, 66, None),
    ("The Valley of Honor", 140, 0, 60, 66, None),
    ("The Forge Row", 0, 70, 66, 66, None),
    ("The Valley of Strength", 66, 66, 74, 70, None),
    ("The Cleft of Shadow", 140, 66, 60, 70, None),
    ("The Low Homes", 0, 136, 64, 64, None),
    ("The Gate Ward", 64, 136, 80, 64, None),
    ("The Wolf Pens", 144, 136, 56, 64, None),
]


def generate_orgrimmar():
    L = build_layout()
    register_baked(L.zone)
    for row in SUBZONES:
        L.zone.add_subzone(*row)
    return L.zone
