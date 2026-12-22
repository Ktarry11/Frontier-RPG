"""
What the Un'Goro Crater's outside maps share (docs/ungoro_brief.md, 21 Dec 2026): the jungle's trees, the ground
clutter, the chest placer and the layout steps. Each map (tools/handbuilt_ungoro_*.py) keeps its own plan and dressing.

ART: Kyle, 21 Dec 2026: "Use old art and props first. We have a lot." So every prop here is one the game already had:
Stranglethorn's jungle, Feralas's ferns and hive, the World Tree's ferns, the Titan-looking rune pillars from the sky
isles. The only new ground is the tar, made from the obsidian and river mud tiles (assets/tiles/ungoro/ground).
"""
import os
import random

import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists

T = "assets/tiles/"
STV = T + "stranglethorn/props/"
FE = T + "feralas/props/"
WT = T + "worldtree/props/"
AZ = T + "azshara/props/"
ST = T + "stonetalon/props/"
SK = T + "sky/props/"
DP = T + "dungeon_props/"
SN = T + "southern_needles/props/"
DS = T + "desolace/props/"
CE = T + "cave_entrances/"
BLD = "assets/buildings/"
REGION = "Kalimdor - Un'Goro Crater"

#: the crater's jungle: Stranglethorn's trees, with tree ferns and palms under them
JUNGLE = {
    "big":   [(STV + "stv_tree_vined.png", 11), (STV + "stv_tree_buttress.png", 10), (STV + "stv_tree_cluster.png", 10)],
    "mid":   [(STV + "stv_tree_fern.png", 7), (STV + "stv_palm_young.png", 7), (STV + "stv_screw_pine.png", 6),
              (FE + "fe_tree_fern.png", 6)],
    "small": [(STV + "stv_elephant_ear.png", 4), (STV + "stv_banana_clump.png", 5), (STV + "stv_bamboo.png", 6)],
    "woods": [(STV + "stv_tree_vined.png", 12), (STV + "stv_tree_buttress.png", 11), (STV + "stv_tree_strangler.png", 11)],
}

#: what's scattered about on open ground: (chance ceiling, most of them, stem, height, folder)
CLUTTER = [
    (0.016, 26, "stv_fern_clump", 2, STV), (0.024, 12, "stv_bromeliad", 2, STV), (0.032, 14, "wt_ferns", 2, WT),
    (0.040, 12, "stv_boulder_mossy", 3, STV), (0.047, 10, "stv_log_mossy", 3, STV), (0.050, 5, "stv_termite_mound", 4, STV),
]


def scatter_clutter(L, seed, table=CLUTTER):
    rnd = random.Random(seed)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    n = [0] * len(table)
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x]:
            continue
        r = rnd.random()
        for k, (top, most, stem, h, d) in enumerate(table):
            if r < top:
                if n[k] < most and L.prop(stem, x, y, h, path_dir=d, solid=False, nudge=0):
                    n[k] += 1
                break
    L.clutter = tuple(n)


def place_chests(L, spots):
    z = L.z
    for (x, y) in spots:
        best = min(((dx * dx + dy * dy, x + dx, y + dy) for dx in range(-7, 8) for dy in range(-7, 8)
                    if z.is_walkable(x + dx, y + dy) and z.collision_layer[y + dy][x + dx] is None), default=None)
        if best:
            L.chest(best[1], best[2])


def props(L):
    """A short hand for each folder: P["stv"]("stv_bamboo", x, y, 5)."""
    def of(d):
        return lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=d, **kw)
    return {"stv": of(STV), "fe": of(FE), "wt": of(WT), "az": of(AZ), "st": of(ST), "sk": of(SK), "dp": of(DP),
            "sn": of(SN), "ds": of(DS), "ce": of(CE), "b": of(BLD)}


def pylon(P, x, y):
    """One of the Titans' pylons: the lit rune pillar, with its crystals grown up round the foot."""
    P["sk"]("vy_rune_pillar_lit", x, y, 9, solid="core", nudge=4)
    P["az"]("az_arcane_crystal", x - 6, y + 3, 4, solid="core", nudge=5)
    P["wt"]("wt_crystal_shard", x + 6, y + 2, 4, solid="core", nudge=5)


def build(M, desc, seed, spacing=6.2, grove_keep=0.5, trees=None, clutter=CLUTTER, region=REGION):
    """Terrain, doors, dressing, trees, clutter, chests and place names, in the order every open zone does them."""
    AL = E.make_layout_class(M.SPEC, M.NAME, desc, region, M.PORTALS, M.ARRIVALS, M.NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, M.PORTALS, M.ARRIVALS, M.CAVES)
    E.seal_unreachable(L, M.START)
    M.dress(L)
    E.build_free_mask(L, M.NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    ys, xs = np.mgrid[0:M.H, 0:M.W]
    for (cx, cy, rx, ry) in M.NO_TREES:
        L.free_mask[np.hypot((xs - cx) / rx, (ys - cy) / ry) < 0.9] = False
    E.scatter_trees(L, trees or JUNGLE, seed=seed, spacing=spacing, grove_keep=grove_keep)
    scatter_clutter(L, seed + 2, clutter)
    E.seal_unreachable(L, M.START)
    place_chests(L, M.CHEST_SPOTS)
    E.register_subzones(L, M.SUBZONES)
    return L


def generate(M):
    L = M.build_layout()
    if os.path.isdir(M.BAKED_DIR) and _chunk_exists(f"{M.BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(L.zone, M.BAKED_DIR, M.W, M.H)
    return L.zone


def ell(P, cx, cy, rx, ry, lo=0.75, hi=1.05):
    from tools.bake_ashenvale import smoothstep
    return 1.0 - smoothstep(lo, hi, np.hypot((P.gx - cx) / rx, (P.gy - cy) / ry))
