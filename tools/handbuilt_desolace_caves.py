"""
Hand-built Desolace caves (claude/desolace_brief.md: "Three, one per map, each its own shape and people"). Caves, not
dungeons: bosses pinned by the map, trash rolled from the cave's own table (zone.fixed_spawns = False), no set packs.
Thunder Axe Fortress and Maraudon are their own modules.

Kyle, 20 Dec 2026: three caves, one per map, each with real sections and more than one boss. Then, the same day: "No
spirals or half spirals. Stop that", "Try some more creative builds", and a page of hand-drawn cave maps to take ideas
from. What those maps share, and what these three are built on: organic chambers made of lobes, jagged walls, fingers
and islands of rock pushing into the rooms so you can go round them, narrow necks between chambers, side lobes off the
main way, and low wet ground in places. No symbols, no geometry.

  HOOFROCK HOLLOW     under the Kolkar's camp in Desolace North (36,30), 32-34. A column of chambers climbing north. The
                      way in opens into a wide entry hall, a neck leads up into the war fire's hall, where two fingers of
                      rock split the floor into loops, and the pens are a side lobe off its west wall with stalls of rock
                      between them. The windcaller's spring is a wet lobe to the north-east, reached two ways. A winding
                      neck climbs from the hall's top to the khan's hall. Three bosses: Gnashmaw in the pens (optional),
                      Windcaller Teshra at the spring (optional), and Khan Ozhar in the hall.
  THE SALT SINK       under the Saltglass in Desolace Middle (162,150), 35-37. A great flat of salt with islands of rock
                      standing in it and brine lying shallow along its low edge, a lobe off each side, and a neck down to
                      a deep brine lake. The west lobe has its own way down to the lake, so the bottom is a loop. Two
                      bosses: Old Greyshell in the east lobe (optional), and the Brine Mourner on the lake's shore.
  THE HOLLOW OF MASKS under the Coven's rim in Desolace South (150,84), 38-40. A brow gallery under the door, then one big
                      chamber that runs right round a mass of rock in its middle, so you can go either way. Off each side
                      is a fel-flooded lobe where a sister keeps her mask, and from the chamber's foot a neck goes down to
                      the long hall where the satyrs hang the rest, with fingers of rock between the racks. Three bosses:
                      Sister Zyrelle in the west lobe and Sister Qethra in the east (both optional), and the Masklord.

Every way in and out is a portal; you arrive two tiles inside it.
"""
import math

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import CaveLayout, register_baked, _apply_pools  # noqa: F401
from tools.handbuilt_echo_caves import cavern, tube

DP = "assets/tiles/dungeon_props/"
SN = "assets/tiles/southern_needles/props/"
DW = "assets/tiles/deadwind/props/"
DS = "assets/tiles/desolace/props/"
BLD = "assets/buildings/"
NA = "assets/tiles/mulgore/props/"

HOOF, SINK, MASKS = "Hoofrock Hollow", "The Salt Sink", "The Hollow of Masks"
CAVES = (HOOF, SINK, MASKS)
SLUG = {HOOF: "hoofrock_hollow", SINK: "salt_sink", MASKS: "hollow_of_masks"}
BAKED = {n: f"assets/tiles/desolace/baked_{SLUG[n]}" for n in CAVES}
PARENT = {HOOF: "Desolace North", SINK: "Desolace Middle", MASKS: "Desolace South"}
DESC = {
    HOOF: "The Kolkar's den under their camp: one long horseshoe of tunnel round a core of rock, pens in the walls, and "
          "the khan's hall at the far foot.",
    SINK: "A sinkhole that opened in the salt when the graft came through. A ramp winds down its walls to a brine lake "
          "at the bottom, and something down there has been mining the salt.",
    MASKS: "The satyrs carved their hollow in the shape of the face they pray to. Its eyes are full of fel, and its "
           "mouth is where they keep the masks.",
}
SIZE = {HOOF: (110, 110), SINK: (120, 104), MASKS: (112, 104)}
#: the door, and the tile its overworld exit lands one step outside (world/portal_manager.py)
PORTALS = {HOOF: [(31, 107)], SINK: [(24, 2)], MASKS: [(56, 2)]}
BOSSES = {n: {} for n in CAVES}
CHESTS = {n: [] for n in CAVES}
ROOM_NAMES = {n: {} for n in CAVES}
POOLS = {n: [] for n in CAVES}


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


def _snapped(zone, L):
    def P(name, x, y, h, **kw):
        p = _near_walkable(zone, x, y, rad=3)
        return L.prop(name, p[0], p[1], h, **kw) if p else L.skipped.append((name, x, y, "no floor near"))
    return P


def _new(name):
    W, H = SIZE[name]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = PARENT[name]
    zone.fixed_spawns = False
    px, py = PORTALS[name][0]
    start = (px, py - 2) if py > H // 2 else (px, py + 2)
    return zone, CaveLayout(zone, start)


def _place(zone, L, name, bosses, chests, rooms):
    for (px, py) in PORTALS[name]:
        zone.collision_layer[py][px] = None
        L.mark("portal", px, py)
    fixed = []
    for (x, y, n) in bosses:
        p = _near_walkable(zone, x, y, dry=False)
        assert p, (name, n, x, y)
        fixed.append((p[0], p[1], n))
        L.mark("boss_marker", p[0], p[1])
    BOSSES[name].clear()
    BOSSES[name].update({n: (x, y) for (x, y, n) in fixed})
    zone.boss_position = (fixed[0][0], fixed[0][1])
    zone.boss_positions = list(fixed)
    CHESTS[name][:] = []
    for (x, y) in chests:
        p = _near_walkable(zone, x, y)
        assert p, (name, x, y)
        CHESTS[name].append(p)
        L.mark("chest", *p)
    W, H = SIZE[name]
    zone.add_subzone(name, 0, 0, W, H)
    ROOM_NAMES[name].clear()
    for rname, (x, y, w, h) in rooms.items():
        zone.add_subzone(rname, x, y, w, h)
        ROOM_NAMES[name][rname] = (x, y, w, h)


# ============================================================================================ organic pieces
def chamber(b, cx, cy, r, lobes, seed, squash=1.0):
    """An organic chamber: one core and `lobes` overlapping lumps round it, never a clean circle."""
    import random
    rnd = random.Random(seed)
    cavern(b, cx, cy, r * 0.8, r * 0.8 * squash, rnd.uniform(0, 90), rnd.uniform(0, 6))
    for i in range(lobes):
        a = 2 * math.pi * i / lobes + rnd.uniform(-0.5, 0.5)
        d = r * rnd.uniform(0.45, 0.75)
        rr = r * rnd.uniform(0.38, 0.6)
        cavern(b, cx + d * math.cos(a), cy + d * math.sin(a) * squash, rr, rr * rnd.uniform(0.6, 0.95),
               rnd.uniform(0, 180), rnd.uniform(0, 6))


def rock(zone, pts, w, seed):
    """A finger of rock pushed into a room along `pts`, its width breathing, so it splits the floor into loops."""
    import random
    rnd = random.Random(seed)
    line = []
    for (a, c) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(c[0] - a[0], c[1] - a[1]) * 2))
        line += [(a[0] + (c[0] - a[0]) * i / n, a[1] + (c[1] - a[1]) * i / n) for i in range(n)]
    line.append(pts[-1])
    ph = rnd.uniform(0, 6)
    for i, (x, y) in enumerate(line):
        rr = w * (0.75 + 0.35 * math.sin(i * 0.5 + ph))
        for yy in range(int(y - rr) - 1, int(y + rr) + 2):
            for xx in range(int(x - rr) - 1, int(x + rr) + 2):
                if (xx - x) ** 2 + (yy - y) ** 2 <= rr * rr and 1 <= xx < zone.width - 1 and 1 <= yy < zone.height - 1:
                    zone.collision_layer[yy][xx] = "rock"
                    zone.set_tile(xx, yy, "dirt", "base")


# ============================================================================================ HOOFROCK HOLLOW
ENTRY = (32, 92)
FIRE = (50, 58)
PENS = (16, 50)
SPRING = (84, 42)
HALL = (60, 14)


def build_hoof():
    name = HOOF
    zone, L = _new(name)
    b = L.b
    tube(b, [PORTALS[name][0], (31, 100)], 3.6, 4.4, ph=0.2)
    chamber(b, ENTRY[0], ENTRY[1], 13, 5, 101)
    tube(b, [(36, 82), (40, 76), (44, 70)], 3.0, 3.4, ph=0.8)              # the neck up
    chamber(b, FIRE[0], FIRE[1], 19, 6, 102, squash=0.85)
    chamber(b, PENS[0], PENS[1], 11, 4, 103, squash=1.3)
    tube(b, [(32, 54), (24, 51)], 3.2, 3.2, ph=1.3)
    chamber(b, SPRING[0], SPRING[1], 12, 4, 104)
    tube(b, [(66, 56), (76, 48)], 3.0, 3.0, ph=1.6)                         # the spring, the low way
    tube(b, [(56, 42), (66, 34), (76, 36)], 2.6, 2.6, ph=1.9)               # and the high way: a loop
    tube(b, [(48, 42), (44, 32), (50, 24), (56, 20)], 2.8, 3.0, ph=2.2)     # the winding neck up to the khan
    chamber(b, HALL[0], HALL[1], 13, 5, 105, squash=0.75)
    # fingers of rock: two in the war fire's hall, stalls in the pens, one splitting the khan's hall
    rock(zone, [(40, 50), (46, 54), (50, 52)], 1.8, 201)
    rock(zone, [(60, 66), (64, 62), (66, 64)], 1.7, 202)
    rock(zone, [(8, 44), (13, 45)], 1.3, 203)
    rock(zone, [(8, 56), (13, 55)], 1.3, 204)
    rock(zone, [(56, 6), (58, 11)], 1.5, 205)
    rock(zone, [(24, 92), (28, 96)], 1.5, 206)
    pools = [(SPRING[0] + 2, SPRING[1] + 2, 6.0, 4.0, 0.4)]
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=True)
    _place(zone, L, name, [(HALL[0] + 4, HALL[1], "Khan Ozhar"),
                           (PENS[0] + 2, PENS[1], "Gnashmaw"),
                           (SPRING[0] - 6, SPRING[1] - 2, "Windcaller Teshra")],
           [(PENS[0], PENS[1] - 10), (HALL[0] - 10, HALL[1] + 3), (ENTRY[0] + 10, ENTRY[1] + 2)],
           {"The Way In": (16, 78, 34, 28), "The War Fire": (30, 40, 42, 34), "The Pens": (2, 36, 26, 28),
            "The Windcaller's Spring": (70, 28, 30, 28), "The Climb": (40, 18, 20, 26),
            "The Khan's Hall": (44, 2, 34, 24)})
    return zone, L


def dress_hoof(zone, L):
    P = _snapped(zone, L)
    P("sn_kodo_skull", 26, 86, 3, where=SN, solid="core")
    P("den_stalagmite_pair", 40, 94, 4, solid="core")
    # the war fire: the fire, the drums, spears stood round it
    P("vot_fire_pit", FIRE[0] + 2, FIRE[1] + 4, 2, solid="core")
    P("ds_gelkis_drum", FIRE[0] - 10, FIRE[1] + 6, 3, where=DS, solid="core")
    P("rf_skull_spears", FIRE[0] + 10, FIRE[1] - 6, 4, solid="core")
    # the pens
    P("vot_hide_rack", PENS[0] - 4, PENS[1] - 6, 3, solid="core")
    P("den_leg_bones", PENS[0] + 4, PENS[1] + 6, 2, solid="core")
    P("ds_water_trough", PENS[0] - 3, PENS[1] + 8, 3, where=DS, solid="core")
    # the windcaller's spring
    P("ds_spirit_cairn", SPRING[0] + 8, SPRING[1] - 6, 4, where=DS, solid="core")
    P("ds_gelkis_totem", SPRING[0] - 2, SPRING[1] - 8, 5, where=DS, solid="core")
    # the climb
    P("ds_magram_stakes", 46, 30, 4, where=DS, solid="core")
    # the khan's hall
    P("ds_gelkis_stones", HALL[0] + 8, HALL[1] - 4, 5, where=DS, solid="core")
    P("ds_magram_trophies", HALL[0] - 6, HALL[1] - 5, 4, where=DS, solid="core")
    P("ds_horn_ring", HALL[0] + 12, HALL[1] + 5, 3, where=DS, solid="core")
    return zone, L


# ============================================================================================ THE SALT SINK
ENTRY_S = (24, 14)
FLAT = (58, 42)
WEST_L = (18, 52)
EAST_L = (98, 30)
LAKE = (62, 84)


def build_sink():
    name = SINK
    zone, L = _new(name)
    b = L.b
    tube(b, [PORTALS[name][0], (24, 6)], 3.6, 4.0, ph=0.2)
    chamber(b, ENTRY_S[0], ENTRY_S[1], 10, 4, 301)
    tube(b, [(28, 18), (36, 26), (44, 32)], 3.4, 4.0, ph=0.6)
    chamber(b, FLAT[0], FLAT[1], 24, 7, 302, squash=0.8)                    # the great flat
    chamber(b, WEST_L[0], WEST_L[1], 11, 4, 303, squash=1.2)
    tube(b, [(36, 46), (26, 50)], 3.0, 3.0, ph=1.1)
    chamber(b, EAST_L[0], EAST_L[1], 12, 5, 304)
    tube(b, [(72, 38), (82, 34), (92, 30)], 3.0, 3.2, ph=1.4)
    tube(b, [(62, 60), (60, 68), (62, 72)], 3.0, 3.4, ph=1.7)               # the neck down to the lake
    tube(b, [(16, 62), (22, 74), (40, 82), (48, 84)], 2.8, 3.2, ph=2.0)     # the west lobe's own way down
    chamber(b, LAKE[0], LAKE[1], 15, 5, 305, squash=0.75)
    # islands of rock standing in the flat, a spur in the east lobe
    rock(zone, [(48, 34), (52, 30), (56, 32)], 2.2, 401)
    rock(zone, [(66, 46), (70, 50), (74, 48)], 2.0, 402)
    rock(zone, [(56, 52), (58, 54)], 1.6, 403)
    rock(zone, [(100, 24), (104, 28)], 1.6, 404)
    # brine lying shallow along the flat's low edge, in the west lobe, and the deep lake at the bottom
    shallows = [(50, 52, 9.0, 3.4, 0.4), (72, 54, 7.0, 3.0, 0.4), (16, 58, 4.0, 3.0, 0.4)]
    lake = [(LAKE[0] + 2, LAKE[1] + 3, 8.0, 4.5, 0.6)]
    POOLS[name][:] = shallows + lake
    _apply_pools(zone, shallows, shallow_only=True)          # wade the brine on the flat
    _apply_pools(zone, lake, shallow_only=False)             # but not the lake
    _place(zone, L, name, [(LAKE[0] - 9, LAKE[1] - 3, "The Brine Mourner"),
                           (EAST_L[0] + 2, EAST_L[1] + 2, "Old Greyshell")],
           [(WEST_L[0] - 4, WEST_L[1] - 6), (ENTRY_S[0] - 6, ENTRY_S[1]), (LAKE[0] + 12, LAKE[1] - 2)],
           {"The Way Down": (10, 2, 30, 26), "The Salt Flat": (32, 20, 54, 42), "The West Lobe": (4, 38, 26, 28),
            "The East Lobe": (84, 16, 28, 28), "The Brine Lake": (44, 70, 38, 28)})
    return zone, L


def dress_sink(zone, L):
    P = _snapped(zone, L)
    P("fz_crystal_pillar", ENTRY_S[0] + 6, ENTRY_S[1] - 3, 4, solid="core")
    P("ds_salt_pinnacles", FLAT[0] - 16, FLAT[1] - 6, 5, where=DS, solid="core")
    P("ds_salt_pinnacles", FLAT[0] + 16, FLAT[1] - 8, 5, where=DS, solid="core")
    P("fz_crystal_pillar", FLAT[0] + 4, FLAT[1] - 12, 4, solid="core")
    P("ds_salt_pinnacles", FLAT[0] - 4, FLAT[1] + 2, 4, where=DS, solid="core")
    # the west lobe: someone's been cutting blocks out of the salt
    P("rf_supply_crates", WEST_L[0] + 2, WEST_L[1] - 4, 3, solid="core")
    P("ds_salt_pinnacles", WEST_L[0] - 5, WEST_L[1] + 2, 4, where=DS, solid="core")
    # the east lobe: Greyshell's bones
    P("den_leg_bones", EAST_L[0] - 4, EAST_L[1] + 6, 2, solid="core")
    # the lake: the mourner's cairn, pinnacles round the shore
    P("ds_spirit_cairn", LAKE[0] - 4, LAKE[1] - 8, 4, where=DS, solid="core")
    P("ds_salt_pinnacles", LAKE[0] + 13, LAKE[1] + 4, 5, where=DS, solid="core")
    P("ds_salt_pinnacles", LAKE[0] - 13, LAKE[1] + 5, 5, where=DS, solid="core")
    return zone, L


# ============================================================================================ THE HOLLOW OF MASKS
BROW = (56, 14)
RING = (56, 46)
EYE_L, EYE_R = (18, 40), (94, 44)
MOUTH = (56, 84)


def build_masks():
    name = MASKS
    zone, L = _new(name)
    b = L.b
    tube(b, [PORTALS[name][0], (56, 6)], 3.8, 4.2, ph=0.2)
    chamber(b, BROW[0], BROW[1], 14, 5, 501, squash=0.55)                    # the brow gallery, wide and low
    tube(b, [(50, 20), (48, 28)], 3.2, 3.4, ph=0.7)
    tube(b, [(62, 20), (66, 28)], 3.0, 3.0, ph=0.9)
    chamber(b, RING[0], RING[1], 24, 7, 502, squash=0.85)                    # the chamber round the rock
    chamber(b, EYE_L[0], EYE_L[1], 10, 4, 503)
    tube(b, [(34, 44), (26, 42)], 3.0, 3.0, ph=1.4)
    chamber(b, EYE_R[0], EYE_R[1], 10, 4, 504)
    tube(b, [(78, 48), (86, 46)], 3.0, 3.0, ph=1.7)
    tube(b, [(52, 64), (54, 70), (56, 74)], 3.2, 3.6, ph=2.0)                # the neck down
    chamber(b, MOUTH[0], MOUTH[1], 20, 6, 505, squash=0.5)                   # the mask hall, long and low
    # the mass of rock in the middle of the big chamber: the floor runs right round it
    rock(zone, [(48, 44), (54, 40), (62, 44), (60, 50), (52, 50)], 4.2, 601)
    rock(zone, [(50, 46), (58, 46)], 4.0, 605)                               # solid all through
    # fingers between the mask racks, and one in the brow
    rock(zone, [(42, 86), (46, 82)], 1.6, 602)
    rock(zone, [(70, 86), (66, 82)], 1.6, 603)
    rock(zone, [(44, 12), (46, 16)], 1.4, 604)
    pools = [(EYE_L[0] - 2, EYE_L[1] + 2, 5.0, 3.5, 0.4), (EYE_R[0] + 2, EYE_R[1] + 2, 5.0, 3.5, 0.4)]
    POOLS[name][:] = pools
    _apply_pools(zone, pools, shallow_only=True)
    _place(zone, L, name, [(MOUTH[0], MOUTH[1] + 1, "Masklord Xal'thoren"),
                           (EYE_L[0] + 5, EYE_L[1] - 3, "Sister Zyrelle"),
                           (EYE_R[0] - 5, EYE_R[1] - 3, "Sister Qethra")],
           [(BROW[0] - 14, BROW[1]), (MOUTH[0] - 16, MOUTH[1] - 1), (MOUTH[0] + 16, MOUTH[1] - 1)],
           {"The Brow": (36, 4, 40, 20), "The Ring": (30, 24, 54, 42), "The Left Eye": (4, 28, 28, 26),
            "The Right Eye": (80, 32, 28, 26), "The Mouth": (32, 72, 50, 24)})
    return zone, L


def dress_masks(zone, L):
    P = _snapped(zone, L)
    P("bbc_fel_brazier", BROW[0] - 8, BROW[1] + 3, 4, solid="core")
    P("bbc_fel_brazier", BROW[0] + 8, BROW[1] + 3, 4, solid="core")
    P("bbc_banner", BROW[0] + 14, BROW[1] - 1, 4, solid="core")
    # the ring round the rock: pylons and bonfires on the way round
    P("bbc_fel_pylon", RING[0] - 18, RING[1] + 2, 5, solid="core")
    P("bbc_fel_pylon", RING[0] + 18, RING[1] + 4, 5, solid="core")
    P("bbc_skull_pile", RING[0] - 4, RING[1] + 14, 2, solid="core")
    # the eyes: fel crystals in the pools
    P("vot_fel_crystals", EYE_L[0] - 6, EYE_L[1] - 5, 4, solid="core")
    P("vot_fel_crystals", EYE_R[0] + 6, EYE_R[1] - 5, 4, solid="core")
    P("fr_fel_mushrooms", EYE_L[0] + 4, EYE_L[1] + 6, 2, solid=False)
    P("fr_fel_mushrooms", EYE_R[0] - 4, EYE_R[1] + 6, 2, solid=False)
    # the mask hall: racks of masks, the summoning circle, the bonfire
    P("dw_mask_rack", MOUTH[0] - 20, MOUTH[1] - 3, 4, where=BLD, solid="core")
    P("dw_mask_rack", MOUTH[0] + 20, MOUTH[1] - 3, 4, where=BLD, solid="core")
    P("bbc_summon_circle", MOUTH[0], MOUTH[1] + 4, 4, solid=False)
    P("bbc_fel_bonfire", MOUTH[0] - 8, MOUTH[1] + 3, 2, solid="core")
    return zone, L


BUILD = {HOOF: (build_hoof, dress_hoof), SINK: (build_sink, dress_sink), MASKS: (build_masks, dress_masks)}


def build(name):
    zone, L = BUILD[name][0]()
    BUILD[name][1](zone, L)
    L.finish(list(PORTALS[name]) + list(BOSSES[name].values()) + CHESTS[name])
    return zone, L


def generate(name):
    zone, _L = build(name)
    register_baked(zone, BAKED[name])
    return zone


def build_hoof_baked():
    return build(HOOF)


def build_sink_baked():
    return build(SINK)


def build_masks_baked():
    return build(MASKS)


if __name__ == "__main__":
    for n in CAVES:
        z, L = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", BOSSES[n], "| skipped", L.skipped)
