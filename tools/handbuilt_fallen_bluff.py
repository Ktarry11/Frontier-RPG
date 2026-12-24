"""
Hand-built THE FALLEN BLUFF, the largest T1 raid (docs/fallen_bluff_raid_design.md, docs/place_standard.md).

Kyle: the mesas are gone, and it's "bluffs the demons raised". Every map is a table of rock standing in the night with nothing
round it, and it gets worse the higher you climb. What you'd tell a friend about each:

  THE LANDING      the old lift platform's still up, hanging out over Mulgore off its last two chains, and there's something
                   living in the winch.
  THE HUNTER RISE  the rise has been skinned. It's all one hide, legs and neck and tail, pegged out flat to dry, and you walk
                   up it from the tail to the head.
  THE SPIRIT RISE  the Pools of Vision have been drunk dry, and from above it's an eye. It's still crying, and you follow the
                   tears down to whoever they belong to.
  THE ELDER RISE   one dead tree, with every lodge on the rise still hanging off the ends of its branches. There's a wheel
                   going round in the trunk, and it's made of people.
  THE HIGH RISE    the middle of Thunder Bluff, put back by somebody who'd only had it described to them. The totem, the ring of
                   tents, and the great lodge with its beams curving in like ribs.
  THE BLACK SUN    a rock in the middle of the eclipse.

REBUILT WRONG (Kyle, 23 Dec 2026): "Try to have the bluffs somewhat recognized, just slightly. Rebuilt but very very very
wrong." Everything's where Thunder Bluff had it, and up close the tents have no doors, or stand on their heads, or grow out of each
other (tools/make_wrong_bluff_props.py).

HARD CONTRACTS (world/portal_manager.py, data/raids/raids.json "doors")
  the Fallen Bluff Approach's lift pad <-> the Landing's lift car (70, 129), arrive (70, 124)
  the Landing's east bridge (139, 64) <-> the Spirit Rise (85, 0), arrive (85, 6) or back at (133, 64)
  the Landing's south-east bridge (139, 112) <-> the Elder Rise's roots (90, 199), arrive (90, 193) or back at (133, 112)
  the Landing's stair (70, 0) <-> the High Rise (80, 209), arrive (80, 203) or back at (70, 6)
  the High Rise's last stair (80, 0) <-> the Black Sun (70, 139), arrive (70, 133) or back at (80, 6)
  the Landing's west bridge (0, 64) <-> the Hunter Rise's tail (90, 191), arrive (90, 186) or back at (6, 64)
THE BUILDING is tools/cave_kit.py. The ground is Mulgore's.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

LANDING, HUNTER = "The Fallen Bluff", "The Fallen Bluff: The Hunter Rise"
SPIRIT, ELDER = "The Fallen Bluff: The Spirit Rise", "The Fallen Bluff: The Elder Rise"
HIGH, SUN = "The Fallen Bluff: The High Rise", "The Fallen Bluff: The Black Sun"
FLOORS = (LANDING, HUNTER, SPIRIT, ELDER, HIGH, SUN)
REGION = "Mulgore"
FB, G = "assets/tiles/fallen_bluff/baked_", "mulgore/ground/"
FG = "fallen_bluff/ground/"           # the ones that needed their edges trimming (tools/trim_bluff_ground.py)
DESC = {
    LANDING: "The platform of the old great lift, hanging out over the dark off its last two chains. Three bridges leave it, "
             "and somebody's cut the ropes on the way back down.",
    HUNTER: "The Hunter Rise, skinned. The hide's been pegged out flat across the rock, and the hunters who used to live here "
            "are still at work on it.",
    SPIRIT: "The Spirit Rise, and the Pools of Vision under it. Something's drunk them dry, and what's left is running downhill to "
            "somebody who won't stop crying.",
    ELDER: "The Elder Rise. One dead tree has come up through every lodge on it, and it's still got them, hanging off the ends of the "
           "branches.",
    HIGH: "The middle of the city: the great totem, the ring of tents, the lodge where the chieftain sat. Everything's back where it "
          "was, and none of it's the right way round.",
    SUN: "One round of rock, and the sun. There isn't anything else up here.",
}
#: the night round every bluff: you see it and you don't go there
NIGHT = {"night": (G + "na_blood_deep", .13), "mist": (G + "na_blood_deep", .26)}
P = "core"


def ring(cx, cy, rx, ry, n, turn=0):
    return [(int(round(cx + rx * math.sin(math.radians(turn + 360 * i / n)))),
             int(round(cy - ry * math.cos(math.radians(turn + 360 * i / n))))) for i in range(n)]


# ------------------------------------------------------------------------------------------------- the Landing
def _band(x0, y0, x1, y1, w):
    dx, dy = x1 - x0, y1 - y0
    d = math.hypot(dx, dy)
    nx, ny = -dy / d * w / 2, dx / d * w / 2
    return poly((x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny))


def _egg(cx, cy, a, b, ang, n=18):
    c, s = math.cos(ang), math.sin(ang)
    return poly(*[(cx + a * math.cos(t) * c - b * math.sin(t) * s, cy + a * math.cos(t) * s + b * math.sin(t) * c)
                  for t in (2 * math.pi * i / n for i in range(n))])


def chain(name, x0, y0, x1, y1, floor="iron", size=6.0, over="night"):
    """A great chain laid across the night, a link at a time: every other one's edge on."""
    d, ang = math.hypot(x1 - x0, y1 - y0), math.atan2(y1 - y0, x1 - x0)
    n = max(2, int(d / (size * 1.45)))
    out = {}
    for i in range(n + 1):
        x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
        if i % 2:
            out[f"_under_z{name}{i}"] = room(_egg(x, y, size * .95, size * .26, ang), floor + "_lit", "wall", [])
        else:
            out[f"_under_{name}{i}"] = room(_egg(x, y, size, size * .62, ang), floor, "wall", [])
            out[f"_under_{name}{i}h"] = room(_egg(x, y, size * .55, size * .24, ang), over, "wall", [])
    return out


P_LANDING = dict(
    region=REGION, slug="landing", baked=FB + "landing", seed=901, size=(140, 130), door=(70, 129), start=(70, 124),
    more_doors=[(0, 64), (139, 64), (139, 112), (70, 0)], desc=DESC[LANDING],
    rooms={
        "_under_night": room(rect(0, 0, 139, 129), "night", "wall", []),
        "_under_mist": room(lobes((30, 100, 34, 22), (112, 28, 30, 18)), "mist", "wall", []),
        # the two chains that are left, and the two that went
        **chain("a", 30, 60, 0, -4), **chain("b", 110, 60, 140, -4), **chain("c", 43, 80, 28, 104),
        "The Lift Car": room(rect(60, 110, 80, 127), "planks", "wall"),
        "The Landing": room(poly((70, 30), (116, 64), (70, 99), (24, 64)), "planks", "wall"),
        "_boards_n": room(poly((70, 38), (105, 64), (70, 91), (35, 64)), "boards", "wall", []),
        "_boards_c": room(poly((70, 48), (92, 64), (70, 81), (48, 64)), "planks", "wall", []),
        "_hole1": room(lobes((45, 78, 5, 4)), "night", "wall", []), "_hole2": room(lobes((96, 49, 5, 4)), "night", "wall", []),
        "The Foot of the Stair": room(poly((40, 0), (102, 0), (98, 12), (84, 19), (56, 18), (43, 11)), "rock", "wall"),
    },
    links=[([(70, 112), (70, 92)], 9, "planks"), ([(70, 34), (70, 12)], 9, "stair"), ([(28, 64), (0, 64)], 9, "boards"),
           ([(112, 64), (139, 64)], 9, "boards"), ([(92, 80), (112, 112), (139, 112)], 9, "boards"), ([(70, 8), (70, 0)], 9, "stair"),
           ([(70, 122), (70, 129)], 9, "planks")],
    floors={**NIGHT, "iron": (FG + "mu_granite", .46), "iron_lit": (FG + "mu_granite", .66), "planks": (G + "na_ledge_planks", .74), "boards": (G + "na_ledge_planks", .52),
            "rock": (FG + "mu_scab_crust", .78), "stair": (G + "mu_sacred_flags", .62)},
    walls={"wall": (G + "mu_red_cliff", .34)}, solid_floors=("night", "mist", "iron", "iron_lit"),
    bosses=[(70, 62, "The Lift-Warden")], final="The Lift-Warden", chests=[(94, 9)],
    packs=[(60, [(70, 100, "Risen Bluff-Guard"), (66, 103, "Chain-Fed Hound"), (74, 103, "Chain-Fed Hound"), (70, 105, "Risen Bluff-Guard")]),
           (60, [(38, 64, "Lift-Winder"), (35, 60, "Risen Bluff-Guard"), (35, 68, "Chain-Fed Hound")]),
           (60, [(103, 64, "Lift-Winder"), (106, 60, "Risen Bluff-Guard"), (106, 68, "Risen Bluff-Guard")])],
    edge=[("na_chain_heap", 3), ("na_beam_stack", 3), ("na_anchor_rope", 3), ("ft_broken_horns", 3), ("na_iron_cage", 4)], bits=[("mu_bone_scatter", 2), ("na_covered_body", 2), ("mu_spear_shield", 3)],
    dressing=[
        ("ft_winch_house", 70, 40, 8, P), ("ft_counterweight", 52, 50, 6, P), ("ft_counterweight", 89, 79, 6, P),
        ("na_chain_pillar", 30, 60, 8, P), ("na_chain_pillar", 110, 60, 8, P), ("na_cable_winch", 40, 58, 4, P), ("na_cable_winch", 101, 72, 4, P),
        ("fb_banner_upside", 61, 113, 6, P), ("fb_banner_upside", 79, 113, 6, P), ("fb_totem_wrong_a", 57, 16, 9, P), ("fb_totem_wrong_b", 83, 16, 9, P), ("fb_tent_shut", 92, 8, 7, P), ("ft_broken_horns", 63, 122, 4, P),
        ("na_barrel_brazier", 57, 43, 4, P), ("na_barrel_brazier", 83, 43, 4, P), ("na_barrel_brazier", 57, 86, 4, P), ("na_barrel_brazier", 83, 86, 4, P),
        ("na_iron_cage", 78, 34, 5, P), ("na_iron_cage", 62, 95, 5, P), ("ft_empty_rack", 78, 94, 4, P),
        ("ft_fallen_lift", 78, 87, 6, P), ("na_chain_heap", 34, 72, 3, P), ("na_covered_body", 88, 47, 3, P), ("mu_spear_shield", 50, 84, 3, P),
        # the stair, and what's been hung either side of it for anybody coming up
        ("na_dark_brazier", 62, 17, 5, P), ("na_dark_brazier", 78, 17, 5, P), ("na_great_hook", 50, 10, 7, P), ("na_mask_post", 60, 5, 7, P), ("na_mask_post", 80, 5, 7, P)])

# ------------------------------------------------------------------------------------------------- the Hunter Rise
#: the hide: tail at the bottom, a hind leg out each side, the belly, the shoulders with a foreleg each side, the neck and the
#: head at the top. (90, 191) is the tip of the tail
_RIGHT = [(94, 190), (95, 172), (99, 160), (116, 158), (134, 170), (150, 174), (156, 166), (146, 154), (130, 144), (126, 132), (124, 120), (112, 112),
          (113, 104), (126, 98), (142, 92), (160, 92), (168, 84), (160, 76), (140, 76), (124, 72), (114, 62), (105, 54), (106, 46), (118, 40), (121, 31),
          (115, 21), (109, 12), (101, 5)]
_mir = lambda p, k=0: (180 - p[0] + k, p[1])
#: it isn't even: the left side's been pulled harder than the right
_LEFT = [(86, 190), (85, 172), (80, 161), (62, 160), (48, 172), (34, 182), (24, 176), (32, 160), (46, 148), (52, 134), (56, 121), (68, 112),
         (67, 104), (54, 98), (38, 90), (20, 86), (12, 76), (20, 68), (42, 72), (56, 71), (66, 62), (75, 54), (74, 46), (62, 40), (59, 31), (65, 21), (71, 12), (79, 5)]
_HIDE = poly(*(_RIGHT + _LEFT[::-1]))


def _grown(pts, cx, cy, k, add):
    out = []
    for x, y in pts:
        d = math.hypot(x - cx, y - cy) or 1
        out.append((x + (x - cx) / d * add, y + (y - cy) / d * add * k))
    return out


#: the strips it's cut into: where the bosses stand
_part = lambda y0, y1: poly(*([p for p in _RIGHT if y0 <= p[1] <= y1] + [p for p in _LEFT if y0 <= p[1] <= y1][::-1]))
_PEGS = [(151, 166), (29, 174), (163, 80), (18, 73)]
P_HUNTER = dict(
    region=REGION, slug="hunter", baked=FB + "hunter", seed=907, size=(182, 196), door=(90, 195), start=(90, 190), desc=DESC[HUNTER],
    rooms={
        "_under_night": room(rect(0, 0, 181, 195), "night", "wall", []),
        "_under_mist": room(lobes((36, 130, 30, 20), (150, 122, 32, 20), (30, 30, 26, 18), (154, 28, 26, 16)), "mist", "wall", []),
        "_under_rock": room(poly(*(_grown(_RIGHT, 90, 100, .5, 5) + _grown(_LEFT, 90, 100, .5, 5)[::-1])), "raw", "wall", []),
        # its horns, still on, and the lines it's pegged out with
        "_under_hw": room(poly((66, 42), (48, 41), (34, 33), (27, 20), (28, 5), (33, 18), (41, 27), (52, 32), (64, 33)), "horn", "wall", []),
        "_under_he": room(poly((114, 42), (132, 41), (146, 33), (153, 20), (152, 5), (147, 18), (139, 27), (128, 32), (116, 33)), "horn", "wall", []),
        **{f"_under_line{i}": room(_band(*q, 3), "chain", "wall", []) for i, q in enumerate(((152, 172, 181, 192), (152, 168, 181, 160), (28, 178, 2, 195), (26, 174, 0, 164),
            (166, 84, 181, 96), (164, 82, 181, 66), (16, 78, 0, 92), (18, 74, 0, 58), (130, 145, 181, 128), (50, 147, 0, 132)))},
        "The Tail": room(_part(156, 192), "hide", "wall"),
        "The Belly": room(_part(112, 172), "hide", "wall"),
        "The Shoulders": room(_part(60, 104), "hide", "wall"),
        "The Neck": room(_part(45, 64), "hide", "wall"),
        "The Head": room(_part(4, 47), "hide", "wall"),
        # the stripe down its back, and the raw places
        "_back": room(poly((86, 172), (94, 172), (97, 140), (94, 108), (98, 80), (95, 44), (85, 44), (82, 80), (86, 108), (83, 140)), "mane", "wall", []),
        "_raw1": room(lobes((70, 146, 9, 6), (112, 132, 8, 7)), "raw", "wall", []), "_raw2": room(lobes((58, 84, 9, 6), (128, 84, 10, 6)), "raw", "wall", []),
        # it's torn right across the middle, and they've stitched it
        "_tear_w": room(poly((52, 104), (80, 107), (80, 110), (54, 115)), "night", "wall", []),
        "_tear_e": room(poly((128, 102), (100, 107), (100, 110), (126, 116)), "night", "wall", []),
        # the tanning pits
        "_pit1": room(lobes((66, 92, 6, 4)), "acid", "wall", []), "_pit2": room(lobes((112, 92, 6, 4)), "acid", "wall", []),
        "_pit3": room(lobes((66, 74, 5, 3)), "acid", "wall", []), "_pit4": room(lobes((114, 75, 5, 3)), "acid", "wall", []),
        "_eye_w": room(lobes((73, 31, 4, 3)), "night", "wall", []), "_eye_e": room(lobes((107, 31, 4, 3)), "night", "wall", []),
        "_nose_w": room(lobes((84, 9, 2, 2)), "night", "wall", []), "_nose_e": room(lobes((96, 9, 2, 2)), "night", "wall", []),
        # the fur's rubbed off in places and matted in others
        "_fur1": room(poly((30, 164), (46, 152), (56, 158), (40, 174), (30, 178)), "matted", "wall", []), "_fur2": room(poly((128, 150), (150, 160), (148, 170), (124, 160)), "matted", "wall", []),
        "_fur3": room(poly((20, 72), (44, 76), (46, 90), (24, 84)), "matted", "wall", []), "_fur4": room(poly((136, 80), (160, 80), (160, 90), (134, 90)), "matted", "wall", []),
        "_fur5": room(poly((60, 120), (80, 116), (76, 130), (58, 130)), "matted", "wall", []), "_fur6": room(poly((102, 148), (122, 146), (118, 156), (100, 158)), "matted", "wall", []),
    },
    links=[([(90, 184), (90, 195)], 7, "hide"), ([(90, 122), (90, 96)], 11, "seam"), ([(90, 62), (90, 40)], 11, "mane")],
    floors={**NIGHT, "hide": (G + "na_practice_sand", .86), "matted": (G + "mu_hide_matted", .72), "horn": (G + "na_camp_earth", .82), "chain": (G + "na_chain_furrow", .62), "mane": (G + "mu_black_grass", .92), "raw": (FG + "mu_crimson_coral", .50), "acid": (FG + "mu_mottled_crust", .95),
            "seam": (FG + "mu_thread_mesh", .72)},
    walls={"wall": (G + "mu_red_cliff", .34)}, solid_floors=("night", "mist", "acid", "horn", "chain"), glows=[("acid", (190, 200, 70), 2.6, .34)],
    bosses=[(90, 138, "The Hungering Pack"), (90, 82, "Skorrag the Tanner"), (90, 24, "Nahari, the Huntress Who Rises")],
    final="Nahari, the Huntress Who Rises", chests=[(150, 168), (30, 176), (162, 84), (18, 77)],
    packs=[(60, [(90, 170, "Trophy Stalker"), (86, 173, "Trophy Stalker"), (94, 173, "Trophy Stalker"), (90, 176, "Risen Huntsman")]),
           (60, [(128, 160, "Hide-Laden Kodo"), (132, 164, "Risen Huntsman"), (124, 164, "Tanner's Flayer")]),
           (60, [(54, 162, "Trophy Stalker"), (50, 166, "Risen Huntsman"), (58, 166, "Risen Huntsman"), (48, 160, "Trophy Stalker")]),
           (60, [(90, 104, "Tanner's Flayer"), (86, 107, "Tanner's Flayer"), (94, 107, "Trophy Stalker")]),
           (60, [(140, 84, "Hide-Laden Kodo"), (144, 80, "Tanner's Flayer"), (144, 88, "Tanner's Flayer")]),
           (60, [(38, 80, "Tanner's Flayer"), (34, 76, "Risen Huntsman"), (34, 84, "Trophy Stalker"), (42, 84, "Trophy Stalker")]),
           (60, [(90, 52, "Risen Huntsman"), (86, 49, "Trophy Stalker"), (94, 49, "Trophy Stalker"), (90, 47, "Hide-Laden Kodo")])],
    edge=[("mu_torn_hide_heap", 3), ("mu_boar_skull_spike", 5), ("mu_hide_frame", 5), ("mu_pm_weapon_heap", 3), ("mu_kodo_skull", 3)], bits=[("mu_bone_scatter", 2), ("mu_black_grass_tuft", 2)],
    dressing=[("na_shackle_stake", x, y, 5, P) for x, y in _PEGS] + [
        # the tail: what you walk in past
        ("na_mask_post", 84, 182, 6, P), ("na_mask_post", 96, 182, 6, P), ("mu_boar_skull_spike", 82, 168, 6, P), ("mu_boar_skull_spike", 98, 168, 6, P),
        # the belly, where the Pack's been eating
        ("mu_kodo_ribcage", 68, 132, 7, P), ("mu_kodo_ribcage", 114, 148, 7, P), ("mu_sinew_bone_heap", 74, 154, 5, P), ("mu_sinew_bone_heap", 108, 122, 5, P),
        ("mu_strider_skeleton", 62, 142, 6, P), ("mu_kodo_skull", 104, 154, 4, P), ("mu_fused_kodo", 120, 136, 6, P), ("na_sorted_bones", 78, 122, 4, P),
        ("mu_pm_snare", 40, 168, 6, P), ("mu_pm_snare", 142, 162, 6, P), ("na_burnt_targets", 34, 166, 5, P), ("mu_pm_cold_fire", 136, 170, 4, P),
        # the shoulders: his workshop
        ("mu_hide_frame", 74, 68, 7, P), ("mu_hide_frame", 106, 68, 7, P), ("mu_qb_hide_rack", 56, 78, 7, P), ("mu_qb_hide_rack", 126, 78, 7, P),
        ("na_tool_table", 78, 78, 4, P), ("na_nurse_rock", 103, 78, 4, P), ("mu_torn_hide_heap", 60, 96, 4, P), ("mu_torn_hide_heap", 120, 96, 4, P),
        ("mu_hide_frame", 48, 80, 6, P), ("mu_hide_frame", 134, 78, 6, P), ("mu_qb_slop_trough", 76, 97, 4, P), ("mu_qb_slop_trough", 104, 97, 4, P),
        ("na_dark_brazier", 80, 66, 5, P), ("na_dark_brazier", 100, 66, 5, P), ("fb_lodge_shut", 152, 80, 9, P), ("fb_tent_upside", 28, 73, 8, P), ("fb_tent_shut", 140, 160, 8, P), ("fb_lodge_upside", 42, 162, 8, P),
        ("fb_totem_wrong_a", 72, 124, 9, P), ("fb_totem_wrong_b", 108, 158, 8, P),
        # the neck, and her trophies round the head, all of them looking at you
        ("mu_boar_skull_spike", 81, 56, 6, P), ("mu_boar_skull_spike", 99, 56, 6, P),
        ("na_hooked_dummy", 74, 22, 7, P), ("na_hooked_dummy", 106, 22, 7, P), ("na_hooked_dummy", 78, 40, 7, P), ("na_hooked_dummy", 102, 40, 7, P),
        ("na_hooked_dummy", 79, 13, 7, P), ("na_hooked_dummy", 101, 13, 7, P), ("fb_hall", 90, 13, 13, P), ("na_dark_brazier", 66, 38, 5, P), ("na_dark_brazier", 114, 38, 5, P)])

# ------------------------------------------------------------------------------------------------- the Spirit Rise
def _almond(cx, cy, rx, ry, n=22, tilt=0.0):
    """An eye: two arcs that meet at a corner each side."""
    top = [(cx + rx * t, cy - ry * (1 - abs(t) ** 1.8) + tilt * t) for t in (-1 + 2 * i / n for i in range(n + 1))]
    bot = [(cx + rx * t, cy + ry * (1 - abs(t) ** 1.8) + tilt * t) for t in (1 - 2 * i / n for i in range(n + 1))]
    return poly(*(top + bot[1:-1]))


def _vein(x0, y0, x1, y1, w):
    """A red vein: thick at the corner of the eye and gone by the time it gets to the iris."""
    dx, dy = x1 - x0, y1 - y0
    d = math.hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    mx, my = (x0 + x1) / 2 + nx * 2.2, (y0 + y1) / 2 + ny * 2.2
    return poly((x0 + nx * w, y0 + ny * w), (mx + nx * w * .6, my + ny * w * .6), (x1, y1), (mx - nx * w * .6, my - ny * w * .6), (x0 - nx * w, y0 - ny * w))


EX, EY = 85, 92
_VEINS = [(14, 92, 58, 84, 2.2), (20, 97, 60, 100, 1.6), (34, 76, 64, 78, 1.4), (156, 92, 112, 84, 2.2), (150, 97, 110, 101, 1.6), (136, 77, 106, 78, 1.4),
          (40, 110, 66, 104, 1.4), (130, 110, 104, 104, 1.4)]
_LASH = [(24, 72, 10, 58), (42, 63, 34, 46), (128, 63, 136, 46), (146, 72, 160, 58)]
P_SPIRIT = dict(
    region=REGION, slug="spirit", baked=FB + "spirit", seed=911, size=(172, 198), door=(85, 0), start=(85, 6), desc=DESC[SPIRIT],
    rooms={
        "_under_night": room(rect(0, 0, 171, 197), "night", "wall", []),
        "_under_mist": room(lobes((26, 150, 24, 26), (148, 152, 22, 26), (22, 24, 20, 14), (150, 24, 20, 14)), "mist", "wall", []),
        # the rim the pool's sunk in, and the lashes: old bridge posts, still stood round the edge
        "_under_rim": room(_almond(EX, EY, 84, 39), "rock", "wall", []),
        **{f"_under_lash{i}": room(_band(*q, 6), "rock", "wall", []) for i, q in enumerate(_LASH)},
        "The Brow": room(poly((44, 6), (62, 1), (108, 1), (126, 6), (132, 20), (124, 34), (104, 42), (66, 42), (46, 34), (38, 20)), "flags", "wall"),
        "_brow_ring": room(lobes((85, 22, 19, 13)), "ash", "wall", []),
        "The Drained Pool": room(_almond(EX, EY, 76, 32), "white", "wall"),
        **{f"_vein{i}": room(_vein(*q), "vein", "wall", []) for i, q in enumerate(_VEINS)},
        "_iris2": room(lobes((EX, EY, 29, 25)), "iris_dark", "wall", []), "_iris1": room(lobes((EX, EY, 25, 21)), "iris", "wall", []),
        "The Last of the Water": room(lobes((EX, EY, 14, 12)), "pupil", "wall"),
        "The Pool of Tears": room(lobes((85, 166, 38, 23), (60, 158, 18, 14), (110, 158, 18, 14)), "silt", "wall"),
        "_tears_w": room(lobes((56, 172, 9, 7)), "tear", "wall", []), "_tears_e": room(lobes((114, 172, 9, 7)), "tear", "wall", []), "_tears_s": room(lobes((85, 186, 14, 4)), "tear", "wall", []),
    },
    links=[([(85, 38), (85, 66)], 11, "flags"),
           # the tears: three of them, and they all run the same way
           ([(85, 116), (84, 130), (86, 146)], 11, "track"), ([(52, 112), (47, 128), (52, 146), (60, 156)], 8, "track"), ([(118, 112), (124, 128), (119, 146), (110, 156)], 8, "track"),
           ([(85, 6), (85, 0)], 9, "flags")],
    floors={**NIGHT, "rock": (FG + "mu_red_sandstone", .46), "flags": (G + "mu_sacred_flags", .66), "ash": (G + "mu_pyre_ash", .82), "white": (G + "na_camp_earth", .86),
            "vein": (FG + "mu_crimson_coral", .74), "iris": ("azshara/ground/az_arcane_water", .50), "iris_dark": ("azshara/ground/az_arcane_water", .24),
            "pupil": (G + "mu_black_rot", .56), "track": ("azshara/ground/az_arcane_water", .34), "silt": (G + "mu_foul_mud", .92), "tear": ("azshara/ground/az_arcane_water", .40)},
    walls={"wall": (G + "mu_red_cliff", .34)}, solid_floors=("night", "mist", "tear"),
    glows=[("iris", (60, 140, 200), 3.0, .26), ("track", (60, 130, 190), 2.0, .18), ("tear", (60, 130, 190), 2.6, .26)],
    bosses=[(85, 22, "Oroken, the Strung Shaman"), (EX, EY, "The Vision-Drinker"), (85, 168, "The Mourning Mother")], final="The Mourning Mother",
    chests=[(122, 14), (18, 92), (153, 92), (62, 184)],
    packs=[(60, [(85, 52, "Strung Wailer"), (81, 55, "Strung Wailer"), (89, 55, "Strung Wailer")]),
           (60, [(46, 90, "Drowned Seer"), (42, 86, "Pool Crawler"), (42, 94, "Pool Crawler"), (38, 90, "Drowned Seer")]),
           (60, [(126, 90, "Mourner-in-Chains"), (130, 86, "Drowned Seer"), (130, 94, "Pool Crawler")]),
           (60, [(85, 132, "Mourner-in-Chains"), (81, 136, "Strung Wailer"), (89, 136, "Strung Wailer")]),
           (60, [(49, 134, "Pool Crawler"), (47, 138, "Pool Crawler"), (52, 138, "Drowned Seer")])],
    edge=[("mu_handprint_marker", 5), ("mu_rr_cairn_pulled", 4), ("mu_rr_offering_ring", 4), ("na_mask_pile", 3), ("mu_rr_fallen_totem", 4), ("fb_totem_wrong_b", 7)], bits=[("mu_bone_scatter", 2), ("na_sorted_bones", 2), ("mu_scab", 2)],
    dressing=[
        # the brow: the spirit lodges, back in their places, more or less
        ("fb_lodge_upside", 58, 16, 10, P), ("fb_tent_hourglass", 114, 18, 12, P), ("fb_tent_shut", 52, 28, 8, P), ("fb_tent_upside", 118, 32, 8, P), ("fb_lodge_shut", 68, 9, 9, P),
        ("na_chained_spirit_totem", 72, 16, 8, P), ("na_chained_spirit_totem", 98, 16, 8, P), ("na_chained_spirit_totem", 72, 32, 8, P), ("na_chained_spirit_totem", 98, 32, 8, P),
        ("fb_totem_wrong_a", 77, 40, 9, P), ("fb_totem_wrong_b", 93, 40, 9, P), ("na_candle_ring", 104, 8, 4, P),
        # the pool: what was at the bottom of it all along
        ("mu_kodo_ribcage", 40, 104, 7, P), ("na_sorted_bones", 58, 76, 4, P), ("na_mask_pile", 114, 76, 4, P), ("mu_rr_offering_ring", 132, 104, 5, P), ("mu_handprint_marker", 28, 86, 6, P),
        ("mu_handprint_marker", 143, 86, 6, P), ("mu_orb_growth", 62, 110, 5, P), ("mu_orb_growth", 109, 110, 5, P), ("mu_rr_standing_stone", 52, 82, 6, P), ("mu_rr_standing_stone", 119, 82, 6, P),
        # hers: everybody she's kept, tucked in
        ("na_clothes_nest", 58, 152, 4, P), ("na_clothes_nest", 112, 152, 4, P), ("na_covered_body", 70, 180, 3, P), ("na_covered_body", 100, 180, 3, P), ("na_covered_body", 48, 160, 3, P),
        ("na_covered_body", 122, 160, 3, P), ("na_candle_ring", 74, 152, 4, P), ("na_candle_ring", 97, 152, 4, P), ("na_old_backpack", 66, 176, 3, P), ("na_child_shield", 104, 175, 3, P), ("fb_lodge_down", 68, 182, 7, P)])

# ------------------------------------------------------------------------------------------------- the Elder Rise
TX, WY = 90, 118


def _limb(*pts):
    """A branch or a root: (x, y, half width) down its length."""
    left, right = [], []
    for i, (x, y, w) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        left.append((x - dy / d * w, y + dx / d * w))
        right.append((x + dy / d * w, y - dx / d * w))
    return poly(*(left + right[::-1]))


_ROOTS = [((90, 158, 9), (62, 168, 7), (40, 180, 6), (20, 180, 5), (8, 188, 2)), ((92, 158, 9), (118, 166, 7), (140, 178, 6), (160, 176, 5), (173, 184, 2)),
          ((84, 164, 7), (72, 182, 5), (58, 194, 3)), ((98, 164, 7), (112, 184, 5), (124, 195, 3))]
_BRANCHES = [((82, 78, 9), (58, 72, 7), (36, 74, 6), (18, 66, 5), (10, 54, 2)), ((98, 78, 9), (122, 70, 7), (144, 74, 6), (162, 64, 5), (172, 52, 2)),
             ((84, 66, 8), (64, 50, 6), (46, 40, 6), (32, 22, 5), (28, 8, 2)), ((96, 66, 8), (116, 50, 6), (136, 42, 6), (150, 24, 5), (154, 10, 2))]
_SPOKE = [_band(TX, WY, TX + 24 * math.sin(math.radians(a)), WY - 24 * math.cos(math.radians(a)), 3.4) for a in range(0, 360, 45)]
P_ELDER = dict(
    region=REGION, slug="elder", baked=FB + "elder", seed=919, size=(182, 200), door=(90, 199), start=(90, 193), desc=DESC[ELDER],
    rooms={
        "_under_night": room(rect(0, 0, 181, 199), "night", "wall", []),
        "_under_mist": room(lobes((32, 128, 30, 24), (150, 126, 30, 24), (90, 6, 40, 10)), "mist", "wall", []),
        # bark round the outside of everything, and the wood inside it
        **{f"_under_bark{i}": room(_limb(*[(x, y, w + 2.4) for x, y, w in q]), "bark", "wall", []) for i, q in enumerate(_ROOTS + _BRANCHES)},
        "_under_barkt": room(poly((70, 164), (61, 142), (58, 118), (62, 94), (70, 78), (74, 60), (70, 30), (110, 30), (106, 60), (110, 78), (118, 94), (122, 118), (119, 142), (110, 164)), "bark", "wall", []),
        **{f"_under_root{i}": room(_limb(*q), "wood", "wall", []) for i, q in enumerate(_ROOTS)},
        **{f"_under_branch{i}": room(_limb(*q), "wood", "wall", []) for i, q in enumerate(_BRANCHES)},
        "The Bole": room(lobes((90, 160, 25, 16)), "moss", "wall"),
        "The Wheelhouse": room(lobes((TX, WY, 28, 28)), "wood_dark", "wall"),
        "_rim": room(lobes((TX, WY, 25, 25)), "iron", "wall", []), "_rim2": room(lobes((TX, WY, 22, 22)), "grate", "wall", []),
        **{f"_spoke{i}": room(p, "iron", "wall", []) for i, p in enumerate(_SPOKE)}, "_hub": room(lobes((TX, WY, 7, 7)), "iron", "wall", []),
        "The Heartwood": room(poly((78, 92), (102, 92), (101, 72), (99, 52), (81, 52), (79, 72)), "wood", "wall"),
        # the crown's one great bud, and it hasn't opened
        "_under_sepal_w": room(poly((82, 60), (62, 54), (50, 38), (48, 20), (62, 32), (74, 44)), "leaf", "wall", []), "_under_sepal_e": room(poly((98, 60), (118, 54), (130, 38), (132, 20), (118, 32), (106, 44)), "leaf", "wall", []),
        "The Crown": room(poly((90, 2), (100, 9), (112, 20), (119, 34), (115, 48), (102, 57), (78, 57), (65, 48), (61, 34), (68, 20), (80, 9)), "bloom", "wall"),
        "_petal1": room(poly((90, 3), (97, 20), (97, 40), (92, 56), (88, 56), (83, 40), (83, 20)), "petal", "wall", []),
        "_petal2": room(poly((74, 16), (70, 32), (74, 48), (68, 44), (64, 32)), "petal", "wall", []), "_petal3": room(poly((106, 16), (110, 32), (106, 48), (112, 44), (116, 32)), "petal", "wall", []),
    },
    links=[([(90, 170), (90, 199)], 9, "wood"), ([(90, 150), (90, 140)], 11, "wood"), ([(90, 98), (90, 86)], 11, "wood"), ([(90, 58), (90, 50)], 11, "wood"),
           ([(82, 160), (64, 167), (42, 179)], 7, "wood"), ([(98, 160), (116, 165), (138, 177)], 7, "wood"), ([(84, 78), (58, 72), (36, 73)], 7, "wood"), ([(96, 78), (122, 70), (144, 73)], 7, "wood"),
           ([(80, 66), (64, 50), (47, 41)], 7, "wood"), ([(100, 66), (116, 50), (135, 43)], 7, "wood")],
    floors={**NIGHT, "bark": (G + "mu_burial_torn", .34), "wood": (G + "na_practice_sand", .60), "wood_dark": (G + "na_orchard_earth", .62), "moss": (G + "mu_wine_grass", .80),
            "iron": (FG + "mu_granite", .58), "grate": (FG + "na_pit_grate", .74), "bloom": (FG + "mu_pod_fungus", .62), "petal": (FG + "na_pit_membrane", .62), "leaf": (G + "mu_wine_grass", .66)},
    walls={"wall": (G + "mu_red_cliff", .34)}, solid_floors=("night", "mist"),
    bosses=[(90, 160, "The Choir of Elders"), (TX, WY, "The Ancestor-Engine"), (90, 32, "Neyani Gloomwalker, the Unbloomed")], final="Neyani Gloomwalker, the Unbloomed",
    chests=[(20, 180), (160, 176), (20, 67), (150, 26)],
    packs=[(60, [(90, 184, "Rootbound Elder"), (86, 187, "Grasping Root"), (94, 187, "Grasping Root")]),
           (60, [(46, 176, "Heartwood Hulk"), (42, 180, "Grasping Root"), (50, 174, "Rootbound Elder")]),
           (60, [(134, 174, "Grasping Root"), (138, 178, "Grasping Root"), (130, 172, "Rootbound Elder"), (142, 177, "Grasping Root")]),
           (60, [(90, 146, "Wheel-Hand"), (86, 148, "Wheel-Hand"), (94, 148, "Rootbound Elder")]),
           (60, [(90, 74, "Heartwood Hulk"), (86, 77, "Rootbound Elder"), (94, 77, "Rootbound Elder")]),
           (60, [(40, 74, "Wheel-Hand"), (44, 71, "Grasping Root"), (36, 76, "Grasping Root")]),
           (60, [(140, 73, "Heartwood Hulk"), (144, 76, "Grasping Root"), (136, 70, "Rootbound Elder")])],
    edge=[("mu_sinew_roots", 4), ("mu_tendril_tree", 6), ("mu_fungal_rot", 4), ("mu_bone_thorn_bush", 4), ("mu_floating_roots", 4), ("na_bundle_sapling", 5), ("mu_fungal_stalk", 5)], bits=[("mu_black_grass_tuft", 2), ("mu_crimson_reeds", 3), ("mu_bone_scatter", 2)],
    dressing=[
        # every lodge on the rise, still hanging where the tree had it
        ("fb_lodge_upside", 14, 62, 10, False), ("fb_tent_upside", 38, 80, 9, False), ("fb_lodge_upside", 166, 62, 10, False), ("fb_tent_upside", 126, 78, 9, False),
        ("fb_tent_upside", 32, 24, 9, False), ("fb_lodge_upside", 48, 48, 9, False), ("fb_tent_upside", 134, 49, 9, False), ("fb_lodge_upside", 150, 22, 10, False),
        ("fb_lodge_down", 34, 178, 8, P), ("fb_lodge_shut", 120, 171, 9, P),
        # the bole, where the four of them sit
        ("mu_sinew_roots", 72, 154, 6, P), ("mu_sinew_roots", 108, 154, 6, P), ("na_register_stone", 74, 168, 4, P), ("fb_totem_wrong_b", 106, 169, 8, P), ("na_candle_ring", 82, 171, 4, P),
        ("mu_tendril_tree", 57, 165, 7, P), ("na_bone_altar", 97, 172, 4, P),
        # the wheelhouse
        ("na_pit_winch", 66, 106, 6, P), ("na_pit_winch", 114, 106, 6, P), ("na_cable_winch", 68, 134, 5, P), ("na_cable_winch", 112, 134, 5, P), ("na_tool_table", 72, 97, 4, P), ("na_chain_heap", 108, 97, 4, P),
        ("na_dark_brazier", 64, 120, 5, P), ("na_dark_brazier", 116, 120, 5, P), ("na_beam_stack", 78, 142, 4, P),
        # the crown, and nothing on it's opened
        ("na_closed_pod", 70, 28, 5, P), ("na_closed_pod", 110, 28, 5, P), ("na_closed_pod", 66, 42, 5, P), ("na_closed_pod", 114, 42, 5, P), ("na_closed_pod", 76, 20, 5, P), ("na_closed_pod", 104, 20, 5, P),
        ("na_pod_cluster", 90, 13, 5, P), ("na_bundle_tree", 74, 48, 7, P), ("na_bundle_tree", 106, 48, 7, P)])

# ------------------------------------------------------------------------------------------------- the High Rise
def _rib(side, y, reach, drop):
    """A beam that comes in from the wall and curves down like a rib. side: -1 from the left, 1 from the right."""
    x0 = 80 + side * 47
    pts = [(x0, y - 2.6), (80 + side * 32, y - 3.4), (80 + side * reach, y + drop - 1.0), (80 + side * (reach - .5), y + drop + .8), (80 + side * 32, y + 2.0), (x0, y + 2.6)]
    return poly(*pts)


_RIBS = [(s, y) for y in (76, 88, 100, 112) for s in (-1, 1)]
_RING = ring(80, 166, 41, 26, 10, 18)
P_HIGH = dict(
    region=REGION, slug="high", baked=FB + "high", seed=929, size=(162, 210), door=(80, 209), start=(80, 203), more_doors=[(80, 0)], desc=DESC[HIGH],
    rooms={
        "_under_night": room(rect(0, 0, 161, 209), "night", "wall", []),
        "_under_mist": room(lobes((16, 132, 16, 24), (146, 130, 16, 24), (18, 24, 18, 22), (144, 24, 18, 22)), "mist", "wall", []),
        "_under_table": room(lobes((80, 166, 58, 39)), "rock", "wall", []),
        "The Middle of the City": room(lobes((80, 166, 53, 34)), "flags", "wall"),
        "_green": room(lobes((80, 166, 31, 18)), "grass", "wall", []), "_court": room(lobes((80, 166, 15, 10)), "ash", "wall", []),
        # the great lodge: canvas on the outside, and the beams come in
        "_under_skin": room(poly((56, 126), (34, 118), (28, 96), (32, 74), (46, 64), (114, 64), (128, 74), (132, 96), (126, 118), (104, 126)), "skin", "wall", []),
        "The Great Lodge": room(poly((58, 122), (40, 114), (34, 96), (38, 78), (50, 69), (110, 69), (122, 78), (126, 96), (120, 114), (102, 122)), "planks", "wall"),
        "_rug": room(rect(73, 70, 87, 122), "gut", "wall", []),
        **{f"_rib{i}": room(_rib(s, y, 19, 5), "bone", "wall", []) for i, (s, y) in enumerate(_RIBS)},
        # hers: six-sided, very tidy
        "_under_tidy": room(poly((80, 8), (118, 20), (122, 44), (80, 60), (38, 44), (42, 20)), "rock", "wall", []),
        "The Hanging Hall": room(poly((80, 12), (114, 23), (117, 42), (80, 55), (43, 42), (46, 23)), "scab", "wall"),
        "_drain": room(lobes((80, 34, 15, 10)), "grate", "wall", []),
        "The Last Stair": room(rect(73, 0, 87, 14), "stair", "wall"),
    },
    links=[([(80, 194), (80, 209)], 11, "flags"), ([(80, 140), (80, 118)], 13, "gut"), ([(80, 72), (80, 48)], 11, "gut"), ([(80, 18), (80, 0)], 9, "stair")],
    floors={**NIGHT, "rock": (FG + "mu_red_sandstone", .46), "flags": (G + "mu_village_flags", .72), "grass": (G + "mu_red_grass", .60), "ash": (G + "mu_pyre_ash", .78), "skin": (FG + "mu_crimson_coral", .46),
            "planks": (G + "na_ledge_planks", .50), "gut": (FG + "mu_thread_mesh", .56), "bone": (G + "na_camp_earth", .66), "scab": (FG + "mu_scab_crust", .62), "grate": (FG + "na_pit_grate", .80), "stair": (G + "mu_sacred_flags", .50)},
    walls={"wall": (G + "mu_red_cliff", .34)}, solid_floors=("night", "mist", "bone"),
    bosses=[(80, 172, "The Totem of Mouths"), (80, 94, "Vorghast, the Butcher of the Bluff"), (80, 34, "Ixaveth, Mother of Hooks")], final="Ixaveth, Mother of Hooks",
    chests=[(34, 162), (46, 96), (115, 96), (106, 27)],
    packs=[(60, [(80, 196, "Chieftain's Guard"), (76, 199, "Chieftain's Guard"), (84, 199, "Chieftain's Guard")]),
           (60, [(48, 176, "Rack Brute"), (44, 172, "Butcher's Boy"), (52, 180, "Butcher's Boy")]),
           (60, [(112, 176, "Chieftain's Guard"), (116, 172, "Chieftain's Guard"), (108, 180, "Hook Novice")]),
           (60, [(80, 130, "Butcher's Boy"), (76, 133, "Butcher's Boy"), (84, 133, "Butcher's Boy"), (80, 135, "Rack Brute")]),
           (60, [(80, 62, "Hook Novice"), (76, 64, "Hook Novice"), (84, 64, "Rack Brute")])],
    edge=[("na_shackle_stake", 4), ("mu_qb_bone_heap", 3), ("na_mask_post", 6), ("fb_banner_upside", 5), ("na_abandoned_goods", 3), ("fb_totem_wrong_a", 8)], bits=[("mu_bone_scatter", 2), ("mu_scab", 2), ("na_covered_body", 2)],
    dressing=[
        ("fb_great_totem_wrong", 80, 157, 19, P),
        # the ring of tents, the way you remember it from a long way off
        *[(k, x, y, h, P) for (x, y), (k, h) in zip(_RING, (("fb_tent_shut", 9), ("fb_tent_upside", 9), ("fb_tent_stack", 17), ("fb_lodge_shut", 10), ("fb_tent_hourglass", 13), ("fb_tent_upside", 9),
                                                          ("fb_lodge_upside", 10), ("fb_tent_shut", 9), ("fb_lodge_shut", 10), ("fb_tent_hourglass", 13))) if not 70 < x < 90],
        ("fb_cookfire_cold", 60, 156, 5, P), ("fb_banner_upside", 66, 146, 6, P), ("fb_banner_upside", 92, 142, 6, P), ("fb_cookfire_cold", 101, 157, 5, P),
        # the great lodge: his kitchen
        ("mu_qb_chopping_stump", 66, 82, 5, P), ("mu_qb_chopping_stump", 94, 106, 5, P), ("ft_empty_rack", 58, 106, 5, P), ("ft_empty_rack", 102, 82, 5, P), ("mu_qb_slop_trough", 56, 94, 4, P),
        ("mu_qb_slop_trough", 104, 94, 4, P), ("mu_qb_spit", 60, 118, 5, P), ("bh_horned_seat", 80, 74, 8, P), ("na_dark_brazier", 70, 72, 5, P), ("na_dark_brazier", 90, 72, 5, P),
        # hers
        *[("na_great_hook", x, y, 8, P) for x, y in ((54, 24), (68, 18), (92, 18), (106, 38), (54, 42), (66, 48), (94, 48))], ("na_birthing_frame", 50, 33, 6, P), ("na_birthing_frame", 110, 32, 6, P),
        ("na_nurse_rock", 60, 34, 4, P), ("na_register_stone", 100, 34, 4, P), ("na_candle_ring", 72, 15, 4, P), ("na_candle_ring", 89, 15, 4, P)])

# ------------------------------------------------------------------------------------------------- the Black Sun
SX, SY = 70, 66


def _corona(r0, wobble, n=72, seed=0):
    """The ring of light round it: ragged, with a few long flares."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = r0 + wobble * (math.sin(a * 5 + seed) * .5 + math.sin(a * 11 + seed * 2) * .35) + (wobble * 1.9 if i % 9 == seed % 9 else 0)
        out.append((SX + k * math.sin(a), SY - k * math.cos(a) * .97))
    return poly(*out)


P_SUN = dict(
    region=REGION, slug="sun", baked=FB + "sun", seed=937, size=(141, 140), door=(70, 139), start=(70, 133), desc=DESC[SUN],
    rooms={
        "_under_a_night": room(rect(0, 0, 140, 139), "night", "wall", []),
        "_under_b_far": room(_corona(63, 4, seed=4), "far", "wall", []),
        "_under_c_glow": room(_corona(56, 4, seed=2), "glow", "wall", []),
        "_under_d_light": room(_corona(50.5, 3, seed=5), "light", "wall", []),
        "_under_e_sun": room(lobes((SX, SY, 46, 45)), "dark", "wall", []),
        "The Black Sun": room(poly(*[(SX + (29 + 1.6 * math.sin(k * 5) + 1.2 * math.sin(k * 9)) * math.sin(k), SY - (25 + 1.4 * math.sin(k * 7)) * math.cos(k))
                                     for k in (2 * math.pi * i / 40 for i in range(40))]), "rock", "wall", []),
        "_round": room(lobes((SX, SY, 19, 16)), "flags", "wall", []), "_mid": room(lobes((SX, SY, 7, 6)), "mark", "wall", []),
    },
    links=[([(70, 86), (70, 139)], 9, "stair")],
    floors={**NIGHT, "far": (G + "na_blood_deep", .42), "glow": (G + "na_blood_shallow", 1.0), "light": (G + "na_camp_earth", 1.7), "dark": (G + "na_blood_deep", .03), "rock": (FG + "mu_scab_crust", .72),
            "flags": (G + "mu_burial_earth", .62), "mark": (G + "mu_pyre_ash", .5), "stair": (G + "mu_sacred_flags", .56)},
    walls={"wall": (G + "mu_red_cliff", .34)}, solid_floors=("night", "far", "glow", "light", "dark"), glows=[("light", (255, 214, 160), 5.0, .50)],
    bosses=[(SX, SY - 4, "Cairne Bloodhoof, Unmade")], final="Cairne Bloodhoof, Unmade", chests=[(SX, SY - 20)], packs=[], edge=[], bits=[],
    dressing=[("na_chain_pillar", 46, 60, 9, P), ("na_chain_pillar", 94, 60, 9, P), ("na_chain_heap", 52, 76, 4, P), ("na_chain_heap", 89, 77, 4, P), ("fb_banner_upside", 63, 94, 6, P),
              ("fb_banner_upside", 78, 94, 6, P)])

PLANS = {LANDING: P_LANDING, HUNTER: P_HUNTER, SPIRIT: P_SPIRIT, ELDER: P_ELDER, HIGH: P_HIGH, SUN: P_SUN}
KIT = CaveKit("fallen_bluff", PLANS)
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = {n: [spots for _lvl, spots in p["packs"]] for n, p in PLANS.items()}
build, generate = KIT.build, KIT.generate


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    return KIT.generate(name)
