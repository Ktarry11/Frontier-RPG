"""
Hand-built VORGRUN HALL: THE FROZEN DEEP, levels 37-39: the Stonefallen's dungeon, second wing (project doc
claude/caelora_24_48_brief.md). One map, five bosses.

Kyle, 15 Dec 2026: Vorgrun Hall in "Two wings", the upper hall and "the frozen deep below it (the bound titan)", the
titan a "Chained giant of ice": Hrimthal, the Bound Winter. This is the prison the Kharad built for him under their
hall. Its own door on Vorgrun, where the Breath pours out of the rock.

AN X IN A RING, a shape the route hasn't had:
    The Breath's Throat ... the north: the way down from Vorgrun, where the cold comes up
    The Thaw-less Round ... a raw ice tunnel looping right round the prison, the Breath's own work
    four corner hollows on the round, and from each one a straight Kharad chain-hall running in on the diagonal to the
    chain-post where one of the great chains is anchored, each held by one of the titan's warders:
        1 Skaldi the Unthawed       north-east: the chain-priest who tried to sing the chains shut, frozen into them
        2 Fenrok                    north-west: the titan's hound, two heads of glacier and blizzard
        3 The Shiver-Wyrm           south-east: an ice drake coiled round its chain-post
        4 Ulvgrim the First Thrall  south-west: the titan's first servant, and his chain-hall runs on into the Binding
    The Binding ........... the middle: the octagon where the four chains meet, and the titan in them
        5 Hrimthal, the Bound Winter
    then the fast exit, one way, from the Binding's south side back out to Vorgrun

The round loops, so the warders can be taken in any order; only the south-west hall runs on into the Binding.

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "That's why I don't like tight
spirals"): the same plan on tools/cave_kit.py, with a round you can turn about in. What you remember: the four chains. Every link's as big as a
table, and they run across the floor from the posts and straight through the rock to him.

HARD CONTRACTS (world/portal_manager.py)
  DOOR (75,1) <-> the Stonefallen (VORGRUN_DEEP_DOOR in tools/handbuilt_caelora_stonefallen.py)
  FAST_EXIT (75,89) -> the Stonefallen: a portal on the Binding's south side, past Hrimthal
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room

NAME, REGION = "Vorgrun Hall: The Frozen Deep", "The Stonefallen"
BAKED = "assets/tiles/sky/baked_vorgrun_deep"
FAST_EXIT = (75, 91)
UD, SK, CL = "underdark/materials/ud_", "sky/ground/", "cold_lands/ground/"
C, ROUND_R = (75, 78), 60
#: the four corners (degrees, screen space), their warders, and the chain-post each hall runs to
CORNERS = {"north-east": -45, "north-west": -135, "south-east": 45, "south-west": 135}


def _pt(r, deg):
    a = math.radians(deg)
    return (int(round(C[0] + r * math.cos(a))), int(round(C[1] + r * math.sin(a))))


POSTS = {k: _pt(33, d) for k, d in CORNERS.items()}
HOLLOWS = {k: _pt(61, d) for k, d in CORNERS.items()}
_RAW = [("ashx_ice_stalagmites", 5), ("ps_glacier_seracs", 5), ("ud_ice_stalagmites", 4), ("ashx_frozen_warrior", 3)]
#: the chains: flat link, edge-on link, flat link, from the hollow right in to him
_chains = [("vg_link_%s_%s" % ("flat" if i % 2 else "edge", "r" if k in ("north-east", "south-west") else "l"), *_pt(r, d), 5, "wall") for k, d in CORNERS.items() for i, r in enumerate(range(11, 60, 4))]
_ring = [_pt(ROUND_R + 2.5 * math.sin(i * 1.7), i * 15 - 90) for i in range(25)]
PLAN = dict(
    region=REGION, slug="vorgrun_deep", baked=BAKED, seed=772, size=(150, 150), door=(75, 1), start=(75, 6), more_doors=[FAST_EXIT],
    desc="The titan's prison under Vorgrun: a raw ice tunnel looping round it, four straight chain-halls running in on the diagonal to the posts where the great chains are "
         "anchored, and the Binding in the middle, where the four chains meet.",
    rooms={"The Breath's Throat": room(lobes((75, 15, 13, 10)), "ice", edge=_RAW), **{f"The {k.title()} Hollow": room(lobes((*HOLLOWS[k], 13, 11)), "ice", edge=_RAW) for k in CORNERS},
           **{f"The {k.title()} Chain-Hall": room(rect(POSTS[k][0] - 9, POSTS[k][1] - 8, POSTS[k][0] + 9, POSTS[k][1] + 8, 2), "halls", "stone_w", edge=[]) for k in CORNERS},
           "The Binding": room(lobes((75, 78, 14, 13)), "binding", "stone_w", edge=[])},
    links=[(_ring, 9, "ice")] + [([HOLLOWS[k], POSTS[k]], 10, "halls") for k in CORNERS] + [([POSTS["south-west"], C], 10, "halls")],
    floors={"ice": (CL + "cl_glacier_ice", .80), "halls": (SK + "kh_frost_stone_clean", .70), "binding": (UD + "ice_cracked", .86)}, walls={"wall": (UD + "ice_wall", .60), "stone_w": (SK + "sk_ancient_wall", .42)},
    cfg=dict(ao=0.44, lip_col=(0.82, 0.94, 1.0), deep_dark=0.36),
    effects=dict(shade={"layer": "shade_cave_vignette", "strength": 0.5}, light={"layer": "light_crystal_cave", "strength": 0.26, "breathe": 0.24},
                 particles={"sprites": ["p_snowflake", "p_snow_soft"], "count": 6, "size": 0.34, "fall": 7, "wind": 6, "sway": 6, "spin": 20}),
    bosses=[(*POSTS["north-east"], "Skaldi the Unthawed"), (*POSTS["north-west"], "Fenrok"), (*POSTS["south-east"], "The Shiver-Wyrm"), (*POSTS["south-west"], "Ulvgrim the First Thrall"), (C[0], C[1], "Hrimthal, the Bound Winter")],
    heroic_bosses=[(75, 13, "The Titan's Breath")], final="Hrimthal, the Bound Winter", chests=[HOLLOWS["north-east"], HOLLOWS["south-west"], (84, 19)], bits=[("ps_snow_boulder", 1), ("den_rock_rubble", 1)],
    packs=[
        (37, [(73, 20, "Shard-Knight"), (78, 20, "Shard-Knight"), (75, 23, "Deep Stalker"), (71, 22, "Deep Stalker")]),
        (37, [(100, 22, "Shard-Knight"), (104, 24, "Rime Oracle"), (98, 26, "Deep Stalker"), (102, 20, "Deep Stalker")]),
        (37, [(50, 22, "Shard-Knight"), (46, 24, "Rime Oracle"), (52, 26, "Deep Stalker"), (48, 20, "Deep Stalker")]),
        (37, [(115, 33, "Shard-Knight"), (121, 33, "Shard-Knight"), (118, 38, "Rime Oracle"), (116, 37, "Deep Stalker"), (120, 37, "Deep Stalker")]),
        (37, [(29, 33, "Shard-Knight"), (35, 33, "Shard-Knight"), (32, 38, "Rime Oracle"), (30, 37, "Deep Stalker"), (34, 37, "Deep Stalker")]),
        (38, [(115, 119, "Shard-Knight"), (121, 119, "Shard-Knight"), (118, 124, "Rime Oracle"), (116, 123, "Deep Stalker"), (120, 123, "Deep Stalker")]),
        (38, [(29, 119, "Shard-Knight"), (35, 119, "Shard-Knight"), (32, 124, "Rime Oracle"), (30, 123, "Deep Stalker"), (34, 123, "Deep Stalker")]),
        (38, [(134, 70, "Rime Colossus"), (135, 76, "Shard-Knight"), (133, 82, "Rime Oracle"), (136, 86, "Deep Stalker")]),
        (38, [(16, 70, "Rime Colossus"), (15, 76, "Shard-Knight"), (17, 82, "Rime Oracle"), (14, 86, "Deep Stalker")]),
        (38, [(60, 136, "Rime Colossus"), (66, 138, "Shard-Knight"), (56, 134, "Rime Oracle"), (62, 132, "Deep Stalker")]),
        (38, [(90, 136, "Rime Colossus"), (84, 138, "Shard-Knight"), (94, 134, "Rime Oracle"), (88, 132, "Deep Stalker")]),
        (38, [(106, 45, "Shard-Knight"), (110, 45, "Rime Oracle"), (108, 43, "Shard-Knight"), (108, 47, "Rime Colossus")]),
        (38, [(40, 45, "Shard-Knight"), (44, 45, "Rime Oracle"), (42, 43, "Shard-Knight"), (42, 47, "Rime Colossus")]),
        (38, [(106, 111, "Shard-Knight"), (110, 111, "Rime Oracle"), (108, 109, "Shard-Knight"), (108, 113, "Rime Colossus")]),
        (39, [(40, 111, "Shard-Knight"), (44, 111, "Rime Oracle"), (42, 109, "Shard-Knight"), (42, 113, "Rime Colossus")]),
    ],
    dressing=_chains + [("kh_chain_anchor", x + dx, y - 3, 6, "core") for k, (x, y) in POSTS.items() for dx in ((6,) if "east" in k else (-6,))] + [("kh_lantern", x + dx, y + 6, 5, "core") for (x, y) in POSTS.values() for dx in (-7, 7)] + [
        ("kh_chained_stone", 16, 78, 6, "core"), ("kh_chained_stone", 134, 78, 6, "core"), ("ps_ice_boulder_frozen", 60, 137, 5, "core"), ("ps_ice_boulder_frozen", 92, 137, 5, "core"), ("ps_frozen_waterfall", 75, 134, 7, "core"), ("ps_frozen_waterfall", 66, 11, 6, "core"), ("ps_frozen_waterfall", 84, 11, 6, "core"),
        ("ashx_howling_standard", 26, 118, 5, "core"), ("bone_pile", 28, 32, 3, "core"), ("den_leg_bones", 40, 40, 2, False), ("vz_treasure_pile", 124, 126, 4, "core"),
    ])

KIT = CaveKit("vorgrun_deep", {NAME: PLAN})
DOOR, SKIPPED = PLAN["door"], KIT.E.SKIPPED
BOSSES = {}


def build():
    zone, b = KIT.build(NAME)
    BOSSES.clear()
    BOSSES.update({n: (x, y) for (x, y, n) in zone.boss_positions + zone.heroic_boss_positions})
    return zone, b


def generate():
    build()
    return KIT.generate(NAME)


def trash():
    """The packs as (x, y, creature, level), for the content builders."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLAN["packs"]]


def trash_names():
    return {m for p in trash() for (_x, _y, m, _l) in p}


if __name__ == "__main__":
    z = generate()
    print(z.name, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", SKIPPED)
