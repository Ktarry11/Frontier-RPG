"""
Hand-built THE UNDERFORGE OF THE FIRST HOUSE, the Celestial raid: four maps (tools/build_underforge.py,
claude/raid_tier1_design.md).

Kyle, 13 Dec 2026: "Do 3 wings", and on the layout: "I want the raid to look like a raid. Not generic same shape over
and over". So every map is drawn from what the place IS, and no two share a shape:

  THE BREACH          the crater under the crack in the Kharad seal: a ring of floor round a hole that drops into the
                      dark, the broken seal plates hanging in it. Three ways off the ring: west to the Watch, east to
                      the Foundry, south to the First House's own door, which stays shut until both wings are done.
  THE THANES' WATCH   a Kharad longhall, built straight: the gate yard, the gatehouse where Skarnvald still stands, the
                      long hall with its two colonnades, its bunk alcoves and a fire pit down the middle, and at the
                      far end the Skald's Ring, a round hall of standing stones where Vey'thrar sings.
  THE FOUNDRY         a forge floor, built along its pour: a river of molten crystal runs the length of the map, with
                      the hammer floor on one bank and the assembly line on the other, bridges across it, the round
                      crucible pit at the end, and up past it the smiths' gallery, a U of walkway round the pit of
                      crystal the Grafted have grown into.
  THE STORM HEART     a descent to the weapon: Ilvane's eight-sided forge hall, the Conduit Way, a causeway over open
                      storm, and the Cradle: a ring of floor round a moat of storm, four bridges in to the platform
                      where Thrundvar sits. The fast way out is past it.

HARD CONTRACTS (world/portal_manager.py)
  the Sunward Crown's seal (176, 66) <-> the Breach's stair (60, 3)
  the Breach's west door (2, 50) <-> the Watch's yard (98, 150)
  the Breach's east door (117, 50) <-> the Foundry's gauge hall (2, 60)
  the Breach's south door (60, 97) <-> the Storm Heart's First House door (70, 2); shut until both wings are done
  the Storm Heart's way out past the Engine (70, 168) -> the Sunward Crown's seal
"""
import math
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

BREACH, WATCH = "The Underforge of the First House", "The Underforge: The Thanes' Watch"
FOUNDRY, HEART = "The Underforge: The Foundry", "The Underforge: The Storm Heart"
FLOORS = (BREACH, WATCH, FOUNDRY, HEART)
REGION = "The Sunward Crown"

UP = "assets/tiles/underforge/props/"
SKY = "assets/tiles/sky/props/"

DESC = {
    BREACH: "Under the crack in the old Kharad seal: a crater of broken stone round a drop into the dark, and three ways "
            "on.",
    WATCH: "The Kharad's longhall over the seal, where their wardens have kept watch longer than anyone up top "
           "remembers.",
    FOUNDRY: "The First House's forge floor, still running. Molten crystal pours down the middle of it, and nobody's "
             "fed it in an age.",
    HEART: "Where the First House kept what it made. The storm in here has been waiting a long time.",
}

# ------------------------------------------------------------------------------------------------- the shapes
# Each map is a list of shapes, carved in order: ("rect", x0, y0, x1, y1, chamfer), ("oval", cx, cy, rx, ry),
# ("ring", cx, cy, r_out, r_in) (floor between the radii), ("path", [(x, y)...], width), ("poly", [(x, y)...]).
# Then "void": shapes that drop away (molten crystal in the Foundry, open storm in the Heart, the dark under the
# Breach), drawn and impassable; then "bridges", carved back across the void; then "pillars" (2x2 stone).

#: the Skald's Ring's standing stones, a circle with the gap facing the hall
RING_STONES = [(int(50 + 11 * math.cos(a)), int(21 + 9 * math.sin(a))) for a in
               [i * math.pi / 4 for i in range(8)] if not 1.2 < a < 1.95]

SPEC = {
    BREACH: dict(
        size=(120, 100), start=(60, 6),
        rooms={"The Crater": ("ring", 60, 50, 34, 0), "The Seal Stair": ("rect", 56, 1, 64, 18, 0),
               "The Kharad Stair": ("rect", 1, 46, 27, 54, 0), "The Glass Road": ("rect", 93, 46, 118, 54, 0),
               "The First House's Door": ("rect", 54, 83, 66, 98, 2)},
        void=[("oval", 60, 50, 17, 15)],
        plates=[("oval", 53, 45, 4, 3), ("oval", 66, 47, 5, 3), ("oval", 58, 56, 3, 3), ("oval", 67, 57, 2, 2)],
        bridges=[("path", [(60, 35), (60, 39)], 3)],
        pillars=[(36, 26), (82, 26), (36, 72), (82, 72)],
        cells=[("oval", 20, 25, 7, 5), ("oval", 100, 73, 6, 6)],
        cell_links=[([(26, 25), (34, 36)], 2), ([(94, 73), (86, 66)], 2)],
        bosses=[],
        doors=[(60, 1), (1, 50), (118, 50), (60, 98)],
    ),
    WATCH: dict(
        size=(100, 170), start=(94, 150),
        rooms={"The Gate Yard": ("rect", 28, 140, 99, 162, 3),
               "The Gatehouse": ("rect", 38, 118, 62, 139, 2),
               "The Longhall": ("rect", 28, 38, 72, 117, 0),
               "The West Alcoves": ("bays", 16, 27, [48, 60, 72, 84, 96], 8),
               "The East Alcoves": ("bays", 73, 84, [48, 60, 72, 84, 96], 8),
               "The Skald's Ring": ("oval", 50, 20, 19, 17)},
        void=[],
        bridges=[],
        # the colonnades down both sides of the hall; the alcove walls between the bunks; the Ring's standing stones
        pillars=[(36, y) for y in range(44, 112, 9)] + [(62, y) for y in range(44, 112, 9)]
                + RING_STONES,
        cells=[("rect", 4, 58, 13, 70, 3), ("oval", 92, 89, 5, 5)],
        cell_links=[([(13, 64), (17, 64)], 2), ([(87, 89), (84, 89)], 2)],
        bosses=[(50, 128, "Skarnvald, the Gate-Thane"), (50, 16, "Skald-Chief Vey'thrar")],
        doors=[(99, 150)],
        passes=[([(50, 117), (50, 40)], 0), ([(50, 37), (50, 32)], 6)],
    ),
    FOUNDRY: dict(
        size=(180, 120), start=(6, 60),
        rooms={"The Gauge Hall": ("rect", 1, 50, 28, 70, 2),
               "The Hammer Floor": ("rect", 30, 28, 118, 56, 3),
               "The Assembly Line": ("rect", 30, 64, 126, 82, 2),
               "The Lancer Bay": ("rect", 110, 84, 134, 100, 2),
               "The Crucible Pit": ("oval", 146, 60, 26, 24),
               "The Smiths' Gallery": ("rect", 138, 2, 178, 34, 9)},
        void=[("rect", 32, 57, 138, 63, 0), ("oval", 146, 60, 9, 8), ("rect", 150, 15, 168, 22, 0),
              ("rect", 156, 10, 162, 27, 0)],
        bridges=[("path", [(52, 54), (52, 66)], 4), ("path", [(80, 54), (80, 66)], 4),
                 ("path", [(106, 54), (106, 66)], 4),                  ("path", [(146, 36), (146, 30)], 5)],
        pillars=[(44, 70), (60, 70), (76, 70), (92, 70)],
        cells=[("oval", 10, 88, 6, 6), ("rect", 168, 92, 178, 106, 2)],
        cell_links=[([(10, 70), (10, 82)], 2), ([(166, 78), (172, 92)], 2)],
        bosses=[(70, 40, "The Foundry Sentinel"), (146, 44, "Calyx, the Living Crucible"),
                (159, 8, "Corvane the Grafted"), (122, 92, "Lancer Prime Kaedris")],
        doors=[(1, 60)],
        passes=[([(28, 60), (34, 42)], 4), ([(118, 42), (124, 50)], 5), ([(126, 74), (132, 70)], 5),
                ([(122, 82), (122, 86)], 4)],
    ),
    HEART: dict(
        size=(140, 170), start=(70, 5),
        rooms={"The First House's Door": ("rect", 64, 1, 76, 12, 0),
               "Ilvane's Forge": ("rect", 40, 13, 100, 60, 15),
               "The Conduit Way": ("oval", 70, 77, 37, 17),
               "The Cradle": ("ring", 70, 128, 36, 0),
               "The Way Out": ("rect", 66, 160, 74, 169, 0)},
        void=[("oval", 70, 77, 37, 17), ("oval", 52, 71, 22, 13), ("oval", 88, 83, 22, 13),
              ("ring", 70, 128, 23, 12)],
        bridges=[("path", [(70, 58), (70, 96)], 6), ("path", [(46, 74), (68, 74)], 3),
                 ("path", [(72, 82), (94, 82)], 3), ("oval", 46, 74, 4, 4), ("oval", 94, 82, 4, 4),
                 ("path", [(70, 105), (70, 151)], 4), ("path", [(47, 128), (93, 128)], 4)],
        pillars=[(52, 24), (86, 24), (52, 48), (86, 48)],
        cells=[("oval", 116, 26, 6, 6), ("rect", 12, 148, 28, 164, 4)],
        cell_links=[([(100, 26), (110, 26)], 2), ([(26, 156), (42, 148)], 2)],
        bosses=[(70, 34, "Forgemaster Ilvane Ostra"), (70, 128, "Thrundvar, the Engine That Hungers")],
        doors=[(70, 1), (70, 169)],
        passes=[],
    ),
}

#: the dressing, placed by hand: (prop, x, base_y, height, on_pillar). on_pillar props stand on a 2x2 pillar block.
U = lambda n: UP + "uf_" + n + ".png"
S = lambda n: SKY + n + ".png"           # the sky's own stock, reused where Kyle chose it (13 Dec 2026)
DRESS = {
    BREACH: [(U("first_house_door"), 60, 97, 5, 0), (U("warden_statue"), 55, 87, 4, 0),
             (U("warden_statue"), 65, 87, 4, 0), (U("seal_banner"), 57, 15, 4, 0), (U("seal_banner"), 63, 15, 4, 0),
             (U("chain_anchor"), 74, 37, 3, 0), (U("chain_anchor"), 46, 37, 3, 0), (U("chain_anchor"), 74, 63, 3, 0),
             (U("chain_anchor"), 46, 63, 3, 0), (U("seal_banner"), 10, 47, 4, 0), (U("seal_banner"), 20, 47, 4, 0),
             (U("forge_lantern"), 100, 47, 4, 0), (U("forge_lantern"), 111, 47, 4, 0),
             (S("sk_fallen_column"), 30, 40, 3, 0), (S("sk_broken_column"), 90, 41, 5, 0),
             (S("sk_broken_column"), 31, 64, 5, 0), (S("sk_fallen_column"), 89, 64, 3, 0),
             (S("sk_rune_plate"), 72, 78, 3, 0), (S("sk_mosaic_fragment"), 47, 24, 3, 0)]
            + [(U("runestone"), x + 1, y + 1, 4, 1) for (x, y) in [(36, 26), (82, 26), (36, 72), (82, 72)]],
    WATCH: [(U("longhall_hearth"), 50, 49, 3, 0), (U("longhall_hearth"), 50, 79, 3, 0),
            (U("longhall_hearth"), 50, 108, 3, 0),
            (U("thane_throne"), 50, 8, 5, 0), (U("skald_drum"), 40, 27, 3, 0), (U("skald_drum"), 60, 27, 3, 0),
            (U("warden_statue"), 41, 122, 4, 0), (U("warden_statue"), 59, 122, 4, 0),
            (U("seal_banner"), 41, 137, 4, 0), (U("seal_banner"), 59, 137, 4, 0),
            (U("chained_stormstone"), 36, 158, 4, 0), (U("horn_stand"), 92, 143, 3, 0),
            (U("horn_stand"), 92, 159, 3, 0), (U("shield_rack"), 7, 61, 3, 0),
            (S("ab_banquet_table"), 43, 70, 3, 0), (S("ab_banquet_table"), 57, 70, 3, 0),
            (S("ab_banquet_table"), 43, 86, 3, 0), (S("ab_banquet_table"), 57, 86, 3, 0),
            (S("ab_banquet_table"), 43, 102, 3, 0), (S("ab_banquet_table"), 57, 102, 3, 0),
            (S("ab_standard"), 31, 41, 4, 0), (S("ab_standard"), 69, 41, 4, 0),
            (S("ab_standard"), 31, 115, 4, 0), (S("ab_standard"), 69, 115, 4, 0),
            (S("ab_armour_rack"), 60, 145, 3, 0), (S("ab_lance_rack"), 75, 160, 3, 0)]
           + [(U("runestone"), x + 1, y + 1, 4, 1) for (x, y) in RING_STONES]
           + [(U("shield_rack" if i % 2 == 0 else "horn_stand"), 18, y + 5, 3, 0) for i, y in
              enumerate([48, 60, 72, 84, 96])]
           + [(U("horn_stand" if i % 2 == 0 else "shield_rack"), 82, y + 5, 3, 0) for i, y in
              enumerate([48, 60, 72, 84, 96])]
           + [(U("thane_pillar"), x + 1, y + 1, 5, 1) for x in (36, 62) for y in range(44, 112, 9)],
    FOUNDRY: [(U("forge_lantern"), 8, 53, 4, 0), (U("forge_lantern"), 8, 69, 4, 0),
              (U("hammer_press"), 50, 32, 4, 0), (U("hammer_press"), 90, 32, 4, 0), (U("hammer_press"), 110, 32, 4, 0),
              (U("ingot_rack"), 72, 32, 3, 0), (U("quench_trough"), 62, 52, 3, 0), (U("quench_trough"), 96, 52, 3, 0),
              (U("mould_rack"), 38, 80, 3, 0), (U("mould_rack"), 110, 80, 3, 0), (U("crystal_cart"), 96, 79, 3, 0),
              (U("lancer_frame"), 114, 98, 4, 0), (U("lancer_frame"), 130, 98, 4, 0), (U("lancer_frame"), 114, 89, 4, 0),
              (U("lancer_frame"), 130, 89, 4, 0),
              (U("pour_channel"), 133, 55, 3, 0), (U("great_crucible"), 163, 75, 5, 0),
              (U("quench_trough"), 133, 76, 3, 0),
              (U("grafted_anvil"), 146, 29, 4, 0), (U("grafted_anvil"), 172, 29, 4, 0),
              (U("smith_bench"), 146, 12, 3, 0), (U("smith_bench"), 172, 12, 3, 0), (U("crystal_cart"), 166, 32, 3, 0),
              (S("ab_furnace"), 40, 31, 4, 0), (S("ab_rivet_bin"), 82, 50, 3, 0), (S("ab_slag_heap"), 112, 51, 3, 0),
              (S("ab_ore_cart"), 58, 46, 3, 0), (S("ab_crane"), 101, 45, 4, 0), (S("ab_workbench"), 34, 50, 3, 0),
              (S("ab_assembly_cradle"), 50, 81, 4, 0), (S("ab_limb_rack"), 84, 81, 3, 0),
              (S("ab_crystal_lathe"), 120, 81, 3, 0), (S("ab_broken_construct"), 102, 74, 3, 0),
              (S("ab_conveyor"), 68, 81, 3, 0), (S("ab_casting_mould"), 15, 53, 3, 0)]
             + [(U("lancer_frame"), x + 1, y + 1, 4, 1) for (x, y) in [(44, 70), (60, 70), (76, 70), (92, 70)]],
    HEART: [(U("ilvane_anvil"), 70, 29, 4, 0), (U("blueprint_lectern"), 60, 21, 4, 0),
            (U("blueprint_lectern"), 80, 21, 4, 0),
            (U("lightning_rod"), 46, 75, 6, 0), (U("lightning_rod"), 94, 83, 6, 0),
            (U("engine_cradle"), 77, 123, 5, 0),
            (U("storm_cage"), 50, 109, 4, 0), (U("storm_cage"), 90, 109, 4, 0), (U("storm_cage"), 50, 149, 4, 0),
            (U("storm_cage"), 90, 149, 4, 0),
            (U("chain_anchor"), 63, 104, 3, 0), (U("chain_anchor"), 77, 104, 3, 0), (U("chain_anchor"), 63, 154, 3, 0),
            (U("chain_anchor"), 77, 154, 3, 0), (U("defaced_banner"), 37, 121, 5, 0),
            (U("defaced_banner"), 103, 121, 5, 0), (U("dead_conduit"), 37, 137, 5, 0),
            (U("dead_conduit"), 103, 137, 5, 0),
            (S("ab_test_core"), 84, 39, 4, 0), (S("ab_chain_coil"), 56, 39, 3, 0),
            (S("ab_storm_pillar"), 46, 31, 4, 0), (S("ab_storm_pillar"), 94, 31, 4, 0),
            (S("vy_lightning_spire"), 44, 145, 4, 0), (S("vy_lightning_spire"), 96, 145, 4, 0)]
           + [(U("forge_lantern"), x + 1, y + 1, 5, 1) for (x, y) in [(52, 24), (86, 24), (52, 48), (86, 48)]],
}

#: the packs (tools/sim_underforge.FIGHTS), authored and not padded
PACKS = {
    BREACH: [
        [(34, 50, "Gale Wisp"), (32, 46, "Gale Wisp"), (36, 54, "Crystal-Grafted Apprentice"),
         (30, 54, "Crystal-Grafted Apprentice")],
    ],
    WATCH: [
        [(66, 150, "Kharad Seal-Warden"), (60, 146, "Thunderhall Hound"), (60, 154, "Thunderhall Hound")],
        [(50, 96, "Rune-Hewn Sentry"), (44, 92, "Rune-Hewn Sentry"), (56, 92, "Gale Wisp"),
         (50, 90, "Bound Choir Singer")],
        [(50, 60, "Bound Choir Singer"), (44, 58, "Bound Choir Singer"), (56, 58, "Kharad Seal-Warden")],
    ],
    FOUNDRY: [
        [(40, 40, "Forge-Bound Golem"), (36, 36, "Forge Slag Crawler"), (36, 46, "Forge Slag Crawler")],
        [(66, 74, "First House Bombardier"), (70, 78, "First House Bombardier"), (62, 78, "Crystal-Grafted Apprentice"),
         (70, 70, "Molten Shard")],
        [(126, 44, "Crystal-Grafted Apprentice"), (130, 40, "Crystal-Grafted Apprentice"), (124, 38, "Molten Shard"),
         (132, 46, "Forge Slag Crawler")],
    ],
    HEART: [
        [(70, 52, "Ghost of the First House"), (64, 50, "Ghost of the First House"), (76, 50, "First House Lancer")],
        [(70, 84, "Living Lightning"), (66, 80, "Living Lightning"), (74, 88, "Hunger-Wrought")],
        [(70, 100, "Hunger-Wrought"), (64, 98, "Ghost of the First House"), (76, 98, "Living Lightning"),
         (70, 96, "Forge-Bound Golem")],
    ],
}


BAKED = {BREACH: "assets/tiles/underforge/baked_breach", WATCH: "assets/tiles/underforge/baked_watch",
         FOUNDRY: "assets/tiles/underforge/baked_foundry", HEART: "assets/tiles/underforge/baked_heart"}


# ------------------------------------------------------------------------------------------------- carving
def _cells_of(shape):
    kind = shape[0]
    if kind == "rect":
        _k, x0, y0, x1, y1, ch = shape
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if min(x - x0, x1 - x) + min(y - y0, y1 - y) >= ch:
                    yield x, y
    elif kind == "oval":
        _k, cx, cy, rx, ry = shape
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                if ((x - cx) / max(rx, 1)) ** 2 + ((y - cy) / max(ry, 1)) ** 2 <= 1.0:
                    yield x, y
    elif kind == "ring":
        _k, cx, cy, ro, ri = shape
        for y in range(cy - ro, cy + ro + 1):
            for x in range(cx - ro, cx + ro + 1):
                d = math.hypot(x - cx, y - cy)
                if ri <= d <= ro:
                    yield x, y
    elif kind == "bays":
        _k, x0, x1, ys, h = shape
        for y0 in ys:
            for y in range(y0, y0 + h + 1):
                for x in range(x0, x1 + 1):
                    yield x, y
    elif kind == "trap":
        # a funnel: (x0, x1) wide at y0, narrowing (or widening) straight to (x2, x3) at y1
        _k, x0, x1, y0, x2, x3, y1 = shape
        for y in range(y0, y1 + 1):
            t = (y - y0) / max(1, y1 - y0)
            a, b = round(x0 + (x2 - x0) * t), round(x1 + (x3 - x1) * t)
            for x in range(a, b + 1):
                yield x, y
    elif kind == "path":
        _k, pts, w = shape
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            n = max(abs(bx - ax), abs(by - ay), 1)
            for i in range(n + 1):
                px, py = ax + (bx - ax) * i / n, ay + (by - ay) * i / n
                for dy in range(-(w // 2), w - w // 2):
                    for dx in range(-(w // 2), w - w // 2):
                        yield int(round(px + dx)), int(round(py + dy))


def _room_shape(r):
    return r if r[0] != "ring" else ("ring", r[1], r[2], r[3], r[4])


def _open(zone, x, y):
    if 1 <= x < zone.width - 1 and 1 <= y < zone.height - 1:
        zone.collision_layer[y][x] = None
        zone.set_tile(x, y, "stone", "base")


def _reach(zone, start):
    seen, q = {start}, deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in seen and 0 <= n[0] < zone.width and 0 <= n[1] < zone.height and zone.is_walkable(*n):
                seen.add(n)
                q.append(n)
    return seen


def build_floor(name):
    spec = SPEC[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        for x, y in _cells_of(_room_shape(r)):
            _open(zone, x, y)
    for c in spec["cells"]:
        for x, y in _cells_of(c):
            _open(zone, x, y)
    for pts, w in spec.get("passes", []) + spec["cell_links"]:
        if w:
            for x, y in _cells_of(("path", pts, w)):
                _open(zone, x, y)
    for sh in spec["void"]:
        for x, y in _cells_of(sh):
            if 1 <= x < W - 1 and 1 <= y < H - 1:
                # the drop is lava ground with no wall on it: unwalkable by itself, and the baker paints it as
                # what fills it (molten crystal, open storm, the dark) instead of as wall
                zone.set_tile(x, y, "lava", "base")
                zone.collision_layer[y][x] = None
    for sh in spec.get("plates", []):
        for x, y in _cells_of(sh):
            zone.set_tile(x, y, "stone", "base")
            zone.collision_layer[y][x] = "rock"
    for sh in spec["bridges"]:
        for x, y in _cells_of(sh):
            _open(zone, x, y)
    for (x, y) in spec["pillars"]:
        b.pillar(x, y, 2)
    for (dx, dy) in spec["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
    seen = _reach(zone, spec["start"])
    for y in range(H):
        for x in range(W):
            if (x, y) not in seen and zone.is_walkable(x, y):
                zone.collision_layer[y][x] = "rock"
    keep = {(x, y) for (x, y, _n) in spec["bosses"]} | {tuple(d) for d in spec["doors"]} | {
        ((c[1] + c[3]) // 2, (c[2] + c[4]) // 2) if c[0] == "rect" else (c[1], c[2]) for c in spec["cells"]}
    taken = set()
    for (path, x, by, h, on_pillar) in DRESS[name]:
        wt = max(1, round(h * __import__("tools.dungeon_builder", fromlist=["_aspect"])._aspect(path)))
        ax, ay = x - wt // 2, by - h + 1
        foot = {(xx, yy) for xx in range(ax, ax + wt) for yy in range(ay, by + 1)}
        base_row = {(xx, by) for xx in range(ax, ax + wt)}
        if foot & taken:
            raise AssertionError((name, "props overlap", path, x, by))
        if not on_pillar:
            bad = [t for t in base_row if t not in seen]
            if bad:
                raise AssertionError((name, "prop not standing on floor", path, x, by, bad))
            if foot & keep:
                raise AssertionError((name, "prop on a boss, chest or door", path, x, by))
        taken |= foot
        b.prop(path, x, by, h, solid=(False if on_pillar else "core"), fraction=0.34)
    after = _reach(zone, spec["start"])
    fixed = []
    for (x, y, n) in spec["bosses"]:
        if (x, y) not in after:
            raise AssertionError((name, "a prop cut off", n))
    for (x, y, n) in spec["bosses"]:
        if (x, y) not in seen:
            raise AssertionError((name, "boss out of reach", n, x, y))
        fixed.append((x, y, n))
    zone.boss_positions = fixed
    zone.boss_position = fixed[-1][:2] if fixed else None
    zone.chest_spots = [((c[1] + c[3]) // 2, (c[2] + c[4]) // 2) if c[0] == "rect" else (c[1], c[2])
                        for c in spec["cells"]]
    missing = [p for p in zone.chest_spots + [d[:2] for d in spec["doors"]] if p not in after]
    lost = [t for t in seen if zone.is_walkable(*t) and t not in after]
    if lost:
        raise AssertionError((name, "props cut off floor", lost))
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
    for rname, r in spec["rooms"].items():
        cells = list(_cells_of(_room_shape(r)))
        xs, ys = [c[0] for c in cells], [c[1] for c in cells]
        zone.add_subzone(rname, max(0, min(xs)), max(0, min(ys)), max(xs) - max(0, min(xs)) + 1,
                         max(ys) - max(0, min(ys)) + 1)
    return zone, b


def _baked(name):
    def f():
        return build_floor(name)[0], None
    return f


build_breach_baked, build_watch_baked = _baked(BREACH), _baked(WATCH)
build_foundry_baked, build_heart_baked = _baked(FOUNDRY), _baked(HEART)


def _snap(zone, pack, rad=6):
    out, used = [], set()
    for (x, y, m) in pack:
        if not zone.is_walkable(x, y) or (x, y) in used:
            best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1)
                        for dx in range(-rad, rad + 1)
                        if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)
                        and (x + dx, y + dy) not in used), default=None)
            if best is None:
                raise AssertionError(("trash with no floor within reach", zone.name, m, x, y))
            x, y = best[1], best[2]
        used.add((x, y))
        out.append((x, y, m, 60))
    return out


def generate_floor(name):
    import os
    zone, _b = build_floor(name)
    packs = [_snap(zone, p) for p in PACKS[name]]
    zone.trash_packs = packs
    zone.trash_spawns = [m for p in packs for m in p]
    from tools.handbuilt_vot_caves import register_baked
    if os.path.isdir(BAKED[name]):
        register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    return zone


def preview(name, path, scale=6):
    """The layout as a picture for Kyle: floor, walls, the drop, the bosses, the packs, the doors, the chests."""
    from PIL import Image, ImageDraw, ImageFont
    zone, _b = build_floor(name)
    W, H = zone.width, zone.height
    im = Image.new("RGB", (W * scale, H * scale), (22, 22, 28))
    d = ImageDraw.Draw(im)
    void_col = {FOUNDRY: (150, 70, 20), HEART: (40, 55, 110), BREACH: (8, 8, 12), WATCH: (8, 8, 12)}[name]
    for y in range(H):
        for x in range(W):
            if zone.get_tile(x, y, "base") == "stone" and zone.collision_layer[y][x] and \
                    any(zone.get_tile(x + a, y + b2, "base") == "lava" for a in (-2, 2) for b2 in (-2, 2)
                        if 0 <= x + a < W and 0 <= y + b2 < H):
                c = (92, 84, 70)
            elif zone.get_tile(x, y, "base") == "lava":
                c = void_col
            elif zone.is_walkable(x, y):
                c = (196, 190, 172)
            else:
                continue
            d.rectangle([x * scale, y * scale, (x + 1) * scale - 1, (y + 1) * scale - 1], fill=c)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
    except OSError:
        font = ImageFont.load_default()
    for (lm) in getattr(zone, "landmarks", []):
        pth, ax, ay = lm["sprite_key"], lm["anchor_x"], lm["anchor_y"]
        wt, ht = lm["width_tiles"], lm["height_tiles"]
        spr = Image.open(pth).convert("RGBA").resize((wt * scale, ht * scale))
        im.paste(spr, (ax * scale, ay * scale), spr)
    for pack in PACKS[name]:
        for (x, y, _m) in pack:
            d.ellipse([x * scale - 5, y * scale - 5, x * scale + 5, y * scale + 5], fill=(230, 140, 30))
    for (x, y, n) in zone.boss_positions:
        d.ellipse([x * scale - 11, y * scale - 11, x * scale + 11, y * scale + 11], fill=(210, 30, 40),
                  outline=(255, 255, 255), width=2)
        lab = n.split(",")[0]
        tx = x * scale + 14 if x * scale + 14 + len(lab) * 9 < W * scale else x * scale - 14 - len(lab) * 9
        d.text((tx, y * scale - 9), lab, fill=(255, 235, 235), font=font)
    for (x, y) in zone.chest_spots:
        d.rectangle([x * scale - 6, y * scale - 6, x * scale + 6, y * scale + 6], fill=(240, 200, 40))
    for (x, y) in SPEC[name]["doors"]:
        d.rectangle([x * scale - 8, y * scale - 8, x * scale + 8, y * scale + 8], fill=(60, 200, 90))
    for rname, r in SPEC[name]["rooms"].items():
        if r[0] == "rect":
            cx, cy = (r[1] + r[3]) // 2, (r[2] + r[4]) // 2
        elif r[0] == "bays":
            cx, cy = (r[1] + r[2]) // 2, r[3][-1] + 14
        else:
            cx, cy = r[1], r[2]
        d.text((cx * scale - len(rname) * 4, cy * scale + 16), rname, fill=(120, 200, 255), font=font)
    im.save(path)
    return path


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    for n in FLOORS:
        print(preview(n, f"{out}/{n.split(': ')[-1].replace(' ', '_').lower()}.png"))
