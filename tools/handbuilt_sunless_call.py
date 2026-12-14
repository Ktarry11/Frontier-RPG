"""
Hand-built THE SUNLESS CALL, the Tempest raid: four maps (tools/build_sunless_call.py, claude/raid_tier1_design.md).

Kyle, 13 Dec 2026: "First a boat, you fight off the chorus of nine as they try to sink the boat. then we arrive at the
edge of the whirlpool and clear trash then the boss....then we go under and fight trash, boss, trash, boss,
trash...incomplete god being summoned." And on the art: the boat reuses a ship deck already in the game, the edge uses
the sea's and Tempest Isle's props with the naga's new ritual pieces, and the deep uses the underwater zone's art with
the naga's temple and the Shadow's own props (sheet SCP1).

  THE BOAT (the way in)
    the Return Voyage's raider deck, the same hull and the same painting, hired out of Cinderwharf for the crossing.
    The Chorus of Nine rise round her. The bow ladder down to the rim only opens once the Chorus is dead
    (raids.json "doors"): until then the boat is still out on the water.
  THE RIM
    a crescent of reef, wreck and naga stone round the west side of the vortex, the drop into it always on your right.
    The landing at the south end, the naga camps along the arc, Tidewarden Ssarath on the Lip at the north end, where
    the way down goes over the edge.
  THE DESCENT (under the water, the coral's light)
    ledges down the inside wall of the vortex, switching back and forth, wreckage and drowned things on every one,
    and the Drowning Hand at the bottom ledge.
  THE FLOOR (under the water, the naga's: lit by their own fires)
    the seabed at the bottom: the approach, the naga's temple to their wrong god with High Tidecaller Ysandra at its
    altar, and their summoning chamber past it, with the way down to him at its far end.
  THE HUSH (under the water, his: nothing alive and nothing lit)
    Kyle, 13 Dec 2026: "One thing I'd strongly preserve is the change in atmosphere between the naga summoning chamber
    and Tethys's domain." So his is a map of its own, with a look of its own (world/underwater_effects "sunless"): no
    fish, no bubbles, the motes sinking, the only light a cold one round his black stone. The naga's work lies broken
    at the door, and past it there's nothing of theirs at all. Hushed Drowners and Crushed Wraiths, no naga. Shadow of
    Tethys stands in the Hush at the bottom, and the fast way out is past him.

HARD CONTRACTS (world/portal_manager.py)
  the Ashen Reach's north jetty <-> the boat's stern (94, 35)
  the boat's bow ladder (18, 35) <-> the Rim's landing (85, 126)
  the Rim's Lip (84, 4) <-> the Descent's top ledge (14, 4)
  the Descent's bottom (75, 146) <-> the Floor's arrival (80, 2)
  the Floor's far end (80, 128) <-> the Hush's arrival (75, 2)
  the Hush's way out past the Shadow (75, 128) -> the Ashen Reach's north jetty
"""
from collections import deque

from world.tilemap import Tilemap
from tools.dungeon_builder import Builder

BOAT, RIM = "The Sunless Call", "The Sunless Call: The Rim"
DESCENT, FLOOR_ = "The Sunless Call: The Descent", "The Sunless Call: The Floor"
HUSH = "The Sunless Call: The Hush"
FLOORS = (BOAT, RIM, DESCENT, FLOOR_, HUSH)
REGION = "The Ashen Reach"

SP = "assets/tiles/sea/props/"
SC = "assets/tiles/sunless_call/props/"
SHIP = "assets/tiles/ship_props/"

BAKED = {RIM: "assets/tiles/sunless_call/baked_rim", DESCENT: "assets/tiles/sunless_call/baked_descent",
         FLOOR_: "assets/tiles/sunless_call/baked_floor", HUSH: "assets/tiles/sunless_call/baked_hush"}
DESC = {
    BOAT: "A hired boat out of Cinderwharf, on its way to the vortex off the north tip of Tempest Isle. The sea round "
          "her is singing.",
    RIM: "The lip of the vortex the naga opened in the sea: reef, wrecks and naga stone round a drop that has no "
         "bottom you can see.",
    DESCENT: "Ledges down the inside wall of the vortex, under the water. The light goes from blue to nothing as you "
             "go down.",
    FLOOR_: "The seabed at the bottom of the vortex, where the naga built a temple to a god they've never seen. Their "
            "fires are still burning.",
    HUSH: "Past the naga's chamber, where their light gives out. Nothing lives down here, and nothing makes a sound.",
}
#: underwater looks (world/underwater_effects): the Descent in the coral's light, the naga's Floor lit by their own
#: fires, and his Hush with nothing alive or lit in it
TIER = {DESCENT: "coral", FLOOR_: "temple", HUSH: "sunless"}

# ------------------------------------------------------------------------------------------------- the boat
BOAT_IN, BOAT_BOW = (94, 35), (18, 35)
CHORUS_AT = (56, 35)

# ------------------------------------------------------------------------------------------------- the rest
SPEC = {
    RIM: dict(
        size=(170, 132), start=(85, 124),
        rooms={
            "The Landing":          ("lobes", [(85, 118, 12, 8), (98, 122, 6, 4)]),
            "The Wreck Shelf":      ("lobes", [(56, 104, 13, 9), (44, 110, 6, 5)]),
            "The Drum Camp":        ("lobes", [(38, 82, 11, 11), (26, 88, 6, 5)]),
            "The Pylon Ring":       ("lobes", [(36, 56, 12, 11), (24, 50, 6, 5)]),
            "The Offering Stones":  ("lobes", [(52, 32, 13, 9), (40, 26, 6, 5)]),
            "The Lip":              ("lobes", [(84, 16, 16, 9), (100, 20, 6, 5)]),
        },
        deep=[(80, 70, 30, 40)],                  # the vortex itself: no bottom you can see
        passages=[([(85, 126), (85, 131)], 2), ([(76, 114), (64, 108)], 3), ([(50, 96), (42, 90)], 3),
                  ([(36, 72), (36, 66)], 3), ([(40, 46), (48, 40)], 3), ([(64, 28), (72, 20)], 3),
                  ([(84, 8), (84, 2)], 2)],
        cells=[(6, 96, 16, 106), (6, 40, 16, 50), (112, 6, 122, 14)],
        cell_links=[([(16, 100), (40, 108)], 1), ([(16, 44), (26, 50)], 1), ([(112, 10), (104, 18)], 1)],
        pillars=[],
        bosses=[(86, 14, "Tidewarden Ssarath")],
        final="Tidewarden Ssarath",
        doors=[(85, 131), (84, 2)],
        dressing=[
            (SP + "sea_barnacle_rock", 74, 120, 4, False), (SP + "pw_lepa_boat", 98, 124, 3, False),
            (SC + "sun_war_standard", 92, 112, 5, False),
            (SP + "kf_fallen_stalk", 50, 100, 3, False), (SHIP + "bs_crate_stack", 62, 108, 3, False),
            (SHIP + "bs_sail_bundle", 46, 112, 2, False), (SP + "sea_kelp_clump", 66, 100, 3, False),
            (SC + "sun_tide_drum", 34, 78, 3, False), (SC + "sun_tide_drum", 44, 86, 3, False),
            (SC + "sun_shell_brazier", 30, 86, 4, False), (SP + "kf_naga_war_tent", 44, 76, 5, False),
            (SC + "sun_summoning_pylon", 28, 54, 5, False), (SC + "sun_summoning_pylon", 46, 60, 5, False),
            (SC + "sun_pearl_totem", 36, 50, 4, False), (SP + "sea_table_coral", 26, 60, 3, False),
            (SC + "sun_chained_offering", 46, 30, 3, False), (SC + "sun_offering_cage", 60, 28, 4, False),
            (SC + "sun_chained_offering", 56, 36, 3, False),
            (SC + "sun_chorus_dais", 78, 18, 3, False), (SC + "sun_shell_brazier", 70, 14, 4, False),
            (SC + "sun_shell_brazier", 98, 14, 4, False), (SC + "sun_war_standard", 104, 22, 5, False),
        ],
    ),
    DESCENT: dict(
        size=(150, 150), start=(14, 8),
        rooms={
            "The First Ledge":      ("rect", 6, 4, 70, 18, 3),
            "The Wreck Ledge":      ("rect", 80, 28, 144, 44, 3),
            "The Drowned Ledge":    ("rect", 6, 58, 70, 74, 3),
            "The Last Ledge":       ("rect", 80, 88, 144, 104, 3),
            "The Bottom of the Wall": ("lobes", [(75, 128, 30, 12), (75, 140, 10, 5)]),
        },
        deep=[],
        passages=[([(14, 0), (14, 6)], 2), ([(66, 14), (88, 32)], 3), ([(84, 40), (62, 62)], 3),
                  ([(66, 70), (88, 92)], 3), ([(100, 102), (86, 120)], 3), ([(75, 140), (75, 149)], 2)],
        cells=[(132, 6, 144, 16), (6, 90, 18, 100), (134, 120, 144, 130)],
        cell_links=[([(70, 10), (132, 10)], 1), ([(18, 95), (30, 72)], 1), ([(134, 125), (104, 128)], 1)],
        pillars=[],
        bosses=[(75, 126, "The Drowning Hand")],
        final="The Drowning Hand",
        doors=[(14, 0), (75, 149)],
        dressing=[
            (SP + "sea_barnacle_rock", 30, 10, 4, False), (SP + "sea_sea_fan", 50, 14, 3, False),
            (SHIP + "bs_cannon_deck", 100, 34, 3, False), (SP + "pw_outrigger", 120, 40, 3, False),
            (SHIP + "bs_barrel_cluster", 136, 32, 3, False), (SP + "dc_staghorn_thicket", 92, 42, 3, False),
            (SP + "ab_bones_helmet", 30, 66, 2, False), (SP + "dc_bleached_cluster", 50, 70, 3, False),
            (SP + "ab_figurehead", 14, 64, 4, False), (SP + "sea_tube_sponges", 60, 62, 3, False),
            (SP + "dc_black_coral_tree", 96, 96, 4, False), (SP + "ab_glass_sponge", 128, 100, 3, False),
            (SP + "sea_glow_clam", 112, 94, 2, False),
            (SP + "dc_coral_overhang", 56, 124, 4, False), (SP + "dc_coral_overhang", 94, 124, 4, False),
            (SP + "ab_dead_veil", 62, 136, 3, False), (SP + "ab_dead_veil", 88, 136, 3, False),
        ],
    ),
    FLOOR_: dict(
        size=(160, 132), start=(80, 6),
        rooms={
            "The Seabed":           ("lobes", [(80, 22, 24, 12), (58, 28, 8, 6), (102, 28, 8, 6)]),
            "The Temple of the Wrong God": ("rect", 46, 42, 114, 72, 3),
            "The Summoning Chamber": ("lobes", [(80, 100, 26, 14), (56, 104, 8, 6), (104, 104, 8, 6)]),
        },
        deep=[],
        passages=[([(80, 0), (80, 10)], 2), ([(80, 34), (80, 42)], 3), ([(80, 72), (80, 86)], 3),
                  ([(80, 114), (80, 131)], 2)],
        cells=[(6, 16, 18, 28), (142, 54, 154, 66)],
        cell_links=[([(18, 22), (50, 28)], 1), ([(142, 60), (114, 60)], 1)],
        pillars=[(54, 48), (54, 64), (66, 48), (66, 64), (94, 48), (94, 64), (106, 48), (106, 64)],
        bosses=[(80, 66, "High Tidecaller Ysandra")],
        final="High Tidecaller Ysandra",
        doors=[(80, 0), (80, 131)],
        # the naga's place, kept and lit: their temple props only, nothing of his
        dressing=[
            (SP + "dc_pillar_coral", 62, 18, 4, False), (SP + "dc_shell_bed", 96, 20, 2, False),
            (SC + "sun_temple_column_fallen", 70, 30, 3, False), (SP + "kf_naga_shrine", 92, 28, 4, False),
            (SC + "sun_wrong_idol", 58, 46, 5, False), (SC + "sun_wrong_idol", 102, 46, 5, False),
            (SC + "sun_altar", 80, 70, 3, False), (SC + "sun_crown_mould", 70, 68, 4, False),
            (SC + "sun_reliquary", 90, 68, 4, False), (SC + "sun_scale_banner", 50, 58, 5, False),
            (SC + "sun_scale_banner", 110, 58, 5, False),
            (SC + "sun_wrong_idol", 80, 92, 5, False), (SC + "sun_reliquary", 64, 98, 4, False),
            (SC + "sun_crown_mould", 96, 98, 4, False), (SC + "sun_scale_banner", 54, 106, 5, False),
            (SC + "sun_scale_banner", 106, 106, 5, False), (SC + "sun_temple_column", 70, 110, 4, False),
            (SC + "sun_temple_column", 90, 110, 4, False),
        ],
    ),
    HUSH: dict(
        size=(150, 132), start=(75, 6),
        rooms={
            "The Black Water":      ("lobes", [(75, 26, 26, 13), (50, 32, 8, 6), (100, 32, 8, 6)]),
            "Where the Light Stops": ("lobes", [(75, 60, 18, 10)]),
            "The Hush":             ("lobes", [(75, 96, 30, 17), (75, 114, 10, 5)]),
        },
        deep=[],
        passages=[([(75, 0), (75, 17)], 2), ([(75, 34), (75, 54)], 3), ([(75, 66), (75, 84)], 3),
                  ([(75, 116), (75, 131)], 2)],
        cells=[(8, 88, 20, 100)],
        cell_links=[([(20, 94), (46, 96)], 1)],
        pillars=[],
        bosses=[(75, 94, "Shadow of Tethys")],
        final="Shadow of Tethys",
        doors=[(75, 0), (75, 131)],
        # his: the naga's work broken at the door, then nothing but his own dark stone
        dressing=[
            (SC + "sun_wrong_idol_broken", 62, 22, 4, False), (SC + "sun_crushed_statue", 90, 26, 3, False),
            (SC + "sun_temple_column_fallen", 52, 32, 3, False), (SC + "sun_black_pool", 98, 34, 2, False),
            (SC + "sun_dead_lantern", 68, 58, 4, False), (SC + "sun_silenced_bell", 84, 60, 5, False),
            (SC + "sun_shell_husk", 56, 88, 4, False), (SC + "sun_vault_stone", 96, 88, 5, False),
            (SC + "sun_black_column", 52, 104, 5, False), (SC + "sun_black_column", 98, 104, 5, False),
            (SC + "sun_black_pool", 64, 108, 2, False), (SC + "sun_summoning_circle", 75, 100, 3, False),
        ],
    ),
}

#: the packs, as the sims fought them (tools/sim_sunless_call.FIGHTS), authored and not padded
PACKS = {
    RIM: [
        [(60, 104, "Dragged-Down Deckhand"), (52, 102, "Dragged-Down Deckhand"), (56, 108, "Dragged-Down Deckhand"),
         (64, 106, "Tide Hound")],
        [(40, 82, "Sunless Myrmidon"), (34, 86, "Sunless Myrmidon"), (42, 88, "Sunless Wavecaller"),
         (30, 80, "Tide Hound")],
        [(36, 56, "Breakwater Golem"), (30, 60, "Spume Elemental"), (42, 52, "Spume Elemental")],
        [(52, 32, "Sunless Myrmidon"), (46, 34, "Sunless Myrmidon"), (56, 28, "Sunless Wavecaller"),
         (60, 34, "Tide Hound")],
    ],
    DESCENT: [
        [(40, 12, "Deepwater Lurker"), (46, 10, "Glassfin Shoal"), (34, 14, "Sunless Angler")],
        [(110, 36, "Wreck-Crab Matriarch"), (104, 40, "Crushed Wraith"), (116, 40, "Crushed Wraith")],
        [(40, 66, "Sunless Angler"), (34, 64, "Sunless Angler"), (46, 68, "Glassfin Shoal"),
         (30, 70, "Crushed Wraith")],
        [(112, 96, "Deepwater Lurker"), (106, 94, "Glassfin Shoal"), (118, 98, "Sunless Angler")],
    ],
    FLOOR_: [
        [(80, 26, "Sunless Acolyte"), (74, 22, "Pearl-Warden"), (86, 22, "Sunless Myrmidon")],
        [(60, 56, "Pearl-Warden"), (64, 60, "Sunless Myrmidon"), (56, 60, "Sunless Myrmidon"), (60, 64, "Pearl-Warden")],
        [(80, 100, "Sunless Acolyte"), (74, 104, "Pearl-Warden"), (86, 104, "Sunless Myrmidon")],
    ],
    HUSH: [
        [(75, 26, "Hushed Drowner"), (69, 24, "Hushed Drowner"), (81, 24, "Hushed Drowner"), (75, 30, "Hushed Drowner")],
        [(75, 60, "Hushed Drowner"), (69, 62, "Crushed Wraith"), (81, 62, "Crushed Wraith")],
    ],
}


def _shape(b, spec, base=None):
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        b.rect(x0, y0, x1, y1, chamfer=(spec[5] if len(spec) > 5 else 0), base=base)
    else:
        b.lobes(spec[1], base=base)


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


def _seal(zone, start):
    seen = _reach(zone, start)
    for y in range(zone.height):
        for x in range(zone.width):
            if (x, y) not in seen and zone.is_walkable(x, y):
                zone.collision_layer[y][x] = "rock"


def build_floor(name):
    spec = SPEC[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in spec["rooms"].values():
        _shape(b, r)
    for (x0, y0, x1, y1) in spec["cells"]:
        b.rect(x0, y0, x1, y1, chamfer=1)
    for pts, wdt in spec["passages"] + spec["cell_links"]:
        b.corridor(pts, width=wdt)
    for (cx, cy, rx, ry) in spec["deep"]:
        for y in range(max(0, cy - ry), min(H, cy + ry + 1)):
            for x in range(max(0, cx - rx), min(W, cx + rx + 1)):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                    zone.set_tile(x, y, "lava", "base")
                    zone.collision_layer[y][x] = "rock"
    for (x, y) in spec["pillars"]:
        for yy in range(y, y + 2):
            for xx in range(x, x + 2):
                zone.collision_layer[yy][xx] = "rock"
    for (dx, dy) in spec["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
    _seal(zone, spec["start"])
    z = zone
    for (path, x, y, h, solid) in spec["dressing"]:
        spot = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-3, 4) for dx in range(-3, 4)
                    if z.is_walkable(x + dx, y + dy)), default=None)
        if spot is None:
            raise AssertionError((name, "prop with no floor within reach", path, x, y))
        b.prop(f"{path}.png", spot[1], spot[2], h, solid=solid, fraction=0.3)
    if spec["pillars"]:
        for (x, y) in spec["pillars"]:
            b.prop(f"{SC}sun_temple_column.png", x + 1, y + 1, 4, solid=False)
    _seal(zone, spec["start"])
    fixed = []
    for (x, y, n) in spec["bosses"]:
        if not zone.is_walkable(x, y):
            raise AssertionError((name, "boss standing in rock", n, x, y))
        fixed.append((x, y, n))
    zone.boss_position = next(f for f in fixed if f[2] == spec["final"])[:2]
    zone.boss_positions = list(fixed)
    zone.chest_spots = [((x0 + x1) // 2, (y0 + y1) // 2) for (x0, y0, x1, y1) in spec["cells"]]
    seen = _reach(zone, spec["start"])
    missing = [t for t in fixed + [(x, y, "chest") for (x, y) in zone.chest_spots]
               + [(d[0], d[1], "door") for d in spec["doors"]] if (t[0], t[1]) not in seen]
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.add_subzone(name, 0, 0, W, H)
    for rname, r in spec["rooms"].items():
        if r[0] == "rect":
            zone.add_subzone(rname, r[1], r[2], r[3] - r[1] + 1, r[4] - r[2] + 1)
        else:
            lb = r[1]
            x0 = min(cx - rx for (cx, cy, rx, ry) in lb)
            y0 = min(cy - ry for (cx, cy, rx, ry) in lb)
            x1 = max(cx + rx for (cx, cy, rx, ry) in lb)
            y1 = max(cy + ry for (cx, cy, rx, ry) in lb)
            zone.add_subzone(rname, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
    return zone, b


def _baked(name):
    def f():
        return build_floor(name)[0], None
    return f


build_rim_baked, build_descent_baked, build_floor_baked = _baked(RIM), _baked(DESCENT), _baked(FLOOR_)
build_hush_baked = _baked(HUSH)


def _snap(zone, pack, rad=6):
    out = []
    for (x, y, m) in pack:
        if not zone.is_walkable(x, y) or (x, y) in {(o[0], o[1]) for o in out}:
            best = min(((dx * dx + dy * dy, x + dx, y + dy) for dy in range(-rad, rad + 1)
                        for dx in range(-rad, rad + 1)
                        if 0 <= x + dx < zone.width and 0 <= y + dy < zone.height and zone.is_walkable(x + dx, y + dy)
                        and (x + dx, y + dy) not in {(o[0], o[1]) for o in out}), default=None)
            if best is None:
                raise AssertionError(("trash with no floor within reach", zone.name, m, x, y))
            x, y = best[1], best[2]
        out.append((x, y, m, 60))
    return out


def generate_floor(name):
    if name == BOAT:
        return generate_boat()
    zone, _b = build_floor(name)
    packs = [_snap(zone, p) for p in PACKS[name]]
    zone.trash_packs = packs
    zone.trash_spawns = [m for p in packs for m in p]
    from tools.handbuilt_vot_caves import register_baked
    import os
    if os.path.isdir(BAKED[name]):
        register_baked(zone, BAKED[name])
    for (x, y) in zone.chest_spots:
        if zone.get_tile(x, y, "interaction") is None:
            zone.set_tile(x, y, "chest", "interaction")
    if name in TIER:
        from world import underwater_effects as UW
        UW.apply(zone, TIER[name])
    return zone


def generate_boat():
    """The Return Voyage's raider deck, the same hull and the same painting (Kyle: "Reuse a ship deck"), hired for the
    crossing: no crew of its own aboard, only the Chorus coming over the rails."""
    from tools import handbuilt_bloodsail_raider as R
    zone, L, _s = R.build_raider_deck()
    zone.name = BOAT
    zone.description = DESC[BOAT]
    zone.region = REGION
    zone.trash_packs, zone.trash_spawns = [], []
    zone.boss_positions = [(CHORUS_AT[0], CHORUS_AT[1], "The Chorus of Nine")]
    zone.boss_position = CHORUS_AT
    zone.subzones = []
    zone.add_subzone(BOAT, 0, 0, R.W, R.H)
    zone.add_subzone("The Quarterdeck", 78, 24, 30, 24)
    zone.add_subzone("The Waist", 32, 22, 48, 28)
    zone.add_subzone("The Forecastle", 10, 26, 24, 20)
    # Her own deck cargo stands on her deck houses (the pillars build_raider_deck leaves; bare, they show through as
    # water), as the Raider dresses it, all but the Bloodsail flag: she's hired out of Cinderwharf, not theirs.
    P = L.prop
    S = dict(where=SHIP)
    P("bs_ships_bell", 86, 40, 4, **S)
    P("bs_cannon_deck", 70, 31, 3, **S)
    P("bs_cannon_deck", 62, 38, 3, **S)
    P("bs_powder_barrels", 66, 42, 3, **S)
    P("bs_cargo_net", 56, 28, 3, **S)
    P("bs_crate_stack", 48, 42, 4, **S)
    P("bs_rope_coil", 52, 33, 2, near_ok=True, **S)
    P("bs_cannon_deck", 40, 30, 3, **S)
    P("bs_water_barrel", 32, 38, 3, **S)
    P("bs_weapon_rack", 20, 30, 4, **S)
    P("bs_lamp_post", 16, 39, 5, **S)
    L.finish([BOAT_IN, BOAT_BOW, CHORUS_AT])
    from tools.handbuilt_vot_caves import register_baked
    register_baked(zone, R.BAKED.format("raider_deck"))
    return zone


if __name__ == "__main__":
    for n in (RIM, DESCENT, FLOOR_, HUSH):
        z, _b = build_floor(n)
        walk = sum(z.is_walkable(x, y) for y in range(z.height) for x in range(z.width))
        print(n, z.width, "x", z.height, "| walkable", walk, "| bosses", len(z.boss_positions))
