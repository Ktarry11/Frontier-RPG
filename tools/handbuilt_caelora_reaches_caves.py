"""
Hand-built underground of the Shattered Reaches (docs/shattered_reaches_brief.md): Kyle, 28 Nov 2026, "One cave + 5-player
dungeon", "Under a fallen island", "Something below the cloud", then "10-12 works bro... 5 bosses". Kyle's standing
rules: rooms with loops, no hallway simulators, no blobs, no shape the game already has.

  THE SEVERED VEIN   off the Pylon Fields (122,110), 8-9, a cave: one boss, trash rolled from its own table.
                     THE CRACK AND THE BORES. The anchor's crystal root runs down through the rock in a jagged crack,
                     and the Gnawers have bored round tunnels straight across it, so the cave is one zig-zag fissure
                     crossed by smooth round bores, their nests at the bores' ends, and at the top the gnawed root
                     itself, where you first catch one at work: the Root-Gnawer.

  THE HANGING DEEP   off the Tether (134,162), 10-12, a 5-player dungeon, five bosses. VEYL, UPSIDE DOWN. You climb
                     down the Tether's chains onto the island that tore loose, and go down through it:
        1 VEYL'S TILTED SQUARE   the island's town, still standing, tilted; the salvagers who came for what was left
                                 are camped in it. Foreman Corvin Ash.
        2 THE BELL ROOKERY       east: the fallen bell tower, where the storm rocs nest now. Old Galewing.
        3 THE ROOT HALLS         down through the split into the island's underside: its roots hang over open sky,
                                 and you cross on them from knot to knot. The Anchor-Warden, the old construct that
                                 keeps the anchor, on the machinery knot.
        4 THE GNAWED VEIN        west: the anchor's root channel, bored hollow, the Gnawers' brood in it.
                                 Brood-Mother Skarn.
        5 THE ANCHOR HEART       the bottom: the crystal anchor on its platform over the open sky, and the thing from
                                 below the cloud that has hold of it and is pulling Veyl down. The Underjaw.
        THE LONG CHAIN           a ledge up the east side on the old anchor chain, from the Heart to the Rookery: the way
                                 back up, and a way past the middle for a party that wants it (Kyle: "if people want to
                                 skip bosses they can"). A fast exit by the Underjaw climbs straight out to the Tether.

The open sky under Veyl is real collision (lava tiles under the hood), painted as cloud far below.

HARD CONTRACTS (world/portal_manager.py)
  the Severed Vein   (40,81) <-> the Shattered Reaches (122,110)
  the Hanging Deep   (90,3) <-> the Shattered Reaches (134,162); FAST_EXIT (128,146) -> the Tether, one way
"""
from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube
from tools.dungeon_builder import Builder

SKP = "assets/tiles/sky/props/"
CSP = "assets/tiles/caelora/props/"
BLD = "assets/buildings/"

PARENT = "The Shattered Reaches"
VEIN = "The Severed Vein"
DEEP = "The Hanging Deep"

# ============================================================================================ THE SEVERED VEIN
VEIN_SIZE = (80, 84)
VEIN_PORTAL = (40, 81)
VEIN_BAKED = "assets/tiles/caelora/baked_severed_vein"
VEIN_BOSSES = {}
VEIN_CHESTS = []
VEIN_ROOMS = {}
#: the crack, zig-zagging up the anchor's root from the mouth to the gnawed root
CRACK = [(40, 74), (31, 64), (38, 52), (27, 40), (35, 27), (40, 18)]
#: the Gnawers' bores, round and straight, cut across the crack; each ends in a nest
BORES = [[(8, 66), (72, 58)], [(10, 44), (68, 32)], [(66, 58), (64, 32)]]
NESTS = [(70, 58, 6, 5), (66, 31, 6, 5), (11, 44, 5, 4), (9, 66, 5, 4)]


def _near_walkable(zone, x, y, rad=5, dry=True):
    best = None
    for dy in range(-rad, rad + 1):
        for dx in range(-rad, rad + 1):
            xx, yy = int(x) + dx, int(y) + dy
            if not zone.is_walkable(xx, yy):
                continue
            if dry and zone.base_layer[yy][xx] in ("shallow_water", "deep_water"):
                continue
            d = dx * dx + dy * dy
            if best is None or d < best[0]:
                best = (d, xx, yy)
    return None if best is None else (best[1], best[2])


def build_vein():
    W, H = VEIN_SIZE
    zone = Tilemap(VEIN, W, H, "The crack where the anchor's crystal root runs down through the rock, and the round "
                              "bores something has chewed straight across it.")
    zone.is_cave = True
    zone.region = PARENT
    zone.fixed_spawns = False
    px, py = VEIN_PORTAL
    L = CaveLayout(zone, (px, py - 2))
    b = L.b
    tube(b, [VEIN_PORTAL, (40, 74)], 4.0, 4.5, ph=0.3)
    tube(b, CRACK, 3.4, 3.0, ph=1.1)                       # the crack: narrow and jagged
    for i, (cx, cy) in enumerate(CRACK[1:-1]):              # it opens a little at every turn
        cavern(b, cx, cy, 4, 3, 25 * i, 0.5 + 0.4 * i)
    for i, pts in enumerate(BORES):                         # the bores: even, round and straight
        tube(b, pts, 3.6, 3.6, ph=0.0 + 0.01 * i)
    for i, (cx, cy, rx, ry) in enumerate(NESTS):
        cavern(b, cx, cy, rx, ry, 15 * i, 1.0 + 0.5 * i)
    cavern(b, 40, 12, 14, 8, 0, 0.8)                        # the gnawed root, at the top
    zone.collision_layer[py][px] = None
    L.mark("portal", px, py)
    boss = _near_walkable(zone, 40, 12)
    VEIN_BOSSES.clear()
    VEIN_BOSSES["The Root-Gnawer"] = boss
    L.mark("boss_marker", *boss)
    zone.boss_position = boss
    zone.boss_positions = [(boss[0], boss[1], "The Root-Gnawer")]
    VEIN_CHESTS[:] = []
    for (x, y) in [(72, 60), (64, 29), (9, 42), (8, 68)]:
        p = _near_walkable(zone, x, y)
        VEIN_CHESTS.append(p)
        L.mark("chest", *p)
    zone.add_subzone(VEIN, 0, 0, W, H)
    VEIN_ROOMS.clear()
    VEIN_ROOMS.update({"The Crack": (22, 18, 22, 60), "The Low Bore": (4, 58, 72, 14),
                       "The High Bore": (4, 26, 68, 22), "The Gnawed Root": (24, 2, 34, 18)})
    for rname, r in VEIN_ROOMS.items():
        zone.add_subzone(rname, *r)
    return zone, L


def dress_vein(zone, L):
    def P(name, x, y, h, where, solid="core"):
        p = _near_walkable(zone, x, y, rad=3)
        return L.prop(name, p[0], p[1], h, where=where, solid=solid) if p else L.skipped.append((name, x, y))
    P("cs_crystal_grey_core", 40, 8, 6, CSP)          # the anchor's root, gnawed half through
    P("cs_crystal_dark", 30, 14, 4, CSP)
    P("cs_crystal_dark", 50, 14, 4, CSP)
    P("cs_mite_eggs", 70, 60, 3, CSP, solid=False)    # what the Gnawers leave in their nests
    P("cs_mite_eggs", 66, 33, 3, CSP, solid=False)
    P("cs_crystal_burst", 32, 62, 4, CSP)
    P("sk_crystal_dim", 36, 50, 3, SKP)
    P("cs_chain_pile", 26, 40, 3, CSP)
    P("sk_crystal_blue", 36, 26, 3, SKP)
    return zone, L


def build_vein_full():
    zone, L = build_vein()
    dress_vein(zone, L)
    L.finish([VEIN_PORTAL] + list(VEIN_BOSSES.values()) + VEIN_CHESTS)
    return zone, L


def build_vein_baked():
    return build_vein_full()


VEIN_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.5},
                    light={"layer": "light_crystal_cave", "strength": 0.3, "breathe": 0.3},
                    particles={"sprites": ["p_shard_crystal", "p_dust_mote"], "count": 6, "size": 0.4, "fall": 6,
                               "wind": 0, "sway": 8, "spin": 30})


def generate_vein():
    zone, _L = build_vein_full()
    register_baked(zone, VEIN_BAKED)
    for k, v in VEIN_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


# ============================================================================================ THE HANGING DEEP
DEEP_BAKED = "assets/tiles/caelora/baked_hanging_deep"
W, H = 180, 160
PORTAL = (90, 3)
FAST_EXIT = (128, 146)

#: name -> ("rect", x0, y0, x1, y1, chamfer) or ("lobes", [(cx, cy, rx, ry)]): the floor, cut first
ROOMS = {
    "Veyl's Tilted Square": ("rect", 60, 8, 120, 44, 5),
    #: the fallen bell tower, lying on its side: a long hall where its shaft came down, the belfry's round end
    "The Bell Rookery":     ("lobes", [(150, 22, 9, 7), (156, 34, 8, 6), (146, 44, 7, 5), (162, 46, 5, 4)]),
    #: the island's underside: an uneven hollow, wider where the roots spread and pinched where the rock holds
    "The Root Halls":       ("lobes", [(68, 84, 20, 12), (100, 78, 18, 11), (122, 96, 14, 11), (88, 104, 22, 8),
                                       (60, 100, 9, 7)]),
    #: the anchor's root channel, bored hollow: a string of round bore-chambers down a curve, the brood at the end
    "The Gnawed Vein":      ("lobes", [(50, 112, 6, 5), (42, 120, 7, 5), (32, 126, 6, 5), (22, 134, 9, 7),
                                       (38, 136, 5, 4)]),
    #: the heart: a broken ledge round the drop, wide on the west where the bore comes in, a thin lip on the east
    "The Anchor Heart":     ("lobes", [(100, 134, 16, 11), (124, 132, 12, 9), (112, 148, 18, 7), (132, 144, 7, 6)]),
}
#: the open sky under Veyl, laid back over the floor (impassable): (cx, cy, rx, ry)
SKY_HOLES = [
    (70, 86, 17, 9), (100, 80, 15, 8), (120, 97, 11, 8), (88, 102, 18, 5), (84, 92, 12, 6),   # under the roots
    (106, 138, 13, 8), (122, 136, 8, 6), (114, 146, 11, 4),                                    # the heart's drop
]
#: the root knots and the anchor's platform, standing in the sky: (cx, cy, rx, ry)
KNOTS = [
    (90, 68, 6, 4),                                 # the landing, at the foot of the split
    (90, 82, 5, 4), (122, 90, 7, 5), (102, 104, 5, 4), (62, 96, 5, 4),
    (52, 74, 4, 3),                                 # a knot off to the west, a cache on it
    (112, 138, 7, 5),                               # the anchor's platform
]
#: (points, width): passages, root bridges, the causeway and the Long Chain. Widths are _carve_path's (2w + 1 across)
PASSAGES = [
    ([(90, 4), (90, 12)], 2),                                   # down the chains onto Veyl
    ([(118, 26), (142, 22)], 2),                                # the square to the rookery
    ([(90, 44), (88, 54), (90, 64)], 2),                        # the split, down into the underside
    # the root bridges
    ([(90, 68), (90, 82)], 1),
    ([(90, 82), (106, 86), (122, 90)], 1),
    ([(122, 90), (112, 98), (102, 104)], 1),
    ([(102, 104), (82, 100), (62, 96)], 1),
    ([(90, 82), (76, 90), (62, 96)], 1),                       # the short way across, past the Warden
    ([(90, 70), (70, 72), (52, 74)], 1),
    ([(62, 96), (52, 106), (44, 114)], 2),                     # off the roots into the vein
    ([(26, 136), (42, 137), (64, 140), (88, 134)], 2),                    # the vein's bore out to the Heart's ledge
    ([(90, 136), (106, 138)], 1),                              # the causeway out to the anchor
    # the Long Chain: from the Heart's east ledge up the side to the rookery
    ([(134, 140), (150, 118), (158, 84), (160, 58), (160, 48)], 1),
]
BOSS_LIST = [
    (90, 36, "Foreman Corvin Ash"),
    (156, 34, "Old Galewing"),
    (122, 90, "The Anchor-Warden"),
    (22, 134, "Brood-Mother Skarn"),
    (112, 138, "The Underjaw"),
]
BOSSES = {}
CHESTS = []
TRASH = []

DRESSING = [
    # Veyl's square: the town, tilted, and the salvagers' camp in it
    ("cs_cottage_ruin", 70, 18, 5, CSP, "core"), ("cs_patched_cottage", 108, 18, 7, BLD, "core"),
    ("cs_cottage_ruin", 72, 38, 5, CSP, "core"), ("cs_name_memorial", 90, 22, 4, CSP, "core"),
    ("cs_overturned_cart", 102, 34, 3, CSP, "core"), ("cs_salvage_pile", 82, 40, 3, CSP, False),
    ("cs_salvage_pile", 98, 40, 3, CSP, False), ("cs_camp_kettle", 90, 42, 2, CSP, False),
    ("cs_empty_basin", 80, 26, 3, CSP, "core"), ("cs_lamp_sign", 112, 30, 4, CSP, "core"),
    # the rookery: the fallen bell, the broken tower
    ("sk_ancient_bell", 150, 22, 4, SKP, "core"), ("cs_toppled_tower", 146, 44, 6, CSP, "core"),
    ("cs_scorched_tree", 162, 46, 5, CSP, "core"),
    # the root halls: roots hanging on the knots, the anchor machinery on the Warden's knot
    ("sk_trailing_roots", 90, 80, 4, SKP, False), ("sk_trailing_roots", 62, 94, 4, SKP, False),
    ("sk_engine_pylon", 126, 88, 5, SKP, "core"), ("sk_giant_gear", 118, 94, 3, SKP, False),
    ("sk_root_chunk", 102, 102, 3, SKP, False),
    # the gnawed vein: the brood
    ("cs_mite_eggs", 30, 132, 3, CSP, False), ("cs_mite_eggs", 18, 136, 3, CSP, False),
    ("cs_mite_eggs", 52, 112, 3, CSP, False), ("cs_crystal_dark", 44, 118, 4, CSP, "core"),
    # the heart: the anchor itself, and its chains
    ("cs_crystal_grey_core", 112, 134, 6, CSP, "core"), ("cs_chain_anchor", 92, 128, 4, CSP, "core"),
    ("cs_chain_anchor", 132, 126, 4, CSP, "core"),
]


def _dress(b):
    z = b.zone
    for (name, x, y, h, where, solid) in DRESSING:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-6, 7) for dx in range(-6, 7)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            raise AssertionError(("prop with no floor within reach", name, x, y))
        b.prop(f"{where}{name}.png", spot[1], spot[2], h, solid=solid, fraction=0.3)


def _seal_strays(zone):
    from collections import deque
    start = (PORTAL[0], PORTAL[1] + 1)
    seen, q = {start}, deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in seen and 0 <= n[0] < W and 0 <= n[1] < H and zone.is_walkable(*n):
                seen.add(n)
                q.append(n)
    for y in range(H):
        for x in range(W):
            if (x, y) not in seen and zone.is_walkable(x, y):
                zone.collision_layer[y][x] = "rock"


def build_deep():
    zone = Tilemap(DEEP, W, H,
                   "Veyl, the island that tore loose, hanging below the Tether by its chains: its town tilted, its "
                   "roots over open sky, and something from below the cloud with hold of its anchor.")
    zone.is_cave = True
    zone.region = PARENT
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for name, spec in ROOMS.items():
        if spec[0] == "rect":
            _k, x0, y0, x1, y1, ch = spec
            b.rect(x0, y0, x1, y1, chamfer=ch)
        else:
            b.lobes(spec[1])
    b.lobes(SKY_HOLES, base="lava")
    b.lobes(KNOTS)
    for pts, wdt in PASSAGES:
        b.corridor(pts, width=wdt)
    for (x, y) in (PORTAL, FAST_EXIT):
        zone.collision_layer[y][x] = None
    zone.collision_layer[PORTAL[1] + 1][PORTAL[0]] = None
    _seal_strays(zone)
    _dress(b)
    _seal_strays(zone)
    fixed = []
    for (x, y, n) in BOSS_LIST:
        if not zone.is_walkable(x, y):
            raise AssertionError(("boss standing in rock or sky", n, x, y))
        fixed.append((x, y, n))
    BOSSES.clear()
    BOSSES.update({n: (x, y) for (x, y, n) in fixed})
    zone.boss_position = BOSS_LIST[-1][:2]
    zone.boss_positions = list(fixed)
    chests = [(64, 12), (116, 40), (162, 36), (52, 74), (122, 96), (14, 134), (48, 126), (134, 132)]
    CHESTS[:] = [c for c in chests if zone.is_walkable(*c)]
    zone.add_subzone(DEEP, 0, 0, W, H)
    for name, spec in ROOMS.items():
        if spec[0] == "rect":
            _k, x0, y0, x1, y1, _c = spec
            zone.add_subzone(name, x0 - 4, y0 - 4, x1 - x0 + 9, y1 - y0 + 9)
        else:
            lobes = spec[1]
            x0 = min(cx - rx for (cx, cy, rx, ry) in lobes)
            x1 = max(cx + rx for (cx, cy, rx, ry) in lobes)
            y0 = min(cy - ry for (cx, cy, rx, ry) in lobes)
            y1 = max(cy + ry for (cx, cy, rx, ry) in lobes)
            zone.add_subzone(name, x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 4)
    zone.add_subzone("The Long Chain", 136, 52, 26, 80)
    return zone, b


def _trash():
    """Hand-placed, top to bottom. Each pack(...) is one pull, filled to three or four beside itself."""
    T = []

    def pack(lvl, *spots):
        T.append([(x, y, m, lvl) for (x, y, m) in spots])

    # VEYL'S TILTED SQUARE: the salvagers stripping what's left
    pack(10, (74, 14, "Veyl Salvager"), (78, 16, "Veyl Salvager"), (76, 20, "Salvage Lookout"))
    pack(10, (104, 14, "Veyl Salvager"), (100, 18, "Salvage Bruiser"), (106, 22, "Salvage Lookout"))
    pack(10, (66, 28, "Salvage Bruiser"), (70, 30, "Veyl Salvager"), (64, 32, "Salvage Lookout"))
    pack(10, (112, 26, "Veyl Salvager"), (114, 32, "Salvage Bruiser"))
    pack(10, (86, 28, "Veyl Salvager"), (94, 28, "Salvage Lookout"))
    # THE BELL ROOKERY
    pack(11, (148, 20, "Galewing Fledgling"), (152, 22, "Storm Harpy"), (146, 24, "Galewing Fledgling"))
    pack(11, (154, 36, "Storm Harpy"), (158, 32, "Squall Imp"), (152, 34, "Galewing Fledgling"))
    pack(11, (146, 44, "Squall Imp"), (144, 42, "Storm Harpy"))
    pack(11, (162, 46, "Galewing Fledgling"), (161, 44, "Squall Imp"))
    # THE ROOT HALLS: the anchor's keepers, and the first of what came up
    pack(11, (90, 66, "Anchor Golem"), (88, 70, "Anchor Tender"), (92, 70, "Anchor Tender"))
    pack(11, (90, 82, "Gnawer Drone"), (88, 84, "Gnawer Drone"), (92, 80, "Anchor Tender"))
    pack(11, (62, 96, "Anchor Golem"), (60, 98, "Gnawer Drone"), (64, 94, "Gnawer Drone"))
    pack(11, (102, 104, "Gnawer Drone"), (100, 106, "Gnawer Spitter"), (104, 102, "Anchor Tender"))
    pack(11, (52, 74, "Gnawer Spitter"), (54, 72, "Gnawer Drone"))
    # THE GNAWED VEIN: the brood
    pack(12, (48, 112, "Gnawer Drone"), (44, 116, "Gnawer Spitter"), (50, 116, "Gnawer Burrower"))
    pack(12, (36, 122, "Gnawer Burrower"), (32, 118, "Gnawer Drone"), (38, 126, "Gnawer Spitter"))
    pack(12, (56, 139, "Gnawer Burrower"), (62, 140, "Gnawer Drone"))
    # THE ANCHOR HEART: round the ledge
    pack(12, (90, 132, "Gnawer Burrower"), (88, 140, "Cloudborn Shade"), (92, 128, "Gnawer Spitter"))
    pack(12, (112, 150, "Cloudborn Shade"), (106, 148, "Gnawer Burrower"), (118, 148, "Gnawer Drone"))
    pack(12, (134, 136, "Cloudborn Shade"), (132, 140, "Gnawer Burrower"), (136, 130, "Gnawer Spitter"))
    # THE LONG CHAIN
    pack(11, (152, 110, "Storm Harpy"), (152, 106, "Squall Imp"))
    pack(11, (156, 72, "Galewing Fledgling"), (156, 68, "Storm Harpy"))
    return T


def _snap(zone, spots, rad=8):
    out = []
    for (x, y, m, lvl) in spots:
        if zone.is_walkable(x, y):
            out.append((x, y, m, lvl))
            continue
        best = None
        for r in range(1, rad + 1):
            for dy in range(-r, r + 1):
                for dx in range(-r, r + 1):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < zone.width and 0 <= ny < zone.height and zone.is_walkable(nx, ny):
                        d = dx * dx + dy * dy
                        if best is None or d < best[0]:
                            best = (d, nx, ny)
            if best:
                break
        if best is None:
            raise AssertionError(("trash with no floor within reach", m, x, y))
        out.append((best[1], best[2], m, lvl))
    return out


def build_deep_baked():
    return build_deep()


DEEP_EFFECTS = dict(shade={"layer": "shade_cave_vignette", "strength": 0.35},
                    light={"layer": "light_overcast", "strength": 0.22, "breathe": 0.2},
                    particles={"sprites": ["p_dust_mote", "p_leaf_grey"], "count": 7, "size": 0.45, "fall": 10,
                               "wind": 24, "sway": 16, "spin": 40})


def generate_deep():
    zone, _b = build_deep()
    from world.dungeon_packs import attach_packs
    avoid = [PORTAL, FAST_EXIT] + [tuple(b[:2]) for b in zone.boss_positions]
    packs = attach_packs(zone, [_snap(zone, p) for p in _trash()], avoid=avoid)
    TRASH[:] = [m for p in packs for m in p]
    register_baked(zone, DEEP_BAKED)
    for k, v in DEEP_EFFECTS.items():
        setattr(zone, k, dict(v))
    return zone


def _reach(zone, start):
    from collections import deque
    seen, q = {start}, deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n not in seen and zone.is_walkable(*n):
                seen.add(n)
                q.append(n)
    return seen


if __name__ == "__main__":
    z, L = build_vein_full()
    seen = _reach(z, (VEIN_PORTAL[0], VEIN_PORTAL[1] - 2))
    print(VEIN, "| walkable", sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width)),
          "| boss reached", VEIN_BOSSES["The Root-Gnawer"] in seen, "| skipped", L.skipped)
    z, _ = build_deep()
    seen = _reach(z, (PORTAL[0], PORTAL[1] + 2))
    print(DEEP, "| walkable", sum(z.is_walkable(x, y) for y in range(H) for x in range(W)),
          "| bosses reached", all(tuple(b[:2]) in seen for b in z.boss_positions),
          "| exit reached", FAST_EXIT in seen, "| chests", len(CHESTS))
