"""
The kit for rebuilt caves (Kyle, 22 Dec 2026: "revamping old Dungeons and caves. Like all of them throughout the game", "make
them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible").

One plan a cave, and the plan holds everything: shape, ground, walls, water, light, props and who's in it. The building is Dire
Maul's (tools/handbuilt_dire_maul.py), the way Un'Goro's and Silithus's caves were built.

    KIT = CaveKit("plaguelands", PLANS)          # in a tools/handbuilt_*.py
    KIT.build(name) -> (zone, builder)           KIT.generate(name) -> the zone the game loads
    PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_plaguelands_caves [slug ...] [--preview DIR]
    PYTHONPATH=. python3 tools/cave_kit.py secrets tools.handbuilt_plaguelands_caves     # find the old secrets new walls

A plan is a dict:
    size, door, start, desc, region, slug, baked, seed
    rooms       name -> room(shape, floor, wall=, edge=, bits=)    a name starting "_" is ground only, not a place
    links       (points, width, floor)                      5 or wider, so nobody walks single file
    walls       wall key -> (texture, brightness); "wall" is what the links get
    floors      floor key -> (texture, brightness)
    pools       [(cx, cy, rx, ry, turn)], water=(shallow, brightness, deep, brightness)
    more_doors  [(x, y)] any door after the first; link it to a room yourself
    solid_floors (floor key,) floors you can see and not cross: a lava lake with islands in it. Rooms named "_under..." are painted first,
                then the links, then the rest, so a lake is an "_under" room and a causeway goes over it
    solid_pools True where the pools are lava or a hole, so nobody wades across them (or how much of the pool is, 0 to 1)
    effects     what the air's like (shade, light, weather), where world/zone_effects.py doesn't already say
    glows       [("pool" or a floor key, colour, tiles, strength)]; torches, lamps and the rest light themselves
    bosses      [(x, y, name)], final=, chests=[(x, y)]
    areas       {name: (x0, y0, x1, y1)} a named place made of more than one room
    packs       [(level, [(x, y, creature)])] a dungeon's trash, placed by hand; without it a cave rolls its own
    dressing    [(prop, x, y, height, "core" | "wall" | False)]
    floor_shapes {key: (floor key, shape)} drawn on the floor with a clean curved edge (rings, petals, heaps, strata), later ones over earlier;
                shape(x, y) takes arrays of tiles and is over 0 inside. contours(), petals() and heaps() below make them. Paint only: it moves nothing
    bits        [(prop, height)] low things lying about in the middle of the floor, walked straight over
    edge        [(prop, height)] for along the walls of any room that hasn't its own
RULES THE KIT HOLDS: every link is at least 5 wide, every room can be reached, and a prop that finds no room is reported.
"""
import importlib
import importlib.util
import json
import math
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def room(shape, floor, wall=None, edge=None, bits=None):
    return dict(shape=shape, floor=floor, when="ruin", wall=wall or "wall_r", edge=edge, bits=bits)


def rect(x0, y0, x1, y1, cut=0):
    return ("rect", x0, y0, x1, y1, cut)


def lobes(*e):
    return ("lobes", list(e))


def poly(*pts):
    """A room with corners. It carries an ellipse as well, for whatever only needs to know roughly where it is."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    e = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2)
    return ("lobes", [tuple(int(round(v)) for v in e)], list(pts))


def _wobble(x, y, seed):
    import numpy as np
    return np.sin(x * .31 + seed) * .5 + np.sin(y * .37 + x * .11 + seed * 1.7) * .5 + np.sin((x - y) * .19 + seed * 2.3) * .6


def contours(key, blobs, bands, rough=.05, seed=1, turn=0.0, jag=0.0):
    """Rings that follow the lie of the ground, the way strata do. blobs is [(cx, cy, rx, ry)]: the hollows. bands is [(floor key, how far out it
    reaches)], widest first, 1.0 being the edge of a hollow. jag makes the lines break like rock rather than flow like sand."""
    import numpy as np

    def far(x, y):
        out = None
        for (cx, cy, rx, ry) in blobs:
            u, v = x - cx, y - cy
            u, v = u * math.cos(turn) + v * math.sin(turn), -u * math.sin(turn) + v * math.cos(turn)
            d = np.sqrt((u / rx) ** 2 + (v / ry) ** 2)
            out = d if out is None else np.minimum(out, d) - .18 * np.exp(-np.abs(out - d) * 5)
        out = out + rough * _wobble(x, y, seed)
        if jag:
            out = out + jag * (np.abs(((x * .23 + y * .09 + seed) % 1) - .5) - .25)
        return out
    return {f"{key}_{i}": (floor, (lambda r: lambda x, y: (r - far(x, y)) * 3)(reach)) for i, (floor, reach) in enumerate(bands)}


def petals(key, cx, cy, rx, ry, bands, n=8, deep=.12, seed=0.0):
    """Rings with petals to them, for a floor that somebody's danced on. bands as contours()."""
    import numpy as np

    def far(x, y, i):
        u, v = (x - cx) / rx, (y - cy) / ry
        a = np.arctan2(v, u)
        return np.sqrt(u * u + v * v) * (1 + deep * np.cos(n * a + seed + i * math.pi))
    return {f"{key}_{i}": (floor, (lambda r, j: lambda x, y: (r - far(x, y, j)) * 3)(reach, i)) for i, (floor, reach) in enumerate(bands)}


def heaps(key, rows, seed=1):
    """Heaps of something tipped out on a floor: rows of (floor key, x, y, across). Each has a paler or darker heart if you give it a second row."""
    import numpy as np
    out = {}
    for i, (floor, cx, cy, r) in enumerate(rows):
        out[f"{key}_{i}"] = (floor, (lambda cx, cy, r, s: lambda x, y: (1 + .10 * _wobble(x * 2.2, y * 2.2, s) - np.sqrt(((x - cx) / r) ** 2 + ((y - cy) / (r * .7)) ** 2)) * r * .5)(cx, cy, r, seed + i * 1.9))
    return out


def _poly_cells(pts, W, H):
    import numpy as np
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.zeros((H, W), bool)
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
        if ay != by:
            g ^= ((yy + .5 > ay) != (yy + .5 > by)) & (xx + .5 < (bx - ax) * (yy + .5 - ay) / (by - ay) + ax)
    return g


#: things that give light, and what sort (the baker paints it onto the ground round them)
WARM, BLUE, GREEN, VIOLET, RED = (255, 176, 84), (110, 170, 255), (120, 225, 90), (170, 110, 255), (255, 92, 40)
PALE = (190, 255, 215)
LIGHTS = {"pale": (PALE, 2.4, .30), "warm": (WARM, 2.2, .34), "blue": (BLUE, 2.2, .34), "green": (GREEN, 2.4, .34), "violet": (VIOLET, 2.4, .32),
          "red": (RED, 2.2, .34)}
SHINES = {
    "pale": ("dc_bleached_cluster", "pw_float_lantern", "dm_lamp_w", "vz_water_mirror"),
    "warm": ("th_fire_pit", "uf_forge_lantern", "uf_longhall_hearth", "uf_great_crucible", "ab_furnace", "gz_dig_lamp", "dw_iron_lamp", "dm_candelabrum", "dh_lamp_post", "dh_street_lamp", "dh_camp_hearth", "dh_memorial_stone", "dh_lightwell_lit", "cs_camp_kettle", "wt_root_offerings", "wt_sap_blister", "wt_sap_drip", "ab_furnace", "ff_camp_fire", "wt_cook_shelter", "wt_skull_bonfire",
             "sk_stone_lantern", "campfire_ring", "fe_ogre_bonfire", "dw_iron_lamp", "sn_campfire", "den_torch", "sm_candelabra", "candelabra", "ql_lantern_post", "dg_chandelier", "dg_wall_torch", "ps_stone_hearth",
             "ps_elven_lamp_post", "rf_brazier", "vot_fire_pit", "bbc_candelabra", "sm_altar", "den_campfire_ashes", "si_tea_fire",
             "strat_ziggurat_brazier", "di_brazier", "kh_brazier", "na_barrel_brazier", "gs_brazier", "ip_brazier", "orc_brazier", "di_blast_furnace", "di_smeltery", "di_forge_anvil", "kh_forge", "kh_ancestor_shrine"),
    "blue": ("th_crystal_torch", "th_runestone", "uf_runestone", "uf_lightning_rod", "uf_chained_stormstone", "uf_engine_cradle", "uf_grafted_anvil", "ab_test_core", "sun_shell_brazier", "sun_summoning_pylon", "bs_lamp_post", "dh_spirit_lantern", "dh_wardstone_lit", "az_leyline_node", "az_mana_tower", "az_glow_shrooms", "grotto_shell_altar", "az_tide_altar",
             "cs_lamp_sign", "cs_cut_crystal_lantern", "cs_rope_rail_lantern", "sk_lightning_breach", "vy_lightning_spire", "vy_rune_pillar_lit", "ab_scroll_brazier", "ae_candelabra", "ab_storm_pillar",
             "wt_glow_crystals", "wt_glow_ferns", "wt_light_seed", "sk_crystal_blue", "ff_last_crystal", "sk_rune_circle_storm", "lk_updraft",
             "ab_quench_tank", "ab_glow_fan", "ab_sea_pen", "ab_glass_sponge", "ab_deep_clam", "sea_glow_clam", "dc_pillar_coral", "dc_giant_clam",
             "dc_oaren_lightpost", "dc_oaren_lantern_shrine", "ab_oaren_shrine", "ps_bog_lantern_post", "ps_fallen_lantern", "den_glow_mushrooms", "grotto_blue_brazier", "spirit_brazier", "grotto_glow_coral",
             "glow_coral_cluster", "ps_crystal_wardstone", "fr_crystal_vein", "fm_silver_brazier", "ud_arcane_brazier", "mz_frozen_eggs", "ud_crystal_float", "kh_lantern", "ashx_spirit_brazier", "dm_pylon_live", "vz_ancient_well"),
    "green": ("dw_egg_sacs", "dw_fume_vent", "dw_ooze_cauldron", "dw_glow_crater", "dw_seep_pool", "dw_slag_crystals", "pl_cauldron_live", "bbc_fel_brazier", "bbc_fel_bonfire", "bbc_fel_pylon", "scholo_alchemy_table", "pl_plague_mushrooms",
              "vot_fel_crystals", "fr_fel_mushrooms", "fw_fel_brazier", "fw_fel_crystals", "fw_fel_obelisk", "fw_demon_portal", "fw_shard_cage", "fw_summoning_dais"),
    "violet": ("gz_bronze_brazier", "gz_crystal_crewman", "gz_lattice_obelisk", "gz_floor_seam", "gz_offering_basin", "gz_hinge_pin", "gz_mirror_monolith", "ud_crystal_violet", "ab_glow_anemones", "ab_vent_cluster", "kf_naga_shrine", "fz_rune_stone", "dw_glass_spire", "dw_air_tear", "dw_stopped_fire", "scholo_ritual_stone", "pl_necro_obelisk", "ps_scourge_obelisk", "rf_void_crystals", "fr_ritual_circle", "ritual_circle"),
    "red": ("na_dark_brazier", "ab_crucible", "ab_casting_mould", "ab_slag_heap", "ab_black_smoker", "ab_vent_rock", "ab_ore_vent", "ritual_brazier", "rf_lava_stalagmite", "lava_spikes", "dw_ember_ash", "rf_lava_pool", "rf_lava_fissure", "bbc_lava_pool", "fz_slag_pool", "rf_summoning_circle", "rf_cult_circle"),
}
SHINE = {prop: k for k, props in SHINES.items() for prop in props}


def nearest_floor(zone, x, y, far=7):
    """The closest tile to (x, y) that you can stand on: for a pack on a map that isn't built by the kit."""
    return min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-far, far + 1) for dx in range(-far, far + 1)
                if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)))[1:]


class CaveKit:
    def __init__(self, tag, plans, narrowest=5):
        spec = importlib.util.spec_from_file_location(f"cave_engine_{tag}", Path(__file__).with_name("handbuilt_dire_maul.py"))
        self.E = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.E)
        self.plans = plans
        self.BOSSES = {n: {} for n in plans}
        self.CHESTS = {n: [] for n in plans}
        self.ROOM_NAMES = {n: {} for n in plans}
        E = self.E
        plain = E._cells
        E._cells = lambda shape, W, H: _poly_cells(shape[2], W, H) if len(shape) == 3 else plain(shape, W, H)
        E.PLAN, E.FLOORS = {}, tuple(plans)
        for k in ("SIZE", "SLUG", "BAKED", "DESC", "DOOR", "START"):
            setattr(E, k, {n: p[k.lower()] for n, p in plans.items()})
        for n, p in plans.items():
            thin = [ln for ln in p["links"] if ln[1] < narrowest]
            assert not thin, (n, "too narrow to move in", thin)
            q = dict(p)
            q["links"] = [(pts, w, fl, "ruin") for (pts, w, fl) in p["links"]]
            first = next(r for rn, r in p["rooms"].items() if not rn.startswith("_under"))      # not the lake: the way in
            cx, cy = (first["shape"][1][0][:2] if first["shape"][0] == "lobes" else
                      ((first["shape"][1] + first["shape"][3]) // 2, (first["shape"][2] + first["shape"][4]) // 2))
            q["links"].append(([p["door"], p["start"], (cx, cy)], 6, first["floor"], "ruin"))      # the way in
            q.setdefault("pools", [])
            q.setdefault("rocks", [])
            q.setdefault("heroic_bosses", [])
            q["cells"], q["cell_links"] = [], []
            q["dressing"] = list(p["dressing"])
            E.PLAN[n] = q
            self._furnish(q)
            if p.get("solid_floors"):
                q["wet"] = self._wet(n)

    # ------------------------------------------------------------------------------------------ dressing the walls
    def _furnish(self, P):
        """Along the edges of the rooms, a few tiles in from the wall, clear of the bosses, the doors, the water and what's
        been placed by hand."""
        busy = [(d[1], d[2], 5) for d in P["dressing"]] + [(b[0], b[1], 9) for b in P["bosses"]]
        busy += [(c[0], c[1], 4) for c in P.get("chests", ())] + [(*P["start"], 7)]
        for pts, width, _f, _w in P["links"]:
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                n = max(1, int(math.hypot(bx - ax, by - ay) // 3))
                busy += [(ax + (bx - ax) * i / n, ay + (by - ay) * i / n, width / 2 + 2.5) for i in range(n + 1)]
        count = {}
        for rn, r in P["rooms"].items():
            edge = r.get("edge") if r.get("edge") is not None else P.get("edge", ())
            if rn.startswith("_") or not edge:
                continue
            sh = r["shape"]
            if sh[0] == "rect":
                _k, x0, y0, x1, y1, _cut = sh
                ring = [(x, y) for y in (y0 + 4, y1 - 1) for x in range(x0 + 4, x1 - 2, 5)] + \
                       [(x, y) for x in (x0 + 2, x1 - 2) for y in range(y0 + 9, y1 - 4, 5)]
            else:
                ring = []
                for (cx, cy, rx, ry) in sh[1]:
                    n = max(6, int((rx + ry) / 1.9))
                    ring += [(int(cx + (rx - 3.2) * math.cos(i * 2 * math.pi / n + 0.4)),
                              int(cy + (ry - 2.6) * math.sin(i * 2 * math.pi / n + 0.4))) for i in range(n)]
            for (x, y) in ring:
                if any(math.hypot(x - a, y - b) < d for a, b, d in busy):
                    continue
                if sh[0] != "rect" and sum(((x - cx) / max(rx - 2, 1)) ** 2 + ((y - cy) / max(ry - 2, 1)) ** 2 < 0.70
                                           for (cx, cy, rx, ry) in sh[1]):
                    continue                                # inside another of the room's lobes: that's its middle
                if any(((x - p[0]) / (p[2] + 2)) ** 2 + ((y - p[1]) / (p[3] + 2)) ** 2 < 1 for p in P["pools"]):
                    continue
                k = count.get(id(edge), 0)
                count[id(edge)] = k + 1
                n, h = edge[k % len(edge)]
                P["dressing"].append((n, x, y, h, "core"))
                busy.append((x, y, 4.2))
        import random
        rnd = random.Random(P["seed"])
        for rn, r in P["rooms"].items():
            bits = r.get("bits") if r.get("bits") is not None else P.get("bits", ())
            if rn.startswith("_") or not bits:
                continue
            sh, near = r["shape"], []
            boxes = [sh[1:5]] if sh[0] == "rect" else [(cx - rx, cy - ry, cx + rx, cy + ry) for (cx, cy, rx, ry) in sh[1]]
            for (x0, y0, x1, y1) in boxes:
                for _i in range(int((x1 - x0) * (y1 - y0) / 14)):
                    x, y = rnd.uniform(x0 + 3, x1 - 3), rnd.uniform(y0 + 3, y1 - 2)
                    if sh[0] != "rect" and not any(((x - cx) / (rx - 2)) ** 2 + ((y - cy) / (ry - 2)) ** 2 < 1 for (cx, cy, rx, ry) in sh[1]):
                        continue
                    if any(math.hypot(x - a, y - b) < 7 for a, b in near) or any(math.hypot(x - d[1], y - d[2]) < 4.5 for d in P["dressing"]):
                        continue
                    if any(math.hypot(x - b[0], y - b[1]) < 5 for b in P["bosses"]) or any(
                            ((x - p[0]) / (p[2] + 1)) ** 2 + ((y - p[1]) / (p[3] + 1)) ** 2 < 1 for p in P["pools"]):
                        continue
                    n, h = rnd.choice(bits)
                    near.append((x, y))
                    P["dressing"].append((n, int(x), int(y), h, False))

    def _wet(self, name):
        import numpy as np
        floors, _w, _e = self.E.regions(name)
        return np.logical_or.reduce([floors[k] for k in self.plans[name]["solid_floors"]])

    # ------------------------------------------------------------------------------------------ the map
    def build(self, name):
        E, P = self.E, self.plans[name]
        zone, b = E.build_floor(name)
        for (x, y) in P.get("more_doors", ()):          # a second way in, or the stair on down
            zone.collision_layer[y][x] = None
        zone.is_cave = True
        zone.region = P["region"]
        zone.fixed_spawns = bool(P.get("packs")) or P.get("fixed_spawns", False)
        self.BOSSES[name].clear()
        self.BOSSES[name].update({n: (x, y) for (x, y, n) in zone.boss_positions})
        reach = E._reach(zone, P["start"])
        if P.get("solid_floors"):                       # what's left when the lake is
            wet, kept = E.PLAN[name]["wet"], [list(r) for r in zone.collision_layer]
            self._flood(zone, wet)
            reach = E._reach(zone, P["start"])
            zone.collision_layer[:] = kept
            lost = [b for b in zone.boss_positions + zone.heroic_boss_positions if tuple(b[:2]) not in reach]
            assert not lost, (name, "stood in the lake, or cut off by it", lost)
        self.CHESTS[name][:] = []
        for (x, y) in P.get("chests", ()):
            _d, cx, cy = min((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-5, 6) for dx in range(-5, 6)
                             if (x + dx, y + dy) in reach)
            self.CHESTS[name].append((cx, cy))
        for sub, (x0, y0, x1, y1) in P.get("areas", {}).items():      # a named place that's more than one room
            zone.add_subzone(sub, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
        self.ROOM_NAMES[name].clear()
        for s in getattr(zone, "subzones", []) or []:
            if s["table_key"] != name:
                self.ROOM_NAMES[name][s["table_key"]] = (s["x"], s["y"], s["w"], s["h"])
        return zone, b

    @staticmethod
    def _flood(zone, wet):
        for y, x in zip(*wet.nonzero()):
            zone.collision_layer[int(y)][int(x)] = "rock"

    def generate(self, name):
        from tools.handbuilt_vot_caves import register_baked
        zone, _b = self.build(name)
        register_baked(zone, self.plans[name]["baked"])
        zone.hand_dressed = True
        if self.plans[name].get("solid_floors"):
            self._flood(zone, self.E.PLAN[name]["wet"])
        if self.plans[name].get("solid_pools"):
            k = {True: 0.80}.get(self.plans[name]["solid_pools"], self.plans[name]["solid_pools"])
            # lava, or a hole with nothing under it: you go round. (Painted as a pool; only the game's own copy is solid.)
            for (cx, cy, rx, ry, _t) in self.plans[name]["pools"]:
                for y in range(int(cy - ry), int(cy + ry) + 1):
                    for x in range(int(cx - rx), int(cx + rx) + 1):
                        if ((x - cx) / (rx * k)) ** 2 + ((y - cy) / (ry * k)) ** 2 <= 1:
                            zone.collision_layer[y][x] = "rock"
        for (x, y) in self.CHESTS[name]:
            if zone.get_tile(x, y, "interaction") is None:
                zone.set_tile(x, y, "chest", "interaction")
        if self.plans[name].get("packs"):                       # a dungeon's: placed by hand, and each fights together
            from world.dungeon_packs import attach_packs
            avoid = [self.plans[name]["door"], *self.plans[name].get("more_doors", ())] + [tuple(b[:2]) for b in zone.boss_positions]
            attach_packs(zone, [self._stand(zone, name, lvl, spots) for lvl, spots in self.plans[name]["packs"]], avoid=avoid)
        for k, v in self.plans[name].get("effects", {}).items():
            setattr(zone, k, list(v) if isinstance(v, list) else dict(v))
        return zone

    def _stand(self, zone, name, lvl, spots):
        """A pack's members, each on the nearest floor you can walk to."""
        reach = self.E._reach(zone, self.plans[name]["start"])
        out = []
        for (x, y, who, *own) in spots:
            _d, sx, sy = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-7, 8) for dx in range(-7, 8) if (x + dx, y + dy) in reach),
                             default=None) or min(((a - x) ** 2 + (b - y) ** 2, a, b) for (a, b) in reach)
            out.append((sx, sy, who, own[0] if own else lvl))
        return out

    # ------------------------------------------------------------------------------------------ the painting
    def spec(self, name):
        from tools.bake_durotar_caves import M, dim
        P = self.plans[name]
        floors, walls, _e = self.E.regions(name)
        wtex = dict(P["walls"])
        wtex.setdefault("wall_r", wtex.get("wall"))
        fk, wk = list(floors), list(walls)
        mats = {k: M(dim(*P["floors"][k])) for k in fk}
        mats.update({"w_" + k: M(dim(*wtex[k])) for k in wk})
        if P.get("pools"):
            a, la, bb, lb = P["water"]
            mats["water_s"], mats["water_d"] = M(dim(a, la)), M(dim(bb, lb))
        drawn = P.get("floor_shapes", {})                       # {key: (floor key it's painted with, shape(gx, gy) -> over 0 inside)}
        for k, (tex, _sh) in drawn.items():
            fk.append(k)
            mats[k] = M(dim(*P["floors"][tex]))
        cfg = dict(ao=0.44, depth=0.88, lip=18, lip_col=(0.86, 0.88, 0.84), deep_dark=0.34, foam_col=(200, 215, 215), glows=[])
        cfg.update(P.get("cfg", {}))
        masks, cfg["glows"] = self._lights(name, floors)
        return dict(build="build_baked", seed=P["seed"], slug=P["slug"], materials=mats, floor_keys=fk,
                    wall_keys=["w_" + k for k in wk], floors={}, walls={}, floor_masks=floors,
                    wall_masks={"w_" + k: g for k, g in walls.items()}, no_smoothing=True,
                    pools=[P["pools"]] if P.get("pools") else [], glow_masks=masks, glow_floors=tuple(masks), cfg=cfg,
                    floor_shapes={k: sh for k, (_t, sh) in drawn.items()})

    def _lights(self, name, floors):
        """-> (what gives light, tile by tile, by kind; the baker's list of glows). A plan's own glows are ("pool" | a floor
        key, colour, tiles, strength)."""
        import numpy as np
        P = self.plans[name]
        zone, _b = self.build(name)
        H, W = zone.height, zone.width
        masks, glows = {}, []
        yy, xx = np.mgrid[0:H, 0:W]
        for (what, col, rad, amt) in P.get("glows", ()):
            if what == "pool":
                g = np.zeros((H, W), bool)
                for (cx, cy, rx, ry, _t) in P["pools"]:
                    g |= ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
            else:
                g = floors[what]
            masks["lit_" + what] = g
            glows.append(("d_lit_" + what, col, rad, amt))
        for m in zone.landmarks:
            kind = SHINE.get(m["sprite_key"].rsplit("/", 1)[-1][:-4])
            if kind:
                g = masks.setdefault("light_" + kind, np.zeros((H, W), bool))
                y, x = min(H - 1, m["anchor_y"] + m["height_tiles"] - 1), min(W - 1, m["anchor_x"] + m["width_tiles"] // 2)
                # a lamp set into the wall lights the floor below it
                y = next((yy_ for yy_ in range(y, min(H, y + 4)) if zone.is_walkable(x, yy_)), y)
                g[max(0, y - 1):y + 2, max(0, x - 1):x + 2] = True
        for kind, (col, rad, amt) in LIGHTS.items():
            if "light_" + kind in masks:
                glows.append(("d_light_" + kind, col, rad, amt))
        return masks, glows

    def bake(self, name, preview=None):
        from tools import bake_durotar_caves as BD
        shades = ROOT / "assets/tiles/durotar_caves/materials"
        before = set(shades.glob("*_dim*.png"))
        out = ROOT / self.plans[name]["baked"]
        for f in out.glob("ground_*"):
            f.unlink()                                      # the old painting goes, or its spare pieces stay on disk
        sp = self.spec(name)
        BD.SPECS = {sp["slug"]: sp}
        BD.C = types.SimpleNamespace(BAKED=self.plans[name]["baked"], build_baked=lambda: (self.build(name)[0], None))
        BD.bake_spec(sp["slug"], preview)
        self._forget_smoothing(name)
        for f in set(shades.glob("*_dim*.png")) - before:   # the darkened copies are only paint: the game never reads them
            f.unlink()

    def look(self, name, out, scale=8):
        """The whole cave with its things standing in it, drawn the way the game draws them (north to south)."""
        from PIL import Image
        zone, _b = self.build(name)
        im = Image.new("RGB", (zone.width * scale, zone.height * scale))
        for f in (ROOT / self.plans[name]["baked"]).glob("ground_*"):
            cx, cy = map(int, f.stem.split("_")[1:])
            w, h = min(20, zone.width - cx), min(20, zone.height - cy)
            im.paste(Image.open(f).resize((w * scale, h * scale)), (cx * scale, cy * scale))
        for m in sorted(zone.landmarks, key=lambda m: m["anchor_y"] + m["height_tiles"]):
            a = Image.open(ROOT / m["sprite_key"]).convert("RGBA")
            w, h = m["width_tiles"] * scale, m["height_tiles"] * scale
            k = min(w / a.width, h / a.height)
            a = a.resize((max(1, int(a.width * k)), max(1, int(a.height * k))))
            im.paste(a, (int(m["anchor_x"] * scale + (w - a.width) / 2), int((m["anchor_y"] + m["height_tiles"]) * scale - a.height)), a)
        im.save(out)

    @staticmethod
    def _forget_smoothing(name):
        """The old floor's opened tiles (data/world/smoothed_caves.json) aren't this floor's."""
        p = ROOT / "data/world/smoothed_caves.json"
        doc = json.loads(p.read_text(encoding="utf-8"))
        if doc.get("caves", {}).pop(name, None) is not None:
            p.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")

    # ------------------------------------------------------------------------------------------ what was hidden in it
    def rehome_secrets(self, name):
        """The same secrets (same ids, same rewards), cut into the new walls. Counts only, never where."""
        sys.path.insert(0, str(ROOT / "tools"))
        import build_secrets_pass3 as P3
        path = ROOT / "data/world/secrets.json"
        doc = json.loads(path.read_text(encoding="utf-8"))
        mine = [s for s in doc["secrets"] if s["zone"] == name]
        if not mine:
            return 0, 0
        tm = self.build(name)[0]
        for (x, y) in self.CHESTS[name]:
            tm.set_tile(x, y, "chest", "interaction")
        lake = set()
        if self.plans[name].get("solid_floors"):        # nothing's hidden across a lake you can't cross, or in it
            wet = self.E.PLAN[name]["wet"]
            self._flood(tm, wet)
            hide = self.plans[name].get("hide_in", ())      # but a rampart or a bramble's a wall like any other: it can hold one
            if hide:
                import numpy as np
                floors = self.E.regions(name)[0]
                wet = np.logical_or.reduce([floors[k] for k in self.plans[name]["solid_floors"] if k not in hide] or [wet & False])
            lake = {(int(x), int(y)) for y, x in zip(*wet.nonzero())}
        rest = [s for s in doc["secrets"] if s["zone"] != name]
        done = []
        for s in mine:
            taken = set(P3.taken_tiles(rest + done, name)) | lake
            c = (P3.glades(tm, taken) or P3.nooks(tm, taken) or [None])[0]
            if c is None:
                raise AssertionError((name, "no wall thick enough for", s["id"]))
            sx, sy = c["spot"]
            s.update(kind=c["kind"], passage=c["passage"], area=c["area"], mask=c.get("mask"), ground=c.get("ground"))
            if s.get("cache"):
                s["cache"].update(x=sx, y=sy)
            if s.get("door"):               # the way back up is worked out from this one (world/portal_manager.py)
                s["door"].update(x=sx, y=sy)
            assert not s.get("vendor"), (name, s["id"], "a seller needs their own hand")
            done.append(s)
        path.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
        return len(mine), len(done)


if __name__ == "__main__":
    job, mod = sys.argv[1], importlib.import_module(sys.argv[2])
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[3:] if a != "--preview" and a != pv]
    for nm, pl in mod.KIT.plans.items():
        if want and pl["slug"] not in want:
            continue
        if job == "bake":
            mod.KIT.bake(nm, pv)
        elif job == "secrets":
            print(nm, "secrets kept: %d of %d" % mod.KIT.rehome_secrets(nm)[::-1])
        elif job == "look":
            mod.KIT.look(nm, f"{pv}/{pl['slug']}.png")
        elif job == "check":
            z, _ = mod.KIT.build(nm)
            print(nm, z.width, "x", z.height, "props", len(z.landmarks), "skipped",
                  [s[1:] for s in mod.KIT.E.SKIPPED if s[0] == nm])
