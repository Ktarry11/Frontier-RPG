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
  THE RIM (rebuilt 13 Dec 2026, below)
    a true crescent of walkway round the west side of the vortex, the drop always inside it. The landing at the south
    end, the naga camps jutting out from the arc, the Offering Stones on a pier out over the drop, and Tidewarden
    Ssarath on the Lip, a tongue of reef over the edge at the north end, where the way down goes over.
  THE DESCENT (under the water, the coral's light)
    one ledge spiralling down the inside wall round the open middle, wreckage and drowned things on the ledges that
    bulge off it, and the Drowning Hand at the bottom of the vortex in the middle, where the way on goes down.
  THE FLOOR (under the water, the naga's: lit by their own fires)
    a causeway over the seabed into the naga's cross-shaped temple, High Tidecaller Ysandra at the altar where its
    arms cross, and their round summoning chamber round a ring of glowing water, with the way down to him past it.
  THE HUSH (under the water, his: nothing alive and nothing lit)
    Kyle, 13 Dec 2026: "One thing I'd strongly preserve is the change in atmosphere between the naga summoning chamber
    and Tethys's domain." So his is a map of its own, with a look of its own (world/underwater_effects "sunless"): no
    fish, no bubbles, the motes sinking, the only light a cold one round his black stone. The naga's work lies broken
    at the door, and past it there's nothing of theirs at all. Hushed Drowners and Crushed Wraiths, no naga. Shadow of
    Tethys stands in the Hush at the bottom, and the fast way out is past him.

HARD CONTRACTS (world/portal_manager.py)
  the Ashen Reach's north jetty <-> the boat's stern (94, 35)
  the boat's bow ladder (18, 35) <-> the Rim's landing (85, 131), arrive (85, 124)
  the Rim's Lip (84, 2) <-> the Descent's top (14, 0), arrive (14, 7)
  the bottom of the Descent (75, 84) <-> the Floor's arrival (80, 0), arrive (80, 3) or back at (75, 80)
  the Floor's far end (80, 131) <-> the Hush's arrival (75, 0)
  the Hush's way out past the Shadow (75, 131) -> the Ashen Reach's north jetty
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
# REBUILT 13 Dec 2026 (Kyle: raids "shouldn't look identical to Dungeons", then "go back to rebuild the look of ...
# Sunless Call"). Each map is drawn from what the place is, no two alike:
#   THE RIM      a true crescent of walkway round the vortex, the drop always inside it; the camps jut out from it, the
#                Offering Stones run out on a pier over the drop, and the Lip is a tongue of reef over the edge
#   THE DESCENT  one ledge spiralling down the inside wall round the open middle, ledges bulging off it, to the bottom
#                of the vortex in the middle, where the Hand waits and the way down goes on
#   THE FLOOR    a causeway over the seabed into the naga's cross-shaped temple, the altar at the crossing, then the
#                round summoning chamber round its ring of glowing water
#   THE HUSH     a throat narrowing from the naga's broken door, a straight causeway with nothing either side of it,
#                then one great round empty floor ringed with his black columns
import math as _m

from tools.handbuilt_underforge import _cells_of, _room_shape, _open, _reach as _reach_uf


def _spiral(cx, cy, a0, a1, r0, r1, step=6):
    """Points along a spiral from angle a0 to a1 (degrees, clockwise on screen) and radius r0 to r1."""
    n = max(2, int(abs(a1 - a0) / step))
    out = []
    for i in range(n + 1):
        t = i / n
        a = _m.radians(a0 + (a1 - a0) * t)
        r = r0 + (r1 - r0) * t
        out.append((int(round(cx + r * _m.cos(a))), int(round(cy + r * _m.sin(a)))))
    return out


def _on_spiral(deg):
    """Where the Descent's ledge is at an angle (degrees from the spiral's start)."""
    a0, a1, r0, r1 = -135, 405, 62, 16
    t = (deg - a0) / (a1 - a0)
    r = r0 + (r1 - r0) * t
    return int(round(75 + r * _m.cos(_m.radians(deg)))), int(round(70 + r * _m.sin(_m.radians(deg))))


SPIRAL = _spiral(75, 70, -135, 405, 62, 16)
DESCENT_OUT = (75, 84)          # the way on down, at the bottom of the vortex (portal_manager, raids.json "doors")
WRECK_AT, DROWNED_AT, LAST_AT = _on_spiral(0), _on_spiral(180), _on_spiral(270)
HUSH_RING = [(int(75 + 21 * _m.cos(a)) - 1, int(96 + 19 * _m.sin(a)) - 1)
             for a in [i * _m.pi / 4 + _m.pi / 8 for i in range(8)]]

SPEC = {
    RIM: dict(
        size=(170, 132), start=(85, 124),
        rooms={
            "The Landing": ("oval", 85, 122, 13, 7),
            "The Wreck Shelf": ("oval", 36, 104, 12, 8),
            "The Drum Camp": ("oval", 26, 66, 11, 10),
            "The Pylon Ring": ("oval", 38, 26, 10, 9),
            "The Offering Stones": ("oval", 72, 59, 5, 4),
            "The Lip": ("rect", 74, 4, 104, 20, 3),
        },
        extra=[("ring", 88, 66, 54, 44)],
        walls=[("rect", 97, 23, 169, 110, 0)],          # the east wall of the vortex: no walkway that side
        void=[("oval", 88, 66, 43, 43)],                # the vortex itself
        bridges=[("path", [(45, 47), (68, 57)], 4),     # the pier out to the Offering Stones
                 ("oval", 72, 59, 5, 4),                # and the stones themselves, over the drop
                 ("path", [(88, 20), (88, 31)], 6)],    # the Lip's tongue over the edge
        pillars=[],
        passes=[([(85, 126), (85, 131)], 3), ([(84, 2), (84, 6)], 3)],
        cells=[("oval", 9, 104, 5, 4), ("oval", 14, 14, 5, 4), ("oval", 126, 10, 5, 4)],
        cell_links=[([(26, 104), (12, 104)], 2), ([(30, 22), (17, 15)], 2), ([(103, 12), (122, 10)], 2)],
        bosses=[(88, 28, "Tidewarden Ssarath")],
        final="Tidewarden Ssarath",
        doors=[(85, 131), (84, 2)],
    ),
    DESCENT: dict(
        size=(150, 150), start=(14, 8),
        rooms={
            "The First Ledge": ("oval", 31, 27, 9, 7),
            "The Wreck Ledge": ("oval", WRECK_AT[0] + 4, WRECK_AT[1], 8, 7),
            "The Drowned Ledge": ("oval", DROWNED_AT[0] - 4, DROWNED_AT[1], 8, 7),
            "The Last Ledge": ("oval", LAST_AT[0], LAST_AT[1] - 4, 8, 6),
            "The Bottom of the Wall": ("oval", 75, 72, 13, 12),
        },
        extra=[("path", SPIRAL, 8)],
        walls=[],
        void=[("oval", 75, 70, 68, 66)],                # the open middle: everything not ledge is the drop
        bridges=[],
        pillars=[],
        passes=[([(14, 0), (14, 8), (26, 22)], 4)],
        cells=[("oval", 75, 140, 5, 4), ("oval", 9, 92, 5, 4), ("oval", 141, 52, 5, 4)],
        cell_links=[([_on_spiral(90), (75, 137)], 2), ([(36, 72), (12, 90)], 2),
                    ([_on_spiral(-45), (138, 52)], 2)],
        bosses=[(75, 70, "The Drowning Hand")],
        final="The Drowning Hand",
        doors=[(14, 0), DESCENT_OUT],
    ),
    FLOOR_: dict(
        size=(160, 132), start=(80, 6),
        rooms={
            "The Seabed": ("oval", 80, 22, 34, 13),
            "The Temple of the Wrong God": ("rect", 68, 40, 92, 86, 2),
            "The Summoning Chamber": ("oval", 80, 106, 21, 18),
        },
        extra=[("rect", 44, 53, 116, 67, 3),           # the temple's transept
               ("oval", 80, 40, 12, 6)],               # its porch
        walls=[],
        void=[("ring", 80, 106, 11, 6)],               # the summoning ring's glowing water
        bridges=[("path", [(80, 93), (80, 120)], 3)],
        pillars=[(70, 44), (88, 44), (70, 78), (88, 78), (48, 55), (110, 55), (48, 64), (110, 64)],
        passes=[([(80, 0), (80, 42)], 5), ([(80, 86), (80, 90)], 5), ([(80, 122), (80, 131)], 3)],
        cells=[("oval", 15, 22, 5, 4), ("oval", 146, 60, 5, 4)],
        cell_links=[([(48, 24), (19, 22)], 2), ([(116, 60), (142, 60)], 2)],
        bosses=[(80, 62, "High Tidecaller Ysandra")],
        final="High Tidecaller Ysandra",
        doors=[(80, 0), (80, 131)],
    ),
    HUSH: dict(
        size=(150, 132), start=(75, 6),
        rooms={
            "The Black Water": ("trap", 50, 100, 4, 68, 82, 30),
            "Where the Light Stops": ("rect", 40, 31, 110, 64, 0),
            "The Hush": ("oval", 75, 96, 31, 28),
        },
        extra=[],
        walls=[],
        void=[("rect", 40, 31, 110, 64, 0)],           # nothing either side of the causeway
        bridges=[("path", [(75, 29), (75, 67)], 7)],
        pillars=HUSH_RING,
        passes=[([(75, 0), (75, 6)], 3), ([(75, 124), (75, 131)], 3)],
        cells=[("oval", 10, 96, 5, 4)],
        cell_links=[([(45, 96), (14, 96)], 2)],
        bosses=[(75, 94, "Shadow of Tethys")],
        final="Shadow of Tethys",
        doors=[(75, 0), (75, 131)],
    ),
}

S_ = lambda n: SC + n + ".png"
P_ = lambda n: SP + n + ".png"
H_ = lambda n: SHIP + n + ".png"
#: the dressing, placed by hand: (prop, x, base_y, height, on_pillar)
DRESS = {
    RIM: [
        # the landing: the boat's own wreckage and the naga's first standard
        (P_("sea_barnacle_rock"), 77, 124, 4, 0), (P_("pw_lepa_boat"), 95, 124, 3, 0),
        (S_("sun_war_standard"), 92, 117, 5, 0),
        # the Wreck Shelf: a ship's cargo dragged up out of the vortex
        (H_("bs_crate_stack"), 40, 102, 3, 0), (H_("bs_sail_bundle"), 30, 108, 2, 0),
        (P_("kf_fallen_stalk"), 44, 108, 3, 0), (P_("sea_kelp_clump"), 28, 100, 3, 0),
        # the Drum Camp
        (S_("sun_tide_drum"), 22, 62, 3, 0), (S_("sun_tide_drum"), 30, 72, 3, 0),
        (S_("sun_shell_brazier"), 20, 72, 4, 0), (P_("kf_naga_war_tent"), 28, 60, 5, 0),
        # the Pylon Ring: four pylons standing round the summoning pearl
        (S_("sun_summoning_pylon"), 32, 22, 5, 0), (S_("sun_summoning_pylon"), 44, 22, 5, 0),
        (S_("sun_summoning_pylon"), 34, 32, 5, 0), (S_("sun_summoning_pylon"), 43, 32, 5, 0),
        (S_("sun_pearl_totem"), 38, 28, 4, 0),
        # the Offering Stones, out over the drop
        (S_("sun_offering_cage"), 72, 58, 4, 0), (S_("sun_chained_offering"), 62, 55, 3, 0),
        # the Lip
        (S_("sun_chorus_dais"), 88, 10, 3, 0), (S_("sun_shell_brazier"), 78, 14, 4, 0),
        (S_("sun_shell_brazier"), 98, 14, 4, 0), (S_("sun_war_standard"), 102, 19, 5, 0),
        (S_("sun_war_standard"), 75, 19, 5, 0),
    ],
    DESCENT: [
        (P_("sea_barnacle_rock"), 27, 24, 4, 0), (P_("sea_sea_fan"), 36, 30, 3, 0),
        (H_("bs_cannon_deck"), WRECK_AT[0] + 6, WRECK_AT[1] - 2, 3, 0),
        (H_("bs_barrel_cluster"), WRECK_AT[0] + 6, WRECK_AT[1] + 5, 2, 0),
        (P_("ab_bones_helmet"), DROWNED_AT[0] - 6, DROWNED_AT[1] - 2, 2, 0),
        (P_("ab_figurehead"), DROWNED_AT[0] - 6, DROWNED_AT[1] + 5, 3, 0),
        (P_("dc_black_coral_tree"), LAST_AT[0] - 5, LAST_AT[1] - 5, 4, 0),
        (P_("ab_glass_sponge"), LAST_AT[0] + 5, LAST_AT[1] - 5, 3, 0),
        (P_("dc_coral_overhang"), 66, 66, 4, 0), (P_("dc_coral_overhang"), 84, 66, 4, 0),
        (P_("ab_dead_veil"), 68, 80, 3, 0), (P_("ab_dead_veil"), 83, 80, 3, 0),
    ],
    FLOOR_: [
        # the seabed: the naga's way in
        (P_("dc_pillar_coral"), 60, 18, 4, 0), (P_("dc_shell_bed"), 100, 20, 2, 0),
        (S_("sun_temple_column_fallen"), 64, 30, 3, 0), (P_("kf_naga_shrine"), 98, 30, 4, 0),
        # the temple: their wrong god down both arms of the cross, the altar at the crossing
        (S_("sun_wrong_idol"), 52, 62, 5, 0), (S_("sun_wrong_idol"), 108, 62, 5, 0),
        (S_("sun_altar"), 80, 57, 3, 0), (S_("sun_crown_mould"), 73, 60, 4, 0), (S_("sun_reliquary"), 87, 60, 4, 0),
        (S_("sun_scale_banner"), 72, 50, 4, 0), (S_("sun_scale_banner"), 88, 50, 4, 0),
        (S_("sun_scale_banner"), 72, 72, 4, 0), (S_("sun_scale_banner"), 88, 72, 4, 0),
        # the summoning chamber, round its ring
        (S_("sun_wrong_idol"), 80, 107, 4, 0), (S_("sun_reliquary"), 64, 98, 4, 0),
        (S_("sun_crown_mould"), 96, 98, 4, 0), (S_("sun_scale_banner"), 65, 114, 4, 0),
        (S_("sun_scale_banner"), 95, 114, 4, 0),
    ] + [(S_("sun_temple_column"), x + 1, y + 1, 4, 1)
         for (x, y) in [(70, 44), (88, 44), (70, 78), (88, 78), (48, 55), (110, 55), (48, 64), (110, 64)]],
    HUSH: [
        # the naga's work, broken at the door
        (S_("sun_wrong_idol_broken"), 62, 9, 4, 0), (S_("sun_crushed_statue"), 88, 9, 3, 0),
        (S_("sun_temple_column_fallen"), 75, 18, 3, 0),
        # the causeway: one dead lantern, and his bell at the end
        (S_("sun_dead_lantern"), 72, 40, 4, 0), (S_("sun_silenced_bell"), 77, 62, 4, 0),
        # the Hush: his stone and nothing else
        (S_("sun_summoning_circle"), 75, 100, 3, 1), (S_("sun_shell_husk"), 58, 112, 4, 0),
        (S_("sun_vault_stone"), 92, 112, 4, 0), (S_("sun_black_pool"), 62, 98, 2, 0),
        (S_("sun_black_pool"), 88, 98, 2, 0),
    ] + [(S_("sun_black_column"), x + 1, y + 1, 5, 1) for (x, y) in HUSH_RING],
}

#: the packs, as the sims fought them (tools/sim_sunless_call.FIGHTS), authored and not padded
PACKS = {
    RIM: [
        [(36, 104, "Dragged-Down Deckhand"), (30, 102, "Dragged-Down Deckhand"), (34, 108, "Dragged-Down Deckhand"),
         (42, 104, "Tide Hound")],
        [(26, 66, "Sunless Myrmidon"), (22, 67, "Sunless Myrmidon"), (32, 68, "Sunless Wavecaller"),
         (26, 70, "Tide Hound")],
        [(38, 27, "Breakwater Golem"), (35, 29, "Spume Elemental"), (41, 25, "Spume Elemental")],
        [(60, 28, "Sunless Myrmidon"), (56, 32, "Sunless Myrmidon"), (64, 25, "Sunless Wavecaller"),
         (58, 24, "Tide Hound")],
    ],
    DESCENT: [
        [(36, 26, "Deepwater Lurker"), (30, 28, "Glassfin Shoal"), (34, 30, "Sunless Angler")],
        [(WRECK_AT[0] + 3, WRECK_AT[1], "Wreck-Crab Matriarch"), (WRECK_AT[0], WRECK_AT[1] - 3, "Crushed Wraith"),
         (WRECK_AT[0], WRECK_AT[1] + 3, "Crushed Wraith")],
        [(DROWNED_AT[0] - 3, DROWNED_AT[1], "Sunless Angler"), (DROWNED_AT[0], DROWNED_AT[1] - 3, "Sunless Angler"),
         (DROWNED_AT[0], DROWNED_AT[1] + 3, "Glassfin Shoal"), (DROWNED_AT[0] - 5, DROWNED_AT[1] + 2, "Crushed Wraith")],
        [(LAST_AT[0], LAST_AT[1] - 3, "Deepwater Lurker"), (LAST_AT[0] - 3, LAST_AT[1] - 1, "Glassfin Shoal"),
         (LAST_AT[0] + 3, LAST_AT[1] - 1, "Sunless Angler")],
    ],
    FLOOR_: [
        [(80, 24, "Sunless Acolyte"), (74, 22, "Pearl-Warden"), (86, 22, "Sunless Myrmidon")],
        [(54, 58, "Pearl-Warden"), (58, 62, "Sunless Myrmidon"), (54, 62, "Sunless Myrmidon"), (58, 58, "Pearl-Warden")],
        [(80, 92, "Sunless Acolyte"), (74, 96, "Pearl-Warden"), (86, 96, "Sunless Myrmidon")],
    ],
    HUSH: [
        [(75, 20, "Hushed Drowner"), (69, 16, "Hushed Drowner"), (81, 16, "Hushed Drowner"), (75, 24, "Hushed Drowner")],
        [(75, 50, "Hushed Drowner"), (73, 54, "Crushed Wraith"), (77, 54, "Crushed Wraith")],
    ],
}


def _reach(zone, start):
    return _reach_uf(zone, start)


def build_floor(name):
    from tools.dungeon_builder import _aspect
    spec = SPEC[name]
    W, H = spec["size"]
    zone = Tilemap(name, W, H, DESC[name])
    zone.is_cave = True
    zone.region = REGION
    b = Builder(zone, wall_id="rock", floor_id="stone")
    for r in list(spec["rooms"].values()) + spec["extra"] + spec["cells"]:
        for x, y in _cells_of(_room_shape(r)):
            _open(zone, x, y)
    for pts, w in spec["passes"] + spec["cell_links"]:
        for x, y in _cells_of(("path", pts, w)):
            _open(zone, x, y)
    for sh in spec["walls"]:
        for x, y in _cells_of(sh):
            if 0 <= x < W and 0 <= y < H:
                zone.collision_layer[y][x] = "rock"
    for sh in spec["void"]:
        for x, y in _cells_of(sh):
            if 1 <= x < W - 1 and 1 <= y < H - 1:
                # the whole shape is the drop or the water, rock or not: unwalkable by itself, painted as what fills it
                zone.collision_layer[y][x] = None
                zone.set_tile(x, y, "lava", "base")
    # the ledges and rooms stand on the drop, not in it: carved back after it
    if name == DESCENT:
        for r in list(spec["rooms"].values()) + spec["extra"] + spec["cells"]:
            for x, y in _cells_of(_room_shape(r)):
                _open(zone, x, y)
        for pts, w in spec["cell_links"]:
            for x, y in _cells_of(("path", pts, w)):
                _open(zone, x, y)
    for sh in spec["bridges"]:
        for x, y in _cells_of(sh):
            _open(zone, x, y)
    for (x, y) in spec["pillars"]:
        b.pillar(x, y, 2)
    for (dx, dy) in spec["doors"]:
        for yy in (dy - 1, dy, dy + 1):
            if 0 <= yy < H:
                zone.collision_layer[yy][dx] = None
                if zone.get_tile(dx, yy, "base") == "lava":
                    zone.set_tile(dx, yy, "stone", "base")
    seen = _reach(zone, spec["start"])
    for y in range(H):
        for x in range(W):
            if (x, y) not in seen and zone.is_walkable(x, y):
                zone.collision_layer[y][x] = "rock"
    chests = [((c[1] + c[3]) // 2, (c[2] + c[4]) // 2) if c[0] == "rect" else (c[1], c[2]) for c in spec["cells"]]
    keep = {(x, y) for (x, y, _n) in spec["bosses"]} | set(spec["doors"]) | set(chests)
    taken = set()
    for (path, x, by, h, on_pillar) in DRESS[name]:
        wt = max(1, round(h * _aspect(path)))
        ax, ay = x - wt // 2, by - h + 1
        foot = {(xx, yy) for xx in range(ax, ax + wt) for yy in range(ay, by + 1)}
        if foot & taken:
            raise AssertionError((name, "props overlap", path, x, by))
        if not on_pillar:
            bad = [t for t in {(xx, by) for xx in range(ax, ax + wt)} if t not in seen]
            if bad:
                raise AssertionError((name, "prop not standing on floor", path, x, by, bad))
            if foot & keep:
                raise AssertionError((name, "prop on a boss, chest or door", path, x, by))
        taken |= foot
        b.prop(path, x, by, h, solid=(False if on_pillar else "core"), fraction=0.34)
    after = _reach(zone, spec["start"])
    lost = [t for t in seen if zone.is_walkable(*t) and t not in after]
    if lost:
        raise AssertionError((name, "props cut off floor", lost[:5]))
    for (x, y, n) in spec["bosses"]:
        if (x, y) not in after:
            raise AssertionError((name, "boss out of reach", n, x, y))
    missing = [p for p in chests + list(spec["doors"]) if p not in after]
    if missing:
        raise AssertionError((name, "unreachable", missing))
    zone.boss_positions = list(spec["bosses"])
    zone.boss_position = next(f for f in spec["bosses"] if f[2] == spec["final"])[:2]
    zone.chest_spots = chests
    zone.add_subzone(name, 0, 0, W, H)
    for rname, r in spec["rooms"].items():
        cells = list(_cells_of(_room_shape(r)))
        xs, ys = [c[0] for c in cells], [c[1] for c in cells]
        zone.add_subzone(rname, max(0, min(xs)), max(0, min(ys)), max(xs) - max(0, min(xs)) + 1,
                         max(ys) - max(0, min(ys)) + 1)
    return zone, b


def preview(name, path, scale=4):
    from PIL import Image, ImageDraw
    zone, _b = build_floor(name)
    W, H = zone.width, zone.height
    im = Image.new("RGB", (W * scale, H * scale), (22, 22, 28))
    d = ImageDraw.Draw(im)
    for y in range(H):
        for x in range(W):
            if zone.get_tile(x, y, "base") == "lava":
                c = (30, 50, 90)
            elif zone.is_walkable(x, y):
                c = (196, 190, 172)
            else:
                continue
            d.rectangle([x * scale, y * scale, (x + 1) * scale - 1, (y + 1) * scale - 1], fill=c)
    for lm in zone.landmarks:
        spr = Image.open(lm["sprite_key"]).convert("RGBA").resize((lm["width_tiles"] * scale,
                                                                   lm["height_tiles"] * scale))
        im.paste(spr, (lm["anchor_x"] * scale, lm["anchor_y"] * scale), spr)
    for pack in PACKS[name]:
        for (x, y, _m2) in pack:
            d.ellipse([x * scale - 3, y * scale - 3, x * scale + 3, y * scale + 3], fill=(230, 140, 30))
    for (x, y, _n) in zone.boss_positions:
        d.ellipse([x * scale - 8, y * scale - 8, x * scale + 8, y * scale + 8], fill=(210, 30, 40),
                  outline=(255, 255, 255), width=2)
    for (x, y) in zone.chest_spots:
        d.rectangle([x * scale - 4, y * scale - 4, x * scale + 4, y * scale + 4], fill=(240, 200, 40))
    for (x, y) in SPEC[name]["doors"]:
        d.rectangle([x * scale - 6, y * scale - 6, x * scale + 6, y * scale + 6], fill=(60, 200, 90))
    im.save(path)
    return path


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
