"""
The seven leviathans' lairs (24 Dec 2026). Each was a bare bit of sea floor with a quest marker on it. Kyle, 23 Dec 2026: "We can
rework these raids and raid zones properly", so each one shows you what lives there before it turns up.

  Grandmother Coil   her young are asleep in a ring round her bed, with what's left of Skeezle's cargo in the middle
  The Pale Shark     divers' helmets, all along the ledge, one for everybody she's taken
  The Lure           eleven little Oaren lights, gone out, in a ring, and every one of them had come to help
  The Trench Ghost   the wardens' lamps down the ledges are lit until you get to the Hollow
  The Walking Hill   somebody's put a platform and ladders up, to get at the plates
  The Bell Mother    the biggest clams in the gardens have come to sit in a ring round her, all wide open, as if it's a concert
  The Boiling Fist   the pen: mooring posts all the way round, and the weapons racked well back from it

dress(zone) is called by each map's own builder, after its ground's registered. Nothing goes on a tile that anything else uses, and the
middle's kept clear for the fight.
"""
import math

SEA, SHIP = "assets/tiles/sea/props/", "assets/tiles/ship_props/"


def _ring(cx, cy, n, rx, ry, turn=0.0, arc=360):
    out = []
    for i in range(n):
        a = math.radians(turn + arc * i / (n if arc == 360 else max(1, n - 1)))
        out.append((int(round(cx + rx * math.sin(a))), int(round(cy - ry * math.cos(a)))))
    return out


LAIRS = {
    "The Kelp Halls": ((123, 95), lambda x, y:
        [(SEA + "kf_coilspawn_nest.png", *p, 4) for p in _ring(x, y, 9, 13, 10, 20)]
        + [(SHIP + "bs_crate_stack.png", x - 6, y - 5, 3), (SHIP + "bs_barrel_cluster.png", x + 7, y - 4, 2), (SEA + "ab_bones_helmet.png", x + 9, y + 5, 3),
           (SEA + "kf_fallen_stalk.png", x - 9, y + 7, 3), (SEA + "kf_ancient_column.png", x - 1, y - 12, 7)]),
    "The Reef Wall": ((81, 74), lambda x, y:
        [(SEA + "ab_bones_helmet.png", x + dx, y + dy, 2) for dx, dy in ((-18, -4), (-14, -5), (-10, -5), (-6, -5), (6, -4), (10, -4), (14, -4), (18, -3))]
        + [(SEA + "pw_dive_buoy.png", x - 12, y + 3, 4), (SEA + "pw_dive_buoy.png", x + 11, y + 6, 4), (SEA + "ab_figurehead.png", x + 17, y + 5, 4),
           (SEA + "kf_air_bell.png", x - 17, y + 3, 5)]),
    "The Glow Plains": ((55, 35), lambda x, y:
        [(SEA + "ab_fallen_lightpost.png", *p, 3) for p in _ring(x, y, 11, 14, 10, 8)]
        + [(SEA + "ab_dark_lightpost.png", x - 17, y - 8, 6), (SEA + "ab_dark_lightpost.png", x + 18, y + 8, 6), (SEA + "ab_dead_veil.png", x + 5, y - 6, 3)]),
    "The Lantern Trench": ((28, 57), lambda x, y:
        [(SEA + "dc_oaren_lightpost.png", x - 14, y + 11, 5), (SEA + "dc_oaren_lightpost.png", x - 15, y + 3, 5), (SEA + "ab_dark_lightpost.png", x - 6, y - 4, 6),
         (SEA + "ab_dark_lightpost.png", x + 8, y - 3, 6), (SEA + "ab_dark_lightpost.png", x - 5, y + 6, 6), (SEA + "ab_fallen_lightpost.png", x + 3, y - 6, 3),
         (SEA + "ab_dead_veil.png", x + 5, y + 7, 4), (SEA + "ab_glass_sponge.png", x - 2, y - 9, 4), (SEA + "ab_whispering_crack.png", x + 1, y + 5, 3)]),
    "The Holdfasts": ((40, 96), lambda x, y:
        [(SEA + "kf_supply_platform.png", x - 13, y - 4, 7), (SEA + "kf_supply_platform.png", x + 13, y + 9, 7), (SEA + "kf_air_pump.png", x - 14, y + 6, 4),
         (SHIP + "bs_crate_stack.png", x - 9, y + 8, 3), (SHIP + "bs_rope_coil.png", x + 9, y + 4, 2), (SEA + "pw_brass_heap.png", x + 11, y - 2, 3),
         (SEA + "kf_holdfast.png", x - 2, y - 9, 6), (SEA + "kf_holdfast.png", x + 7, y - 9, 5), (SEA + "kf_kelp_stalk.png", x - 7, y - 9, 8),
         (SEA + "kf_urchin_barren.png", x - 3, y + 9, 3), (SEA + "kf_fallen_stalk.png", x + 4, y + 11, 3)]),
    "The Coral Gardens": ((107, 92), lambda x, y:
        [(SEA + "dc_giant_clam.png", *p, 4) for p in _ring(x, y, 10, 14, 10, 18)]
        + [(SEA + "dc_shell_bed.png", x - 6, y + 6, 2), (SEA + "ab_dead_veil.png", x + 5, y - 5, 3), (SEA + "pw_pearl_basket.png", x + 10, y + 3, 2)]),
    "The Brine Marches": ((34, 58), lambda x, y:
        [(SEA + "kf_mooring_post.png", *p, 4) for p in _ring(x, y, 12, 13, 9, 15)]
        + [(SEA + "dc_weapon_rack.png", x - 18, y - 5, 4), (SEA + "dc_weapon_rack.png", x + 18, y - 4, 4), (SEA + "dc_guard_post.png", x - 18, y + 9, 6),
           (SEA + "dc_guard_post.png", x + 18, y + 10, 6), (SHIP + "bs_manacles.png", x - 5, y - 5, 2), (SHIP + "bs_manacles.png", x + 6, y + 6, 2)]),
}
#: what was left out for want of room, by map: a check or a builder can read it
SKIPPED = {}


def dress(zone):
    got = LAIRS.get(zone.name)
    if not got:
        return
    from tools.dungeon_builder import _aspect
    (cx, cy), plan = got
    skipped = SKIPPED[zone.name] = []
    boxes = [(m["anchor_x"], m["anchor_y"], m["width_tiles"], m["height_tiles"]) for m in zone.landmarks]
    for path, x, y, h in plan(cx, cy):
        w = max(1, round(h * _aspect(path)))
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2), (3, 1), (-3, 1), (3, -1), (-3, -1)):
            ax, ay = x + dx - w // 2, y + dy - h + 1
            base = [(tx, ty) for tx in range(ax - 1, ax + w + 1) for ty in (y + dy - 1, y + dy, y + dy + 1)]
            if any(not zone.is_walkable(*t) or zone.interaction_layer[t[1]][t[0]] is not None for t in base):
                continue
            if max(abs(x + dx - cx) / 5, abs(y + dy - h // 2 - cy) / (2.5 + h / 2)) < 1:
                continue                                                # the middle's for the fight
            if any(ax < bx + bw and bx < ax + w and ay < by + bh and by < ay + h for bx, by, bw, bh in boxes):
                continue
            zone.add_landmark(path, ax, ay, w, h, solid=False)
            if w > 1:
                for tx in range(ax + max(0, int(w * .25)), ax + max(1, int(math.ceil(w * .75)))):
                    zone.collision_layer[y + dy][tx] = "landmark"
            boxes.append((ax, ay, w, h))
            break
        else:
            skipped.append((path.rsplit("/", 1)[-1], x, y))
