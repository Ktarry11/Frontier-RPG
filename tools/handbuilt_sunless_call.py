"""
Hand-built THE SUNLESS CALL, the Tempest raid: a boat and four maps (tools/build_sunless_call.py, claude/raid_tier1_design.md).

Kyle, 13 Dec 2026: "First a boat, you fight off the chorus of nine as they try to sink the boat. then we arrive at the
edge of the whirlpool and clear trash then the boss....then we go under and fight trash, boss, trash, boss,
trash...incomplete god being summoned."

REBUILT 23 Dec 2026 (Kyle: "We can rework these raids and raid zones properly"), on the kit the rebuilt dungeons use. The
boat's the one map left alone. What you'd tell a friend about each of the rest:

  THE BOAT       the Return Voyage's raider deck, hired out of Cinderwharf for the crossing. The Chorus of Nine rise
                 round her, and the bow ladder only opens once they're dead (raids.json "doors").
  THE RIM        a crescent of reef in the open sea with the whirlpool inside it. There are five boats still going round in
                 it, one behind the other, and each one's lower down than the last.
  THE DESCENT    down the inside wall, back and forth, across two ships that have stuck in it one below the other: one
                 went down last week, and one a hundred years ago. The bottom of it is a hand, open, and you fight the Drowning Hand in the palm.
  THE FLOOR      the naga's temple, and from above it's a crown with five points. There's a statue of their god in the
                 points, and they've smashed the ones they got wrong, because not one of them has ever seen him.
  THE HUSH       Kyle, 13 Dec 2026: "One thing I'd strongly preserve is the change in atmosphere between the naga
                 summoning chamber and Tethys's domain." Nothing alive and nothing lit (world/underwater_effects
                 "sunless"). Every lamp down the causeway's out. There's one still going, right at the back, behind him.

HARD CONTRACTS (world/portal_manager.py, data/raids/raids.json "doors")
  the Ashen Reach's north jetty <-> the boat's stern (94, 35)
  the boat's bow ladder (18, 35) <-> the Rim's landing (96, 151), arrive (96, 145)
  the Rim's Lip (96, 0) <-> the Descent's top (20, 0), arrive (20, 6)
  the bottom of the Descent (76, 199) <-> the Floor's arrival (85, 0), arrive (85, 6) or back at (76, 193)
  the Floor's far end (85, 175) <-> the Hush's arrival (76, 0), arrive (76, 6) or back at (85, 169)
  the Hush's way out past the Shadow (76, 171) -> the Ashen Reach's north jetty
THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

BOAT, RIM = "The Sunless Call", "The Sunless Call: The Rim"
DESCENT, FLOOR_ = "The Sunless Call: The Descent", "The Sunless Call: The Floor"
HUSH = "The Sunless Call: The Hush"
FLOORS = (BOAT, RIM, DESCENT, FLOOR_, HUSH)
REGION = "The Ashen Reach"
SHIP = "assets/tiles/ship_props/"
SC, SEA = "assets/tiles/sunless_call/baked_", "sea/ground/"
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
def _at(cx, cy, deg, r):
    a = math.radians(deg)
    return int(round(cx + r * math.sin(a))), int(round(cy - r * math.cos(a)))


#: the whirlpool's middle, and the reef round its west side (degrees clockwise from the top)
VX, VY = 104, 78
V = lambda deg, r: _at(VX, VY, deg, r)


def _crescent(d0, d1, r0, r1, n=30):
    """The reef: thick in the middle and thinning to its two tips."""
    out, inn = [], []
    for i in range(n + 1):
        t = i / n
        fat = 0.55 + 0.45 * math.sin(math.pi * t)
        d = d0 + (d1 - d0) * t
        out.append(V(d, r0 + (r1 - r0) * fat))
        inn.append(V(d, r0))
    return poly(*out, *reversed(inn))


def _arm(d0, turn=150, r0=44, r1=7, fat=2.6, n=26):
    """One arm of the whirlpool: a ribbon of white water winding in."""
    a, b = [], []
    for i in range(n + 1):
        t = i / n
        d, rr, w = d0 + turn * t, r0 + (r1 - r0) * t, fat * math.sin(math.pi * min(1, .12 + t * .88)) + .5
        a.append(V(d, rr + w))
        b.append(V(d, rr - w))
    return poly(*a, *reversed(b))


_BOATS = [("grotto_ship_bow", 30, 40, 9), ("stv_boat_wreck", 95, 33, 7), ("pw_lepa_boat", 165, 27, 6), ("stv_rowboat", 240, 20, 5),
          ("stv_wreck_hull", 325, 13, 5)]

P_RIM = dict(
    region=REGION, slug="sunless_rim", baked=SC + "rim", seed=811, size=(180, 152), door=(96, 151), start=(96, 145), more_doors=[(96, 0)],
    desc=DESC[RIM],
    rooms={
        "_under_sea": room(rect(0, 0, 179, 151), "sea", "wall", []),
        "_under_v1": room(lobes((VX, VY, 47, 45)), "vortex1", "wall", []),
        "_under_v2": room(lobes((VX - 2, VY + 2, 36, 34)), "vortex2", "wall", []),
        "_under_v3": room(lobes((VX - 1, VY + 3, 24, 22)), "vortex3", "wall", []),
        "_under_v4": room(lobes((VX, VY + 3, 11, 10)), "vortex4", "wall", []),
        **{f"_under_a{i}": room(_arm(i * 72 + 20), "foam", "wall", []) for i in range(5)},
        **{f"_under_s{i}": room(lobes((x, y, rx, ry)), "sea2", "wall", []) for i, (x, y, rx, ry) in enumerate(((160, 30, 26, 12), (150, 126, 34, 14), (12, 20, 16, 12), (20, 142, 26, 8), (168, 80, 14, 22)))},
        "The Landing": room(lobes((96, 137, 21, 9), (84, 132, 14, 8)), "sand", "wall", []),
        "_reef": room(_crescent(186, 356, 45, 66), "reef", "wall", []),
        "The Wreck Shelf": room(lobes((40, 118, 18, 11), (28, 124, 12, 8), (50, 112, 11, 7)), "sand", "wall", []),
        "The Drum Camp": room(lobes((28, 76, 16, 11), (22, 86, 14, 9), (36, 88, 11, 7)), "pave", "wall", []),
        "The Pylon Ring": room(lobes((44, 30, 15, 10), (52, 38, 13, 8), (36, 40, 10, 6)), "pave", "wall", []),
        "The Offering Stones": room(lobes((84, 72, 9, 7)), "pave", "wall", []),
        "The Lip": room(lobes((96, 14, 21, 9), (82, 17, 11, 7), (112, 11, 11, 6)), "pave", "wall", []),
        "_tongue": room(lobes((102, 39, 11, 9)), "pave", "wall", []),
        "_mid": room(lobes((V(228, 54)[0], V(228, 54)[1], 9, 6), (V(300, 55)[0], V(300, 55)[1], 8, 7), (V(335, 53)[0], V(335, 53)[1], 9, 4)), "sand", "wall", []),
    },
    links=[([(56, 80), (84, 73)], 7, "pave"), ([(98, 20), (102, 36)], 11, "pave"), ([(84, 132), V(196, 53)], 10, "reef"),
           ([(48, 114), V(236, 54)], 10, "reef"), ([(36, 78), (54, 78)], 10, "reef"), ([(54, 36), V(312, 55)], 10, "reef"),
           ([V(350, 53), (92, 18)], 10, "reef"), ([(96, 10), (96, 0)], 7, "pave")],
    floors={"sea": ("sky/ground/sk_lake_deep", .46), "sea2": ("sky/ground/sk_lake_deep", .38), "foam": ("azshara/ground/az_arcane_water", .62), "vortex1": ("sky/ground/sk_lake_deep", .34), "vortex2": ("moonglade/ground/mg_lake_deepest", .95),
            "vortex3": ("moonglade/ground/mg_lake_deepest", .55), "vortex4": ("moonglade/ground/mg_lake_deepest", .18),
            "reef": (SEA + "sea_coral_rubble", .80), "sand": (SEA + "sea_lagoon_sand", .82), "pave": (SEA + "dc_old_paving", .92)},
    walls={"wall": (SEA + "sea_reef_rock", .62)},
    solid_floors=("sea", "sea2", "foam", "vortex1", "vortex2", "vortex3", "vortex4"),
    bosses=[(102, 38, "Tidewarden Ssarath")], final="Tidewarden Ssarath", chests=[(30, 124), (16, 70), (36, 26)],
    packs=[(60, [(40, 116, "Dragged-Down Deckhand"), (34, 114, "Dragged-Down Deckhand"), (38, 121, "Dragged-Down Deckhand"), (46, 116, "Tide Hound")]),
           (60, [(27, 80, "Sunless Myrmidon"), (23, 82, "Sunless Myrmidon"), (32, 84, "Sunless Wavecaller"), (28, 86, "Tide Hound")]),
           (60, [(*V(286, 55), "Breakwater Golem"), (*V(292, 52), "Spume Elemental"), (*V(292, 58), "Spume Elemental")]),
           (60, [(47, 34, "Sunless Myrmidon"), (43, 37, "Sunless Myrmidon"), (52, 36, "Sunless Wavecaller"), (48, 40, "Tide Hound")])],
    edge=[], bits=[],
    dressing=[(n, *V(d, r), h, "wall") for n, d, r, h in _BOATS] + [
        # the landing, and what the boat before yours left on it
        ("sea_barnacle_rock", 82, 128, 4, "core"), ("stv_wreck_bow", 110, 136, 6, "core"), ("sun_war_standard", 88, 141, 6, "core"), ("sun_war_standard", 104, 141, 6, "core"),
        # the Wreck Shelf: they've been landing the cargo and sorting it
        ("bs_crate_stack", 28, 116, 4, "core"), ("bs_crate_stack", 34, 109, 4, "core"), ("bs_barrel_cluster", 44, 109, 3, "core"), ("bs_sail_bundle", 50, 124, 3, "core"),
        ("az_wreck_prow", 30, 129, 8, "core"), ("bs_sea_chest", 42, 127, 2, "core"),
        # the Drum Camp, drums toward the water
        ("sun_tide_drum", 36, 70, 5, "core"), ("sun_tide_drum", 38, 90, 5, "core"), ("kf_naga_war_tent", 18, 72, 7, "core"), ("kf_naga_war_tent", 18, 88, 7, "core"),
        ("sun_shell_brazier", 27, 74, 5, "core"), ("sun_shell_brazier", 27, 91, 5, "core"),
        # the Pylon Ring
        *[("sun_summoning_pylon", x, y, 6, "core") for x, y in ((36, 28), (56, 28), (36, 41), (57, 41))], ("sun_pearl_totem", 46, 30, 6, "core"),
        # the Offering Stones, out over the drop
        ("sun_offering_cage", 80, 69, 5, "core"), ("sun_offering_cage", 88, 69, 5, "core"), ("sun_chained_offering", 86, 77, 4, "core"),
        # the Lip
        ("sun_chorus_dais", 96, 13, 5, False), ("sun_shell_brazier", 82, 13, 5, "core"), ("sun_shell_brazier", 110, 13, 5, "core"),
        ("sun_war_standard", 86, 20, 6, "core"), ("sun_war_standard", 107, 21, 6, "core"),
        ("sun_scale_banner", 93, 36, 5, "core"), ("sun_scale_banner", 111, 36, 5, "core"),
        ("sea_table_coral", *V(210, 58), 4, "core"), ("sea_sea_fan", *V(254, 61), 4, "core"), ("sea_barnacle_rock", *V(268, 50), 4, "core"),
        ("sea_table_coral", *V(276, 61), 4, "core"), ("sea_tube_sponges", *V(322, 58), 4, "core"), ("sea_barnacle_rock", *V(343, 56), 4, "core")])


def _hull(x0, x1, y, h, bow):
    """A ship lying on her side across the wall: a blunt stern one end, a point the other."""
    m = y + h / 2
    a, b = (x0, x1) if bow == "e" else (x1, x0)
    k = 1 if bow == "e" else -1
    return poly(*[(int(a), int(y + 3)), (int(a + 6 * k), int(y)), (int(b - 26 * k), int(y)), (int(b - 9 * k), int(y + h * .24)), (int(b), int(m)),
                  (int(b - 9 * k), int(y + h * .76)), (int(b - 26 * k), int(y + h)), (int(a + 6 * k), int(y + h)), (int(a), int(y + h - 3))])


#: the palm, and where each finger goes to
PALM = (76, 148)
_TIPS = ((26, 150), (42, 180), (76, 186), (106, 181), (124, 166))
P_DESCENT = dict(
    region=REGION, slug="sunless_descent", baked=SC + "descent", seed=823, size=(152, 200), door=(20, 0), start=(20, 6), more_doors=[(76, 199)],
    desc=DESC[DESCENT],
    rooms={
        "_under_drop": room(rect(0, 0, 151, 199), "drop", "wall", []),
        "_under_eye": room(lobes((76, 60, 60, 52)), "drop2", "wall", []),
        "The First Ledge": room(lobes((24, 18, 19, 12), (52, 21, 18, 9), (84, 18, 20, 8), (118, 20, 20, 11)), "coral", "wall", []),
        "_hull_w": room(_hull(11, 137, 38, 25, "w"), "strake", "wall", []),
        "The Wreck Ledge": room(_hull(14, 134, 40, 21, "w"), "deck", "wall", []),
        "_hull_e": room(_hull(13, 141, 72, 25, "e"), "strake", "wall", []),
        "The Drowned Ledge": room(_hull(16, 138, 74, 21, "e"), "deck_old", "wall", []),
        "The Last Ledge": room(lobes((104, 114, 24, 9), (76, 118, 18, 11)), "coral", "wall", []),
        "The Bottom of the Wall": room(lobes((PALM[0], PALM[1], 28, 18), (70, 140, 24, 14)), "silt", "wall", []),
        "_f0": room(lobes((*_TIPS[0], 9, 7)), "silt", "wall", []), "_f1": room(lobes((*_TIPS[1], 9, 8)), "silt", "wall", []),
        "_f2": room(lobes((*_TIPS[2], 9, 9)), "silt", "wall", []), "_f3": room(lobes((*_TIPS[3], 9, 8)), "silt", "wall", []),
        "_f4": room(lobes((*_TIPS[4], 9, 8)), "silt", "wall", []),
    },
    links=[([(124, 24), (120, 48)], 9, "coral"), ([(30, 54), (32, 80)], 9, "coral"), ([(122, 88), (118, 110)], 9, "coral"), ([(76, 122), (76, 136)], 13, "coral"),
           ([(54, 146), _TIPS[0]], 10, "silt"), ([(60, 158), _TIPS[1]], 10, "silt"), ([(76, 160), _TIPS[2]], 11, "silt"), ([(92, 158), _TIPS[3]], 10, "silt"),
           ([(98, 150), _TIPS[4]], 10, "silt"), ([(76, 186), (76, 199)], 7, "silt")],
    floors={"drop": ("sky/ground/sk_lake_deep", .20), "drop2": ("moonglade/ground/mg_lake_deepest", .36), "coral": (SEA + "dc_coral_rubble", .92),
            "deck": ("silverpine/materials/sp_wood_planks", .74), "deck_old": ("tirisfal/materials/tf_rotten_planks", .80), "strake": ("tirisfal/materials/tf_rotten_planks", .34), "silt": (SEA + "ab_whisper_silt", .95)},
    walls={"wall": (SEA + "dc_ledge_rock", .5)}, solid_floors=("drop", "drop2"),
    bosses=[(76, 146, "The Drowning Hand")], final="The Drowning Hand", chests=[(118, 14), (18, 85), _TIPS[0], _TIPS[4]],
    packs=[(60, [(78, 18, "Deepwater Lurker"), (74, 20, "Glassfin Shoal"), (82, 21, "Sunless Angler")]),
           (60, [(76, 51, "Wreck-Crab Matriarch"), (71, 47, "Crushed Wraith"), (71, 55, "Crushed Wraith")]),
           (60, [(78, 84, "Sunless Angler"), (82, 81, "Sunless Angler"), (82, 88, "Glassfin Shoal"), (75, 86, "Crushed Wraith")]),
           (60, [(96, 114, "Deepwater Lurker"), (92, 116, "Glassfin Shoal"), (100, 117, "Sunless Angler")])],
    edge=[], bits=[],
    dressing=[
        ("sea_barnacle_rock", 12, 16, 4, "core"), ("dc_pillar_coral", 40, 16, 5, "core"), ("dc_staghorn_thicket", 58, 27, 4, "core"), ("dc_coral_overhang", 98, 15, 5, "core"),
        ("dc_giant_clam", 126, 14, 4, "core"), ("sea_sea_fan", 130, 27, 4, "core"),
        # the first ship: she went down last week, and she's still got everything on her
        ("bs_cannon_deck", 96, 44, 4, "core"), ("bs_cannon_deck", 78, 44, 4, "core"), ("bs_cannon_deck", 60, 44, 4, "core"), ("bs_crate_stack", 126, 57, 4, "core"),
        ("bs_barrel_cluster", 108, 58, 3, "core"), ("bs_ships_bell", 130, 47, 5, "core"), ("bs_cargo_net", 50, 58, 4, "core"), ("bs_lamp_post", 88, 60, 6, "core"), ("bs_lamp_post", 42, 46, 6, "core"),
        # the second: a hundred years, and only what the coral's kept
        ("sea_table_coral", 28, 92, 4, "core"), ("ab_bones_helmet", 48, 79, 3, "core"), ("bs_gunport_cannon", 62, 79, 4, "core"), ("dc_brain_coral_ring", 98, 91, 4, "core"),
        ("ab_figurehead", 132, 86, 5, "core"), ("dc_black_coral_tree", 60, 93, 5, "core"), ("bs_mess_table", 90, 79, 3, "core"), ("dc_oaren_lightpost", 40, 92, 5, "core"),
        ("dc_oaren_lightpost", 108, 80, 5, "core"),
        # the last ledge, and the palm
        ("dc_black_coral_tree", 120, 112, 5, "core"), ("ab_glass_sponge", 64, 116, 4, "core"), ("dc_coral_overhang", 90, 126, 4, "core"),
        ("ab_dead_veil", 56, 134, 4, "core"), ("ab_dead_veil", 96, 142, 4, "core"), ("az_wreck_prow", 58, 154, 7, "core"),
        ("ab_deep_clam", 34, 183, 4, "core"), ("ab_glow_fan", 112, 185, 4, "core"), ("ab_sea_pen", 85, 188, 4, "core"), ("ab_glow_fan", 20, 147, 4, "core"), ("ab_deep_clam", 130, 163, 4, "core")])

#: the crown: the band, and five points up off it, the middle one the tallest
_BAND = (20, 76, 150, 104)
_POINTS = ((33, 44), (59, 38), (85, 30), (111, 38), (137, 44))
_point = lambda x, y, w=15: poly((x - w, 80), (x - 4, y), (x + 4, y), (x + w, 80))
P_FLOOR = dict(
    region=REGION, slug="sunless_floor", baked=SC + "floor", seed=839, size=(170, 176), door=(85, 0), start=(85, 6), more_doors=[(85, 175)],
    desc=DESC[FLOOR_],
    rooms={
        "The Seabed": room(lobes((85, 16, 38, 12), (46, 20, 22, 10), (124, 20, 22, 10)), "silt", "wall_reef", []),
        "The Temple of the Wrong God": room(rect(*_BAND, 3), "dark", "wall_temple", []),
        **{f"_p{i}": room(_point(x, y), "gold" if i == 2 else "pave", "wall_temple", []) for i, (x, y) in enumerate(_POINTS)},
        "_carpet": room(rect(28, 86, 142, 94), "gold", "wall_temple", []),
        "_under_chamber": room(lobes((85, 138, 33, 25)), "pave", "wall_temple", []),
        "_under_ring": room(lobes((85, 138, 21, 15)), "glow", "wall_temple", []),
        "_stone": room(lobes((85, 138, 10, 7)), "gold", "wall_temple", []),
        "_drop_w": room(lobes((36, 124, 10, 9)), "pave", "wall_temple", []), "_drop_e": room(lobes((134, 124, 10, 9)), "pave", "wall_temple", []),
    },
    links=[([(85, 24), (85, 40)], 9, "gold"), ([(85, 100), (85, 118)], 12, "gold"), ([(85, 126), (85, 150)], 6, "gold"), ([(85, 158), (85, 175)], 8, "silt"),
           ([(36, 100), (36, 120)], 8, "pave"), ([(134, 100), (134, 120)], 8, "pave")],
    floors={"silt": (SEA + "dc_court_silt", .86), "pave": (SEA + "dc_old_paving", .62), "dark": (SEA + "ab_oaren_paving", .74), "gold": (SEA + "dc_causeway", 1.05), "glow": ("azshara/ground/az_arcane_water", .78)},
    walls={"wall": (SEA + "dc_black_coral", .6), "wall_reef": (SEA + "ab_glow_coral_rock", .62), "wall_temple": (SEA + "dc_black_coral", .66)},
    solid_floors=("glow",), glows=[("glow", (70, 200, 235), 3.4, .42)], areas={"The Summoning Chamber": (52, 113, 118, 163)},
    bosses=[(85, 90, "High Tidecaller Ysandra")], final="High Tidecaller Ysandra", chests=[(30, 20), (36, 126), (134, 126)],
    packs=[(60, [(85, 20, "Sunless Acolyte"), (80, 18, "Pearl-Warden"), (90, 18, "Sunless Myrmidon")]),
           (60, [(85, 56, "Pearl-Warden"), (81, 60, "Sunless Myrmidon"), (89, 60, "Sunless Myrmidon"), (85, 63, "Pearl-Warden")]),
           (60, [(85, 154, "Sunless Acolyte"), (78, 156, "Pearl-Warden"), (92, 156, "Sunless Myrmidon")])],
    edge=[], bits=[],
    dressing=[
        ("dc_pillar_coral", 60, 12, 5, "core"), ("dc_pillar_coral", 112, 12, 5, "core"), ("dc_shell_bed", 38, 26, 3, "core"), ("sun_temple_column_fallen", 128, 27, 4, "core"),
        ("sun_dead_lantern", 74, 25, 5, "core"), ("sun_shell_brazier", 77, 34, 5, "core"), ("sun_shell_brazier", 93, 34, 5, "core"), ("kf_naga_shrine", 134, 18, 5, "core"),
        # a go at him in every point. They've broken the ones they weren't happy with
        ("sun_wrong_idol", 33, 56, 8, "core"), ("sun_wrong_idol_broken", 59, 51, 8, "core"), ("sun_wrong_idol_broken", 111, 51, 8, "core"), ("sun_wrong_idol", 137, 56, 8, "core"),
        ("sun_crushed_statue", 28, 71, 4, "core"), ("sun_crushed_statue", 116, 68, 4, "core"), ("sun_crown_mould", 64, 68, 4, "core"), ("sun_crown_mould", 131, 71, 4, "core"),
        # the band: columns between the points, the altar in the middle of it
        *[("sun_temple_column", x, y, 7, "core") for x in (46, 72, 98, 124) for y in (84, 100)], ("sun_altar", 85, 82, 5, "core"),
        ("sun_scale_banner", 27, 84, 5, "core"), ("sun_scale_banner", 143, 84, 5, "core"), ("sun_shell_brazier", 27, 99, 5, "core"), ("sun_shell_brazier", 143, 99, 5, "core"),
        ("sun_reliquary", 58, 100, 5, "core"), ("sun_reliquary", 112, 100, 5, "core"),
        # the summoning chamber
        ("sun_summoning_circle", 85, 141, 5, False), *[("sun_summoning_pylon", x, y, 6, "core") for x, y in ((62, 126), (108, 126), (58, 142), (112, 142), (68, 156), (102, 156))],
        ("sun_scale_banner", 74, 120, 5, "core"), ("sun_scale_banner", 96, 120, 5, "core"), ("sun_reliquary", 32, 121, 4, "core"), ("sun_reliquary", 138, 121, 4, "core")])

_LAMPS = [("sun_dead_lantern", x, y, 6, "core") for y in (40, 51, 62, 73, 84) for x in (70, 82)]
_COLS = [("sun_black_column", int(76 + 37 * math.sin(math.radians(d))), int(126 - 30 * math.cos(math.radians(d))), 8, "core")
         for d in (32, 62, 98, 134, 226, 262, 298, 328)]
P_HUSH = dict(
    region=REGION, slug="sunless_hush", baked=SC + "hush", seed=853, size=(152, 172), door=(76, 0), start=(76, 6), more_doors=[(76, 171)],
    desc=DESC[HUSH],
    rooms={
        "_under_nothing": room(lobes((76, 64, 58, 30), (40, 58, 26, 20), (112, 66, 27, 22)), "nothing", "wall", []),
        "The Black Water": room(poly((52, 5), (100, 5), (86, 36), (66, 36)), "silt", "wall", []),
        "Where the Light Stops": room(rect(68, 32, 84, 96), "stone", "wall", []),
        "The Hush": room(lobes((76, 126, 45, 37)), "stone", "wall", []),
    },
    links=[([(116, 128), (134, 128)], 7, "stone"), ([(76, 158), (76, 171)], 7, "stone")],
    floors={"nothing": ("moonglade/ground/mg_lake_deepest", .10), "silt": (SEA + "ab_whisper_silt", .70), "stone": (SEA + "ab_trench_rock", .46)},
    walls={"wall": (SEA + "ab_trench_rock", .30)}, solid_floors=("nothing",),
    bosses=[(76, 124, "Shadow of Tethys")], final="Shadow of Tethys", chests=[(134, 128)],
    packs=[(60, [(76, 24, "Hushed Drowner"), (71, 21, "Hushed Drowner"), (81, 21, "Hushed Drowner"), (76, 28, "Hushed Drowner")]),
           (60, [(76, 66, "Hushed Drowner"), (74, 70, "Crushed Wraith"), (79, 70, "Crushed Wraith")])],
    edge=[], bits=[],
    dressing=_LAMPS + _COLS + [
        # the naga's work, broken at the door
        ("sun_wrong_idol_broken", 60, 14, 6, "core"), ("sun_crushed_statue", 92, 13, 5, "core"), ("sun_temple_column_fallen", 67, 26, 4, "core"), ("sun_silenced_bell", 87, 24, 6, "core"),
        # and the one lamp, right at the back, behind him
        ("pw_float_lantern", 76, 152, 5, "core"), ("sun_shell_husk", 46, 136, 6, "core"), ("sun_vault_stone", 106, 138, 6, "core"),
        ("sun_black_pool", 56, 116, 4, False), ("sun_black_pool", 97, 116, 4, False)])

PLANS = {RIM: P_RIM, DESCENT: P_DESCENT, FLOOR_: P_FLOOR, HUSH: P_HUSH}
KIT = CaveKit("sunless_call", PLANS)
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
#: the packs as the sims fight them (tools/fit_raids.py)
PACKS = {n: [spots for _lvl, spots in p["packs"]] for n, p in PLANS.items()}
build, generate = KIT.build, KIT.generate


def build_floor(name):
    return KIT.build(name)


def generate_floor(name):
    if name == BOAT:
        return generate_boat()
    zone = KIT.generate(name)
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
