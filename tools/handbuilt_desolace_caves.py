"""
Hand-built Desolace caves (claude/desolace_brief.md: "Three, one per map, each its own shape and people"). Caves, not dungeons:
three bosses or two pinned by the map, trash rolled from the cave's own table (zone.fixed_spawns = False). Thunder Axe Fortress and
Maraudon are their own modules, and borrow `chamber` and `rock` from here. Kyle, 20 Dec 2026: "No spirals or half spirals", "Try
some more creative builds". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  HOOFROCK HOLLOW     under the Kolkar's camp in Desolace North (36,30), 32-34. Halls big enough to gallop in, climbing north: the way
                      in, the war fire, the pens off to the west, the windcaller's spring to the east, and the khan's hall at the
                      top. What you remember: there's a racetrack round the war fire, with a finishing post, and it's worn a foot deep.
  THE SALT SINK       under the Saltglass in Desolace Middle (162,150), 35-37. A great flat of salt standing on pillars, a lobe off each
                      side, and two ways down to a deep brine lake. What you remember: the wet salt down by the lake is a mirror, and what it
                      shows you is a sky. The Mourner's graveyard stands in the middle of it, with the next stones stacked and ready.
  THE HOLLOW OF MASKS under the Coven's rim in Desolace South (150,84), 38-40. A face, near enough: the brow, two flooded eyes with a
                      sister in each, a nose of rock, and the mouth, with racks of masks for teeth. What you remember: the last
                      rack's empty, there's a mirror stood next to it, and it's hung at your height.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room
from tools.handbuilt_echo_caves import cavern

HOOF, SINK, MASKS = "Hoofrock Hollow", "The Salt Sink", "The Hollow of Masks"
CAVES = (HOOF, SINK, MASKS)
SLUG = {HOOF: "hoofrock_hollow", SINK: "salt_sink", MASKS: "hollow_of_masks"}
BAKED = {n: f"assets/tiles/desolace/baked_{SLUG[n]}" for n in CAVES}
PARENT = {HOOF: "Desolace North", SINK: "Desolace Middle", MASKS: "Desolace South"}
DS = "desolace/ground/ds_"


# ============================================================================================ organic pieces, for Maraudon and the rest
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


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_KOLKAR = [("ds_magram_stakes", 4), ("vot_hide_rack", 3), ("ds_jars_baskets", 3), ("ds_kodo_spine", 4), ("den_stalagmite_pair", 4), ("ds_magram_banner", 4), ("vot_beast_ribcage", 4)]
#: the finishing straight, and the drums that keep the time
P_HOOF = _plan(
    HOOF, 1051, size=(150, 144), door=(44, 143), start=(44, 139),
    desc="The Kolkar's den under their camp, and every hall in it is wide enough to turn a charge round in. You can feel the drums through the "
         "floor. There's a track worn into the rock round the big fire, and there are bones on the bends.",
    rooms={
        "The Way In": room(lobes((44, 124, 22, 14)), "ground"),
        "The War Fire": room(lobes((72, 80, 36, 25)), "track", edge=[]),
        "_infield": room(lobes((72, 80, 23, 14)), "ground", edge=[]),
        "The Pens": room(rect(8, 50, 34, 96, 3), "pen", edge=[]),
        "The Windcaller's Spring": room(lobes((124, 64, 19, 17)), "spring", edge=[("vot_reeds", 3), ("ds_desert_spring", 3), ("vot_spring_boulder", 3), ("ds_desert_gold", 2)]),
        "The Khan's Hall": room(lobes((78, 24, 34, 17)), "hall", "wall_hall", []),
    },
    links=[([(48, 118), (58, 98)], 14, "ground"), ([(30, 76), (42, 78)], 11, "ground"), ([(104, 76), (114, 70)], 11, "ground"), ([(72, 60), (76, 34)], 15, "trail"),
           ([(122, 52), (106, 32)], 10, "trail"), ([(34, 116), (22, 92)], 10, "ground"), ([(24, 54), (32, 38), (52, 28)], 10, "trail")],
    floors={"ground": (DS + "hoof_trampled", .82), "track": (DS + "hoof_trail", .92), "trail": (DS + "hoof_trail", .82), "pen": (DS + "dead_grass", .74), "spring": (DS + "spring_mud", .84), "hall": (DS + "grey_pebbles", .80)},
    walls={"wall": (DS + "grey_cliff", .62), "wall_hall": (DS + "ridge_stone", .58)},
    rocks=[(8, 65, 20, 66), (8, 80, 20, 81)],
    pools=[(128, 66, 9, 6.5, 0)], water=(DS + "spring_water", .92, DS + "spring_water", .66), glows=[("pool", (150, 210, 210), 2.0, .22)],
    bosses=[(78, 24, "Khan Ozhar"), (22, 73, "Gnashmaw"), (118, 58, "Windcaller Teshra")], final="Khan Ozhar", chests=[(14, 56), (50, 24), (60, 128)],
    edge=_KOLKAR, bits=[("den_leg_bones", 1), ("den_rock_rubble", 1)],
    dressing=[
        # the infield: the fire, and the drums that keep the time
        ("fe_ogre_bonfire", 72, 79, 6, "core"), *[("ds_gelkis_drum", x, y, 4, "core") for x, y in ((60, 74), (84, 74), (60, 86), (84, 86))],
        ("rf_skull_spears", 66, 71, 3, "core"), ("rf_skull_spears", 78, 71, 3, "core"),
        # the finishing post, and whoever didn't take the bend
        ("ds_magram_banner", 68, 92, 5, "core"), ("ds_magram_banner", 76, 92, 5, "core"), ("den_leg_bones", 44, 70, 2, False), ("den_leg_bones", 101, 90, 2, False), ("vot_broken_cart", 97, 66, 3, "core"),
        # the pens
        ("di_cage", 12, 60, 4, "core"), ("di_cage", 18, 60, 4, "core"), ("rf_shackle_frame", 12, 72, 4, "core"), ("den_leg_bones", 16, 76, 2, False), ("di_cage", 12, 88, 4, "core"),
        ("ds_water_trough", 29, 90, 3, "core"), ("ds_kodo_ribcage", 28, 58, 4, "core"), ("vot_hide_rack", 20, 92, 3, "core"),
        # the spring
        ("ds_gelkis_totem", 124, 50, 6, "core"), ("ds_spirit_cairn", 137, 58, 4, "core"), ("ds_spirit_cairn", 114, 74, 4, "core"), ("ds_earthmother_shrine", 134, 76, 4, "core"),
        # the khan's hall
        ("ds_horn_ring", 78, 13, 6, "core"), ("ds_magram_trophies", 64, 14, 5, "core"), ("ds_magram_trophies", 93, 14, 5, "core"), ("ds_gelkis_stones", 54, 20, 5, "core"), ("ds_gelkis_stones", 103, 20, 5, "core"),
        ("fe_ogre_bonfire", 62, 32, 4, "core"), ("fe_ogre_bonfire", 94, 32, 4, "core"), ("ds_kodo_skull_giant", 88, 35, 4, "core"),
    ])

_SALT = [("ds_salt_pinnacles", 5), ("den_stalagmite_pair", 4), ("ds_salt_pinnacles", 3), ("den_rock_rubble", 2)]
#: her graveyard: rows of stones cut out of salt, facing the lake
_stones = [("dh_memorial_stone", x, y, 3, "core") for y in (104, 111, 118) for x in (28, 35, 42)]
P_SINK = _plan(
    SINK, 1053, size=(152, 140), door=(76, 139), start=(76, 135),
    desc="A sinkhole that opened in the salt when the graft came through. It's white all the way down, and very quiet. The salt by the lake "
         "is wet enough to see yourself in, and there's a sky in it, clouds and all. There isn't one over your head.",
    rooms={
        "The Way Down": room(lobes((76, 122, 20, 11)), "crust"),
        "The Salt Flat": room(lobes((76, 82, 42, 24)), "crust", edge=[]),
        "The West Lobe": room(rect(18, 96, 50, 124, 3), "mud", edge=[]),
        "The East Lobe": room(lobes((126, 104, 18, 17)), "crust"),
        "The Brine Lake": room(lobes((76, 30, 42, 21)), "mud", "wall_deep", []),
    },
    links=[([(76, 114), (76, 98)], 14, "crust"), ([(48, 90), (40, 102)], 11, "mud"), ([(60, 124), (46, 118)], 8, "mud"), ([(106, 88), (118, 98)], 11, "crust"), ([(94, 122), (112, 112)], 8, "crust"),
           ([(54, 66), (50, 44)], 12, "mud"), ([(98, 66), (102, 44)], 12, "mud")],
    floors={"crust": (DS + "borax_crust", .78), "mud": (DS + "mirror_flat", .70)},
    walls={"wall": (DS + "salt_cliff", .74), "wall_deep": (DS + "salt_cliff", .56)},
    pools=[(76, 24, 24, 9, 0), (60, 78, 8, 4, 0), (94, 88, 9, 4, 0), (130, 108, 6, 4.4, 0)], water=(DS + "mirror_pools", .90, DS + "spring_water", .58), glows=[("pool", (190, 225, 240), 2.6, .28)],
    bosses=[(76, 41, "The Brine Mourner"), (124, 102, "Old Greyshell")], final="The Brine Mourner", chests=[(24, 100), (40, 32), (138, 100)],
    edge=_SALT, bits=[("den_rock_rubble", 1)],
    dressing=_stones + [
        # the next ones
        ("dw_salt_barrel", 22, 119, 2, "core"), ("dw_salt_barrel", 22, 114, 2, "core"), ("dw_salt_barrel", 46, 120, 2, "core"), ("ds_salt_pinnacles", 22, 106, 4, "core"),
        # the flat's pillars, in no sort of order
        *[("ds_salt_pinnacles", x, y, h, "core") for x, y, h in ((48, 74, 7), (66, 66, 5), (80, 74, 7), (100, 72, 6), (74, 92, 5), (52, 90, 4), (108, 84, 5), (88, 64, 4))],
        ("ds_kodo_ribcage", 66, 86, 4, "core"), ("vot_broken_cart", 112, 78, 3, "core"),
        # old Greyshell's
        ("grotto_crab_nest", 116, 114, 3, "core"), ("den_leg_bones", 134, 94, 2, False), ("ds_kodo_spine", 120, 92, 4, "core"),
        # the shore
        *[("ds_spirit_cairn", x, y, 4, "core") for x, y in ((44, 36), (62, 44), (91, 44), (108, 36))], *[("ds_salt_pinnacles", x, y, 5, "core") for x, y in ((42, 22), (111, 22), (58, 14), (95, 14))],
        ("dh_bench", 76, 46, 3, "core"), ("ps_bog_lantern_post", 71, 46, 4, "core"),
    ])

_HOLLOW = [("bbc_obsidian_spikes", 4), ("bbc_skull_pile", 2), ("vot_fel_crystals", 4), ("ashx_skull_fence", 3), ("az_satyr_totem", 5), ("den_stalagmite_pair", 4)]
#: the teeth: every rack's full but the last
_teeth = [("dw_mask_rack", x, y, 4, "core") for y in (108, 121) for x in (44, 54, 64, 84, 94, 104)]
P_MASKS = _plan(
    MASKS, 1057, size=(148, 134), door=(74, 0), start=(74, 5),
    desc="The satyrs carved their hollow in the shape of the face they pray to. Its eyes are full of fel, and its mouth is where they hang the "
         "masks. All of the masks are looking at the way in.",
    rooms={
        "The Brow": room(lobes((74, 17, 40, 11)), "stone"),
        "The Left Eye": room(lobes((30, 56, 21, 16)), "salt", edge=[]),
        "The Right Eye": room(lobes((118, 56, 21, 16)), "salt", edge=[]),
        "The Ring": room(lobes((74, 58, 21, 28)), "stone", edge=[]),
        "The Mouth": room(lobes((74, 113, 48, 16)), "mouth", "wall_mouth", []),
    },
    links=[([(50, 22), (36, 46)], 11, "stone"), ([(98, 22), (112, 46)], 11, "stone"), ([(74, 24), (74, 36)], 13, "stone"), ([(48, 58), (56, 58)], 9, "stone"), ([(92, 58), (100, 58)], 9, "stone"),
           ([(34, 68), (40, 86), (48, 104)], 10, "stone"), ([(114, 68), (108, 86), (100, 104)], 10, "stone"), ([(74, 82), (74, 102)], 13, "mouth")],
    floors={"stone": (DS + "fel_basin", .78), "salt": (DS + "fel_salt", .56), "mouth": (DS + "fel_salt", .48)},
    walls={"wall": (DS + "grey_cliff", .52), "wall_mouth": (DS + "ridge_stone", .48)},
    rocks=[(70, 46, 78, 68), (68, 60, 80, 70)],
    pools=[(26, 57, 9, 7, 0), (122, 57, 9, 7, 0)], water=(DS + "fel_salt", 1.0, "deadwind/ground/dw_toxic_water", 1.0), glows=[("pool", (150, 240, 70), 3.0, .24)],
    bosses=[(74, 116, "Masklord Xal'thoren"), (38, 58, "Sister Zyrelle"), (110, 58, "Sister Qethra")], final="Masklord Xal'thoren", chests=[(38, 18), (32, 114), (112, 18)],
    edge=_HOLLOW, bits=[("den_leg_bones", 1), ("den_rock_rubble", 1)],
    dressing=_teeth + [
        ("vz_water_mirror", 114, 112, 4, "core"), ("bbc_candelabra", 118, 114, 3, "core"), ("bbc_summon_circle", 74, 122, 6, False), ("bbc_idol", 74, 104, 5, "core"),
        ("bbc_fel_bonfire", 34, 108, 3, "core"), ("bbc_fel_bonfire", 114, 120, 3, "core"),
        *[("bbc_fel_brazier", x, y, 4, "core") for x, y in ((60, 12), (88, 12), (58, 46), (90, 46), (58, 72), (90, 72))],
        ("bbc_fel_pylon", 66, 82, 5, "core"), ("bbc_fel_pylon", 83, 82, 5, "core"),
        ("vz_water_mirror", 44, 48, 4, "core"), ("vz_water_mirror", 105, 48, 4, "core"), ("vot_fel_crystals", 16, 48, 5, "core"), ("vot_fel_crystals", 132, 48, 5, "core"),
        ("dw_mask_rack", 26, 45, 3, "core"), ("dw_mask_rack", 122, 45, 3, "core"), ("ashx_satyr_tent", 22, 68, 5, "core"), ("ashx_satyr_tent", 127, 68, 5, "core"),
    ])

KIT = CaveKit("desolace", {HOOF: P_HOOF, SINK: P_SINK, MASKS: P_MASKS})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
PORTALS = {n: [d] for n, d in PORTAL.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
