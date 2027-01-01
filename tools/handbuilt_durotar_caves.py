"""
Hand-built layout for the Sunken Grotto of the Deep (110x95): a naga sea cave under Durotar's coast, portal (55, 92), three bosses. Durotar's other
five caves were rebuilt on the cave kit (tools/handbuilt_first_caves.py, 23 Dec 2026).

Prop rule (Kyle): less is more; props must be logical for the room; a few centrepieces. Every prop goes through CaveLayout.prop.
"""
import os

from world.tilemap import Tilemap
from tools.handbuilt_vot_caves import (CaveLayout, DP, _apply_pools,  # noqa: F401
                                       register_baked, pool_fields)

TK = "assets/tiles/tiragarde_keep/props/"
SR = "assets/tiles/skull_rock/props/"
BAKED = "assets/tiles/durotar_caves/{}/baked"


def _cave(name, w, h, desc, portal):
    zone = Tilemap(name, w, h, desc)
    zone.is_cave = True
    zone.region = "Durotar"
    zone.fixed_spawns = False
    return zone, CaveLayout(zone, portal)


def _finish(L, zone, portal, bosses, chests, extra_targets=()):
    """Mark portal / bosses / chests, pin bosses, run flood-fill QA."""
    L.mark("portal", *portal)
    for (x, y, _) in bosses:
        L.mark("boss_marker", x, y)
    for c in chests:
        L.mark("chest", *c)
    zone.boss_position = (bosses[0][0], bosses[0][1])
    zone.boss_positions = [(x, y, n) for (x, y, n) in bosses]


# ========================================================= SUNKEN GROTTO
SG_PORTAL = (55, 92)
SG_CRAB = (88, 50)
SG_PIRATE = (22, 50)
SG_GUARDIAN = (55, 10)
SG_CHESTS = [(44, 6), (96, 44), (13, 46), (14, 82), (96, 75)]
SG_POOLS = [(55, 70, 7.0, 3.4, 0.8), (88, 54, 5.0, 3.0, 1.4)]


#: Its trash, in packs (31 Dec 2026). It was built like a cave, so what you met was rolled as you walked; it's a dungeon, and a friend of Kyle's noticed.
#: Crabs and naga by the door, the crew round the wreck, crabs round Ironshell, and the shrine's own guard.
CRAB, MYR, SIREN, CORAL, BUC, DECK = "Saltcrust Crab", "Naga Myrmidon", "Naga Siren", "Naga Coralspeaker", "Drowned Buccaneer", "Drowned Deckhand"
SG_PACKS = [
    (8, [(55, 78, CRAB), (52, 80, CRAB), (58, 80, CRAB)]),
    (8, [(45, 69, MYR), (42, 71, SIREN), (48, 71, CRAB)]),
    (8, [(66, 69, MYR), (63, 71, SIREN), (69, 71, MYR)]),
    (9, [(31, 60, BUC), (28, 62, DECK), (34, 62, BUC)]),
    (9, [(80, 60, CRAB), (77, 62, CRAB), (83, 62, SIREN)]),
    (9, [(19, 77, SIREN), (16, 79, CORAL), (22, 79, MYR)]),
    (9, [(82, 73, CRAB), (79, 75, CRAB), (85, 75, CORAL)]),
    (9, [(33, 49, BUC), (30, 51, DECK), (36, 51, BUC)]),
    (10, [(99, 53, CRAB), (96, 55, CRAB), (102, 55, CRAB), (99, 57, CRAB)]),
    (10, [(18, 58, DECK), (15, 60, BUC), (21, 60, DECK)]),
    (10, [(33, 34, MYR), (30, 36, SIREN), (36, 36, MYR)]),
    (10, [(83, 36, MYR), (80, 38, CORAL), (86, 38, SIREN)]),
    (11, [(46, 24, MYR), (43, 26, CORAL), (49, 26, SIREN), (46, 28, MYR)]),
    (11, [(64, 24, SIREN), (61, 26, MYR), (67, 26, SIREN)]),
    (11, [(43, 7, CORAL), (40, 9, MYR), (46, 9, MYR)]),
    (11, [(67, 7, SIREN), (64, 9, MYR), (70, 9, CORAL)]),
]


def build_grotto():
    zone, L = _cave("Sunken Grotto of the Deep", 110, 95,
                    "A drowned sea-cave beneath Durotar's northeast coast, claimed by naga.", SG_PORTAL)
    b = L.b
    b.lobes([(55, 89, 11, 4), (46, 87, 4, 3), (64, 87, 4, 3)])                      # Tideway Mouth
    b.corridor([(55, 86), (55, 77)], width=4)
    b.lobes([(55, 70, 18, 8), (41, 68, 5, 4), (69, 68, 5, 4)])                      # The Flooded Hall
    b.corridor([(40, 66), (32, 62), (27, 58)], width=3)                             # to the cove
    b.lobes([(25, 50, 14, 9), (14, 46, 4, 4), (18, 57, 5, 3)])                      # Shipwreck Cove
    b.corridor([(70, 66), (78, 62), (83, 58)], width=3)                             # to the crab den
    b.lobes([(88, 50, 13, 10), (97, 45, 4, 4), (95, 57, 4, 3)])                     # The Crab Den
    b.corridor([(42, 72), (34, 75), (27, 77)], width=3)                             # to the pearl grotto
    b.lobes([(19, 79, 9, 6), (12, 75, 3, 3)])                                       # The Pearl Grotto
    b.corridor([(18, 73), (20, 66), (22, 59)], width=2)                             # pearl -> cove (loop)
    b.corridor([(68, 72), (76, 74), (82, 75)], width=3)                             # to the kelp garden
    b.lobes([(92, 76, 10, 6), (98, 71, 3, 3)])                                      # The Kelp Garden
    b.corridor([(94, 69), (95, 64), (95, 59)], width=2)                             # kelp -> den (loop)
    _apply_pools(zone, SG_POOLS, shallow_only=True)
    b.corridor([(26, 41), (30, 35), (40, 29), (46, 26)], width=3)                   # cove -> shrine
    b.corridor([(88, 40), (82, 34), (70, 29), (64, 26)], width=3)                   # den -> shrine
    b.rect(40, 19, 70, 30, chamfer=3)                                               # The Naga Shrine
    b.corridor([(55, 22), (55, 10)], width=4)                                       # throne approach
    b.rect(38, 3, 72, 12, chamfer=2)                                                # The Tidelord's Throne

    for n, x, y, w, h in [("The Tideway Mouth", 42, 84, 28, 10), ("The Flooded Hall", 34, 60, 42, 20),
                          ("Shipwreck Cove", 8, 40, 34, 22), ("The Crab Den", 74, 38, 34, 26),
                          ("The Pearl Grotto", 6, 70, 28, 14), ("The Kelp Garden", 80, 68, 28, 14),
                          ("The Naga Shrine", 38, 17, 36, 15), ("The Tidelord's Throne", 36, 2, 38, 12)]:
        zone.add_subzone(n, x, y, w, h)
    zone.add_subzone("Sunken Grotto of the Deep", 0, 0, zone.width, zone.height)

    _finish(L, zone, SG_PORTAL,
            [(SG_CRAB[0], SG_CRAB[1], "Old Ironshell"), (SG_PIRATE[0], SG_PIRATE[1], "Captain Silas Blackwake"),
             (SG_GUARDIAN[0], SG_GUARDIAN[1], "Ves'thalla the Shrinekeeper")], SG_CHESTS)

    p = L.prop
    # mouth: the tide-washed entrance, a drowned anchor
    p("grotto_anchor", 47, 90, 4)
    p("grotto_glow_coral", 63, 89, 3)
    # flooded hall: the serpent that died here is the centrepiece; pillars frame the pool
    p("grotto_serpent_skeleton", 55, 76, 5, avoid=1)
    p("grotto_barnacle_pillar", 46, 66, 5, solid="core")
    p("grotto_barnacle_pillar", 64, 66, 5, solid="core")
    p("grotto_tide_pool", 41, 71, 3)
    p("grotto_glow_coral", 69, 72, 3)
    # shipwreck cove: the pirate captain's wreck
    p("grotto_ship_bow", 17, 49, 8, solid="core")
    p("grotto_ship_cannon", 28, 45, 3)
    p("grotto_ship_wheel", 31, 53, 3)
    p("grotto_barrel_stack", 23, 56, 3)
    p("grotto_pirate_skeletons", 20, 53, 3)
    p("grotto_fishing_net", 30, 49, 3)
    # crab den: nests, molts, a giant clam in the shallows
    p("grotto_crab_nest", 82, 45, 4, solid="core")
    p("grotto_crab_nest", 95, 52, 4, solid="core")
    p("grotto_crab_molt", 80, 55, 3)
    p("grotto_giant_clam", 90, 58, 3)
    p("grotto_barnacle_pillar", 79, 48, 4, solid="core")
    # pearl grotto: glow coral and clams
    p("grotto_giant_clam", 18, 78, 3)
    p("grotto_glow_coral", 13, 76, 3)
    p("glow_coral_cluster", 23, 82, 3)
    p("grotto_shell_altar", 20, 74, 3, solid="core")
    # kelp garden
    p("grotto_kelp_stalks", 92, 74, 4)
    p("grotto_kelp_stalks", 98, 78, 4)
    p("grotto_kelp_stalks", 87, 79, 4)
    p("grotto_glow_coral", 96, 72, 3)
    # naga shrine: columns, rune stones, statues
    p("grotto_naga_column", 44, 24, 5, solid="core")
    p("grotto_naga_column", 66, 24, 5, solid="core")
    p("grotto_naga_rune_stone", 55, 28, 4, solid="core", avoid=1)
    p("grotto_blue_brazier", 49, 22, 4, solid="core")
    p("grotto_blue_brazier", 61, 22, 4, solid="core")
    p("grotto_naga_priestess_statue", 42, 29, 5, solid="core")
    p("grotto_naga_warrior_statue", 68, 29, 5, solid="core")
    # throne hall
    p("grotto_naga_throne", 55, 6, 6, solid="core", avoid=2)
    p("naga_statue", 41, 9, 5, solid="core")
    p("naga_statue", 69, 9, 5, solid="core")
    p("grotto_shell_altar", 48, 8, 3, solid="core")
    p("grotto_shell_altar", 62, 8, 3, solid="core")

    L.finish([SG_PORTAL, SG_CRAB, SG_PIRATE, SG_GUARDIAN] + SG_CHESTS)
    return zone, L


# ======================================================== generate_* wrappers
def _gen(build, slug, packs=()):
    zone, _ = build()
    register_baked(zone, BAKED.format(slug))
    if packs:
        from tools.cave_kit import nearest_floor
        from world.dungeon_packs import attach_packs
        zone.fixed_spawns = True
        attach_packs(zone, [[(*nearest_floor(zone, x, y), who, lvl) for (x, y, who) in spots] for lvl, spots in packs],
                     avoid=[SG_PORTAL] + [tuple(b[:2]) for b in zone.boss_positions])
    return zone


def generate_sunken_grotto_of_the_deep():
    return _gen(build_grotto, "grotto", SG_PACKS)


def ascii_preview(zone, step=2):
    rows = []
    for y in range(0, zone.height, step):
        r = ""
        for x in range(0, zone.width, step):
            if zone.interaction_layer[y][x] == "portal":
                r += "P"
            elif zone.interaction_layer[y][x] == "boss_marker":
                r += "B"
            elif zone.interaction_layer[y][x] == "chest":
                r += "c"
            elif zone.base_layer[y][x] == "lava":
                r += "~"
            elif zone.base_layer[y][x] in ("shallow_water", "deep_water"):
                r += "w"
            elif zone.is_walkable(x, y):
                r += "."
            else:
                r += "#"
        rows.append(r)
    return "\n".join(rows)
