"""
Hand-built the Bloodhoof Approach (160x140), level 60: Mulgore Act 4 (docs/mulgore_act4_plan.md).

North of the gorge. Ottavin's bridge lands at the south, the army digs in at its end, and Bloodhoof stands on its rise in
the north behind its palisade, held by the eclipse's demons. One map, the approach and the town together (Kyle, 5 Dec
2026); once Act 4 is done, the town is Mulgore's hub and Velanthe's door links it to Eclipsed Taurajo.

    The Bridgehead .......... the south (80,112): the army's camp at the bridge's end. Act 4's givers stand here.
    The Gorge ............... the south edge: the same chasm, from the north side. Never walkable.
    The Approach ............ the plains between the camp and the walls.
    Stonebull Lake .......... the horseshoe of water round the town on three sides, as in classic Mulgore, with a
                              bridge on the north side where the road goes on toward the bluffs.
    Bloodhoof ............... the north: the palisade ring, its great gate on the south side (80,64).
      The Market ............ the west side of the town.
      The Chieftain's Hall .. the north end, where the Hearth-Taker sits.
      The Split Totem ....... the middle, and the split beside it down to the rift.
      The Door .............. Velanthe's portal pad (72,62), dark until Act 4's end.

REUSE FIRST (Kyle, 5 Dec 2026). The ground is Mulgore's; the bridgehead is the war camp's own kit (MW1); the open
scatter is the Quillboar Ground's props; the demons in the town use Narache's iron. Kyle's BH1 sheet (Bloodhoof's own
buildings under the eclipse) is the only new art. Until it's sliced, the tauren town kit (assets/buildings/tau_*)
stands in for it, piece for piece (BH_STANDIN), and a missing bh_ file falls back to its stand-in on its own.

HARD CONTRACTS (world/portal_manager.py; world/zone_gates.PORTAL_NEEDS_QUEST)
  portals  Narache's ledge tip (100,18) <-> the bridge's end (80,126), open after mq3_across;
           Velanthe's door (72,62) <-> Eclipsed Taurajo's (77,35), open after mq4_the_door_opens
"""
import math
import os

import numpy as np

from tools import ashenvale_engine as E
from world.chunk_paths import exists as _chunk_exists  # noqa: E402

BAKED_DIR = "assets/tiles/mulgore/baked_bloodhoof"
NAME = "The Bloodhoof Approach"
W, H = 160, 140
BLD = "assets/buildings/"
MU = "assets/tiles/mulgore/props/"

BRIDGE_END = (80, 126)
DOOR = (72, 62)
WEST_EXIT = (2, 86)               # Act 6: the west road out to Western Mulgore (tools/handbuilt_mulgore_west.py)
NORTH_EXIT = (80, 2)              # Act 7: over the lake's north bridge to the Fallen Bluff Approach
PORTALS = {BRIDGE_END: "Narache", DOOR: "Eclipsed Taurajo", WEST_EXIT: "Western Mulgore",
           NORTH_EXIT: "The Fallen Bluff Approach"}
ARRIVALS = [(80, 122), (72, 65), (6, 86), (80, 6)]
START = (80, 120)

CAMP = (80, 108)
TOWN = (80, 46)                   # the middle of the palisade ring
TOWN_R = (28, 22)                 # its half-width and half-height inside the palisade
GATE = (80, 69)
MARKET = (63, 52)
HALL = (80, 29)
TOTEM = (92, 45)
RIFT_SPLIT = (97, 50)

#: STONEBULL LAKE (Kyle, 5 Dec 2026: "keep in mind bloodhoof shape in classic wow, has water"). Classic Bloodhoof sits
#: inside a horseshoe of lake that wraps it on three sides, open to the south where the road comes in, with a bridge at
#: its narrowest point carrying the road north to Thunder Bluff. Here the lake runs west, north and east round the
#: palisade, the gate faces the open south, and the north bridge (a plank deck between the lake's two arms) leads to the map's north
#: edge, where the way to the bluffs will open in Act 7.
LAKE_WEST = [(48, 74), (41, 58), (40, 40), (48, 24), (62, 14), (73, 11)]
LAKE_EAST = [(87, 11), (98, 14), (112, 24), (120, 40), (119, 58), (112, 74)]
NORTH_BRIDGE = (80, 11)

ROADS = {
    "approach": ([BRIDGE_END, (80, 118), CAMP, (79, 96), (81, 84), (80, 76), GATE, (80, 58), (80, 38)], 3.0),
    "market":   ([(80, 58), (70, 56), MARKET], 2.2),
    "totem":    ([(80, 52), (88, 50)], 2.0),
    # out the back of the town and over the lake's north bridge, toward the bluffs (Act 7)
    "north":    ([(80, 24), (80, 16), NORTH_BRIDGE, (80, 2)], 2.4),
    "east":     ([(81, 82), (104, 80), (128, 72)], 2.0),        # out onto the eastern plain
    "west":     ([(79, 96), (52, 94), (30, 86), (14, 86), (2, 86)], 2.0),   # out onto the western plain, and west (Act 6)
}
#: two arms of the horseshoe with the bridge between them: a plank deck over a neck of ground (PAVED_PATCHES), so the
#: crossing reads as a bridge and stays walkable
RIVERS = [(LAKE_WEST, 6.0, 3.6), (LAKE_EAST, 6.0, 3.6)]
FORDS = []
LAKES = {}
DEEP_SHRINK = {}


def gorge_edge(gx):
    """The gorge's north lip along the south of the map, with the bridge's landing jutting out over it at x 80."""
    gx = np.asarray(gx, float)
    return (118.0 + 3.5 * np.sin(0.06 * gx + 1.1) + 2.0 * np.sin(0.15 * gx + 0.3)
            + 12.0 * np.exp(-((gx - BRIDGE_END[0]) / 5.0) ** 4))


def gorge(gx, gy):
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    return 0.45 * (gy - gorge_edge(gx))


sea = gorge
DROP = {"haze": (20, 9, 28), "fade": 0.64, "sat": 0.4, "shadow": (1.0, 6.0)}

MESAS = [(18, 34, 10, 16, 0.1), (144, 36, 10, 18, 0), (14, 92, 8, 10, 0), (148, 96, 8, 9, 0.3),
         (30, 82, 4, 3, 0.4), (128, 90, 4, 3, 0)]
RIDGES = []
WOODS = []
BELTS = []
CLEARINGS = [(CAMP[0], CAMP[1], 14, 9), (TOWN[0], TOWN[1], 26, 20), (80, 124, 6, 5)]
GAPS = [("ell", BRIDGE_END[0], BRIDGE_END[1], 6, 6), ("ell", 80, 3, 5, 4), ("ell", 3, 86, 9, 5)]

CORRUPT_PATCHES = [(TOWN[0], TOWN[1], 30, 24), (60, 84, 10, 8), (110, 86, 12, 8)]
BURNED_PATCHES = [(MARKET[0], MARKET[1], 9, 7)]
BLUEBELL_PATCHES = [(40, 100, 9, 7), (122, 60, 10, 8)]
PAVED_PATCHES = [(BRIDGE_END[0], BRIDGE_END[1] - 2, 4, 6),           # the gorge bridge's last planks
                 (NORTH_BRIDGE[0], NORTH_BRIDGE[1], 3, 7)]            # Stonebull Lake's north bridge
LUSH = 0.6
GRADE = None


def plaza_field(P, wp):
    """The town's trodden ground inside the palisade, and the bridgehead's (na_camp_earth)."""
    return np.maximum(P.blob(TOWN[0], TOWN[1], TOWN_R[0] - 4, TOWN_R[1] - 4, 0.6, wp), P.blob(CAMP[0], CAMP[1], 12, 7, 0.6, wp))


class BloodhoofSpec(E.Spec):
    """The gorge is never walkable, its lip included."""

    def tile_kind(self, gx, gy):
        kind = super().tile_kind(gx, gy)
        kind[np.asarray(gorge(gx, gy)) > -0.6] = 3
        return kind


SPEC = BloodhoofSpec(NAME, W, H, ROADS, rivers=RIVERS, lakes=LAKES, deep_shrink=DEEP_SHRINK, sea=gorge,
                     mesas=MESAS, ridges=RIDGES, woods=WOODS, belts=BELTS, clearings=CLEARINGS,
                     rim={}, rock_rim={"north": 4, "west": 7, "east": 7}, gaps=GAPS, fords=FORDS)

#: Act 4's givers at the bridgehead (tools/build_mulgore_people.py MAPS["bloodhoof"]): the leaders' seconds dig in at
#: the bridge's end. Each is a second copy of the same person in Eclipsed Taurajo, drawing the same art (art_of).
NPC_POSITIONS = {
    "bh_grenna": (76, 104), "bh_torvah": (86, 104), "bh_keiko": (70, 108), "bh_ottavin": (90, 110),
    "bh_hakan": (84, 110), "bh_danny": (72, 109), "bh_bertrand": (66, 108), "bh_sasha": (92, 104),
    "bh_caelith": (64, 104),
    # ---- Act 5 (docs/mulgore_act5_plan.md): Bloodhoof is the hub. The leaders' seconds move into the town once the
    # count's been read, the people you bring home take up their places, and the townsfolk come in by waves.
    "bt_grenna": (70, 44), "bt_torvah": (76, 38), "bt_keiko": (84, 52), "bt_caelith": (90, 48),
    "bt_merrit": (63, 48), "bt_sylvorin": (96, 44), "bt_thrall": (86, 38), "bt_halyna": (100, 50),
    "bt_kauth": (66, 56), "bt_narm": (92, 56), "bt_well_elder": (80, 58), "bt_crew_foreman": (88, 62),
    "bt_folk_1": (60, 42), "bt_folk_2": (78, 52), "bt_folk_3": (82, 44), "bt_folk_4": (94, 39), "bt_folk_5": (66, 36),
    "bt_folk_6": (98, 58), "bt_folk_7": (74, 64), "bt_folk_8": (86, 65), "bt_folk_9": (62, 60),
    "bt_folk_10": (104, 46), "bt_folk_11": (56, 50),
    # ---- Act 6 (docs/mulgore_act6_plan.md): Sinaya, the miners' crafters' row by the gate, the bank by the hall, the
    # barter stall in the market (Gazzik's if you spared him, Ines's if you didn't: one stall, one of them), the seal
    # crew by the totem on the bury path
    "bt_sinaya": (74, 36), "bt_gazzik": (58, 54), "bt_ines": (58, 54), "bt_seal_crew": (104, 40),
    "bt_banker": (84, 30), "pt_bt_smith": (68, 62), "pt_bt_engineer": (64, 63), "pt_bt_herbs": (102, 58),
    "pt_bt_hide": (105, 51), "bt_miner_1": (70, 58), "bt_miner_2": (94, 62), "bt_goblin_1": (56, 46),
    # ---- the Horn's quartermaster (tools/build_unbroken_horn.py), between Torvah and Thrall, once the town is whole
    "bt_horn_qm": (80, 40),
}


def fields(gx, gy):
    return SPEC.fields(gx, gy)


def _smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def elevation(gx, gy):
    """The plain at 0, Bloodhoof's rise a little up, the rock 3 high, the gorge falling away to the south."""
    gx = np.asarray(gx, float)
    gy = np.asarray(gy, float)
    rock = _smooth(-0.6, 2.2, SPEC.fields(gx, gy)["cliff"])
    depth = np.asarray(gorge(gx, gy), float) / 0.45
    rise = 1.0 * np.exp(-(((gx - TOWN[0]) / 40.0) ** 2 + ((gy - TOWN[1]) / 32.0) ** 2))
    return 3.0 * rock - 5.0 * _smooth(-0.5, 8.0, depth) + rise


def tile_kind(gx, gy):
    return SPEC.tile_kind(gx, gy)


def road_dist(gx, gy, names=None):
    return SPEC.road_dist(gx, gy, names)


CAVES = {}

SUBZONES = [   # (table_key, x, y, w, h, display_name) - later registrations win on overlap
    ("The Approach", 0, 0, 160, 140, None),
    ("The Gorge", 0, 116, 160, 24, None),
    ("The Bridgehead", 60, 96, 40, 34, None),
    ("Stonebull Lake", 34, 4, 92, 74, None),
    ("Bloodhoof", 52, 24, 56, 46, None),
    ("The Market", 54, 44, 20, 16, None),
    ("The Chieftain's Hall", 66, 22, 28, 14, None),
]

#: Kyle's BH1 piece -> the tauren town piece that stands in for it until the sheet is sliced
BH_STANDIN = {
    "bh_gate_shut": (BLD, "tau_gate_arch"), "bh_gate_blown": (BLD, "mw_palisade_breach"),
    "bh_palisade": (BLD, "tau_palisade"), "bh_watchtower": (BLD, "tau_watchtower"),
    "bh_grown_lodge": (BLD, "tau_hearth_lodge"), "bh_burnt_yurt": (BLD, "tau_tent_burned"),
    "bh_market_stall": (BLD, "tau_trading_post"), "bh_market_cart": (MU, "mu_overturned_cart"),
    "bh_chieftain_hall": (BLD, "tau_great_lodge"), "bh_horned_seat": (BLD, "mw_mourning_totem"),
    "bh_fire_basket": (BLD, "mw_eclipse_brazier"), "bh_split_totem": (BLD, "tau_totem_pole"),
    "bh_engine_wreck": (BLD, "mw_siege_engine_frame"), "bh_bertrands_cot": (BLD, "mw_shrouded_bier"),
    "bh_seal_plate": (BLD, "mw_rift_instruments"), "bh_rift_split": (MU, "na_small_pit"),
}


def _bh(name):
    """(path_dir, name) for a BH1 piece: Kyle's own once it's sliced, its stand-in until then."""
    if os.path.exists(f"{MU}{name}.png"):
        return MU, name
    return BH_STANDIN[name]


def build_layout():
    AL = E.make_layout_class(SPEC, NAME,
                             "The plain north of the gorge, and Bloodhoof on its rise behind a palisade the demons "
                             "have grown into. The village fires are still burning.",
                             "Kalimdor - Mulgore", PORTALS, ARRIVALS, NPC_POSITIONS)
    L = AL()
    E.terrain(L)
    E.place_portals(L, PORTALS, ARRIVALS, CAVES)
    E.seal_unreachable(L, START)
    dress(L)
    E.build_free_mask(L, NPC_POSITIONS.values())
    for lm in L.z.landmarks:
        ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
        L.free_mask[max(0, ay):ay + h + 1, max(0, ax - 1):ax + w + 1] = False
    ys, xs = np.mgrid[0:H, 0:W]
    for (cx, cy, rx, ry) in [(TOWN[0], TOWN[1], TOWN_R[0] + 3, TOWN_R[1] + 3), (CAMP[0], CAMP[1], 16, 10)]:
        L.free_mask[((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 < 1.0] = False
    sprinkle(L)
    E.seal_unreachable(L, START)
    chests(L)
    E.register_subzones(L, SUBZONES)
    return L


SCATTER = {
    "tree":  ([("mu_split_oak", 7), ("mu_tendril_tree", 7), ("mu_sinew_tree", 7), ("mu_bleeding_stump", 4)], "core", 18),
    "scrub": ([("mu_red_grass_tuft", 2), ("mu_black_grass_tuft", 2), ("mu_pod_bush", 3), ("mu_bone_thorn_bush", 3)],
              False, 80),
    "rock":  ([("mu_growth_crack_boulder", 3), ("mu_stained_rocks", 3), ("mu_veined_boulder", 3)], "core", 20),
    "dead":  ([("mu_strider_skeleton", 3), ("mu_kodo_skull", 3), ("mu_bone_scatter", 3), ("mu_spear_shield", 3)],
              False, 20),
    "warp":  ([("mu_crimson_blister", 3), ("mu_crimson_stalks", 3), ("mu_sinew_roots", 3), ("mu_scab", 3)], False, 20),
}


def sprinkle(L):
    import random
    rnd = random.Random(6005)
    ys, xs = np.nonzero(L.free_mask)
    idx = list(range(len(xs)))
    rnd.shuffle(idx)
    got = dict.fromkeys(SCATTER, 0)
    kinds = list(SCATTER)
    for i in idx:
        x, y = int(xs[i]), int(ys[i])
        if not L.free_mask[y, x] or rnd.random() > 0.05:
            continue
        k = rnd.choice(kinds)
        items, solid, want = SCATTER[k]
        if got[k] >= want:
            continue
        name, h = rnd.choice(items)
        if L.prop(name, x, y, h, path_dir=MU, solid=solid, nudge=0):
            got[k] += 1
    L.clutter = got


CHEST_SPOTS = [(30, 100), (130, 104), (30, 56), (132, 52), (100, 34), (60, 36)]


def chests(L):
    for (x, y) in CHEST_SPOTS:
        L.chest(x, y)


def _palisade_ring():
    """Posts round the town's ellipse, every five tiles, with the gate's gap on the south side."""
    out = []
    n = 44
    for i in range(n):
        a = 2 * math.pi * i / n
        x = TOWN[0] + TOWN_R[0] * math.cos(a)
        y = TOWN[1] + TOWN_R[1] * math.sin(a)
        if abs(x - GATE[0]) < 6 and y > TOWN[1]:
            continue
        out.append((int(round(x)), int(round(y))))
    return out


#: the quest that finishes each of Bloodhoof's stages (docs/mulgore_act5_plan.md)
STAGES = {2: "mq5_the_long_walk_home", 3: "mq5_a_town_standing", 4: "mq6_a_full_town"}
#: what each ruin is rebuilt as: the tauren town kit, reused
REBUILT = {"bh_grown_lodge": BLD + "tau_hearth_lodge.png", "bh_burnt_yurt": BLD + "tau_yurt.png",
           "bh_market_stall": BLD + "tau_trading_post.png"}


def _rebuild(L, quest_id, sprite):
    """The landmark just placed swaps to its rebuilt self once quest_id is done (ui/tilemap_renderer's after_quest)."""
    lm = L.z.landmarks[-1] if L.z.landmarks else None
    if lm is not None and not lm.get("after_quest"):
        lm["after_quest"] = quest_id
        lm["after_sprite"] = sprite


def dress(L):
    def B(name, x, y, h, **kw):
        d, n = _bh(name)
        return L.prop(n, x, y, h, path_dir=d, **kw)
    K = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=BLD, **kw)                    # noqa: E731
    N = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=MU, **kw)                     # noqa: E731

    # ---- the gate first: shut until Ottavin's engine blows it (ui/tilemap_renderer._landmark_key's after_quest)
    B("bh_gate_shut", GATE[0], GATE[1], 7, solid=False, road_ok=True, nudge=0)
    gate = L.z.landmarks[-1] if L.z.landmarks else None
    if gate is not None:
        gate["after_quest"] = "mq4_ottavins_last_engine"
        d, n = _bh("bh_gate_blown")
        gate["after_sprite"] = f"{d}{n}.png"
    # ---- the palisade ring, a watchtower either side of the gate
    #      stage 4 (Act 6, mq6_a_full_town): the palisade's patched, the demons' growth cut out of it (tau_palisade)
    for (x, y) in _palisade_ring():
        if B("bh_palisade", x, y, 4, solid="core", nudge=1):
            _rebuild(L, STAGES[4], BLD + "tau_palisade.png")
    B("bh_watchtower", GATE[0] - 8, GATE[1] - 1, 7, solid="core", nudge=2)
    B("bh_watchtower", GATE[0] + 8, GATE[1] - 1, 7, solid="core", nudge=2)

    # ---- the chieftain's hall and the Hearth-Taker's seat
    B("bh_chieftain_hall", HALL[0], HALL[1], 11, solid="core", nudge=2)
    B("bh_horned_seat", HALL[0], HALL[1] + 7, 5, solid="core", nudge=2)
    for dx in (-6, 6):
        B("bh_fire_basket", HALL[0] + dx, HALL[1] + 8, 4, solid="core", nudge=2)
    # ---- the town: lodges and yurts round the middle, the market on the west side
    #      THE TOWN BUILDS UP (Kyle, 6 Dec 2026: "Keep in mind bloodhoof and Eclipsed T builds up as we do it";
    #      docs/mulgore_act5_plan.md, The town stages). Each ruin is rebuilt as the tauren town kit we already have
    #      (assets/buildings/tau_*, whole and clean) when its stage's quest is done: the west side when Kauth's inn
    #      opens (stage 2), the east side and the market when the town's standing (stage 3).
    for (x, y), n, stage in zip([(64, 38), (96, 36), (100, 54), (60, 60), (98, 62), (70, 32), (92, 32)],
                                ("bh_grown_lodge", "bh_grown_lodge", "bh_burnt_yurt", "bh_burnt_yurt",
                                 "bh_grown_lodge", "bh_burnt_yurt", "bh_burnt_yurt"),
                                (2, 3, 3, 2, 3, 2, 3)):
        if B(n, x, y, 6, solid="core", nudge=3):
            _rebuild(L, STAGES[stage], REBUILT[n])
    for (x, y) in [(MARKET[0] - 4, MARKET[1] - 3), (MARKET[0] + 4, MARKET[1] - 3), (MARKET[0] - 4, MARKET[1] + 4)]:
        if B("bh_market_stall", x, y, 5, solid="core", nudge=2):
            _rebuild(L, STAGES[3], REBUILT["bh_market_stall"])
    B("bh_market_cart", MARKET[0] + 5, MARKET[1] + 5, 4, solid="core", nudge=2)
    # ---- the totem, split, and the way down beside it
    B("bh_split_totem", TOTEM[0], TOTEM[1], 9, solid="core", nudge=1)
    B("bh_rift_split", RIFT_SPLIT[0], RIFT_SPLIT[1], 3, solid=False, road_ok=True, nudge=0)
    # ---- Velanthe's door, dark until it's lit (mq4_the_door_opens)
    K("mw_sunreach_portal_unlit", DOOR[0], DOOR[1] - 4, 5, solid=False, road_ok=True, nudge=0)
    door = L.z.landmarks[-1] if L.z.landmarks else None
    if door is not None:
        door["after_quest"] = "mq4_the_door_opens"
        door["after_sprite"] = BLD + "mw_sunreach_portal_lit.png"
        # Act 6's hand-over path: Bael'dun's heart feeds the door, and it burns (Kyle's WM1)
        door["later"] = [["mq6_hand_over_the_heart", MU + "wm_door_burning.png"]]
    # ---- the demons' iron through the town (Narache's props, reused)
    for (x, y), n in zip([(74, 42), (86, 60), (66, 46), (94, 42), (76, 54)],
                         ("na_hook_standard", "na_shackle_stake", "na_iron_cage", "na_chain_pillar", "na_mask_post")):
        N(n, x, y, 5 if n != "na_shackle_stake" else 4, solid="core", nudge=3)

    # ---- Stonebull Lake's north bridge: rope posts at either end of the plank deck (Narache's, reused)
    for y in (NORTH_BRIDGE[1] - 6, NORTH_BRIDGE[1] + 6):
        N("na_anchor_rope", NORTH_BRIDGE[0] - 3, y, 3, solid="core", nudge=1)
        N("na_anchor_rope", NORTH_BRIDGE[0] + 3, y, 3, solid="core", nudge=1)
    # ---- the Bridgehead: the war camp's own kit (MW1), reused
    for (x, y) in [(66, 100), (94, 100)]:
        K("mw_log_barricade", x, y, 4, solid="core", nudge=2)
    K("mw_braves_war_tent", 74, 116, 6, solid="core", nudge=2)
    K("mw_argent_tent", 58, 114, 6, solid="core", nudge=2)
    K("mw_liquidator_tent", 96, 114, 6, solid="core", nudge=2)
    K("mw_engineer_bench", 94, 108, 3, solid="core", nudge=2)
    K("mw_eclipse_brazier", 80, 102, 4, solid="core", nudge=2)
    K("mw_sandbag_wall", 86, 98, 3, solid="core", nudge=2)
    K("mw_shrouded_bier", 60, 110, 3, solid="core", nudge=2)
    # ---- the open plain: the Quillboar Ground's pieces, reused
    N("mu_kodo_ribcage", 44, 84, 4, solid="core", nudge=3)
    N("mu_sinew_bone_heap", 116, 70, 4, solid="core", nudge=3)
    N("mu_fused_column", 30, 60, 4, solid="core", nudge=3)
    N("mu_overturned_cart", 104, 94, 4, solid="core", nudge=3)
    N("mu_handprint_marker", 84, 90, 4, solid="core", nudge=3)


def register_baked(zone):
    if os.path.isdir(BAKED_DIR) and _chunk_exists(f"{BAKED_DIR}/ground_0_0.jpg"):
        E.register_baked(zone, BAKED_DIR, W, H)
        return True
    return False


def generate_bloodhoof():
    L = build_layout()
    register_baked(L.zone)
    return L.zone


def shape_preview(path, scale=4):
    return SPEC.shape_preview(path, scale, portals=list(PORTALS), npc=list(NPC_POSITIONS.values()))
