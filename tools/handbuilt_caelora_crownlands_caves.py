"""
Hand-built underground of the Crownlands (docs/crownlands_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them
more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE FOLLY GROTTOES  under the Hanging Gardens (20,86), 20-21. THE GARDEN. What a rich house dug under its lawns for parties: the
                      Nymphaeum and its pool in the middle with a wide walk all round it, a Shell Room, a Cascade, a Hermit's Cell,
                      and the Menagerie Grotto at the head. What you remember: Sovereign's gate. He's been leaving presents by it
                      for the family, in a heap, for when they come home.
  THE LEVY VAULTS     under the Valcrest Bastide (28,214), 23-24. THE WHEEL. The Counting Hall at the hub, a broad ring passage round it,
                      strongrooms off the ring and the Seal Room at the north. What you remember: the council table in the Counting
                      Hall. It's got eleven chairs round it, and he sits in all of them in turn.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, poly, rect, room

PARENT = "The Crownlands"
GROTTOES, VAULTS = "The Folly Grottoes", "The Levy Vaults"
CS, SK = "caelora/ground/", "sky/ground/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


def _air(shade, light, breathe, sprites, count, size, fall, wind, sway, spin=0):
    return dict(shade={"layer": "shade_cave_vignette", "strength": shade}, light={"layer": "light_crystal_cave", "strength": light, "breathe": breathe},
                particles={"sprites": sprites, "count": count, "size": size, "fall": fall, "wind": wind, "sway": sway, "spin": spin})


_HEDGE = [("cs_flower_box", 2), ("cs_cube_hedge", 3), ("cs_marble_planter", 2), ("cs_spiral_topiary", 4), ("cs_star_bench", 2), ("cs_crystal_lantern", 4), ("cs_tub_tree", 4)]
P_GROT = _plan(
    "folly_grottoes", 1071, size=(142, 130), door=(70, 129), start=(70, 125),
    desc="The grottoes an old house dug under its gardens for parties. The glasses are still on the tables, and the fountains are still going. "
         "There's a gate at the far end, and a heap of something in front of it that's been put there one piece at a time.",
    rooms={
        "The Serpentine": room(lobes((70, 82, 44, 31)), "path", edge=_HEDGE),
        "The Nymphaeum": room(lobes((70, 80, 25, 16)), "sun", edge=[]),
        "The Shell Room": room(poly((9, 34), (21, 24), (39, 24), (45, 36), (39, 52), (21, 52), (9, 44)), "shell", "wall_shell", []),
        "The Hermit's Cell": room(lobes((16, 92, 10, 10)), "moss", "wall_shell", []),
        "The Cascade": room(rect(100, 26, 130, 62, 2), "stone", edge=[]),
        "The Menagerie Grotto": room(lobes((70, 24, 25, 15)), "gold", "wall_gold", []),
    },
    links=[([(70, 122), (70, 106)], 12, "path"), ([(40, 64), (32, 44)], 9, "path"), ([(102, 68), (112, 54)], 10, "path"), ([(32, 86), (18, 92)], 8, "moss"),
           ([(70, 56), (70, 30)], 12, "path"), ([(38, 34), (54, 26)], 8, "path"), ([(106, 34), (86, 26)], 9, "path")],
    floors={"path": (CS + "cs_sandstone_paving", .70), "sun": (CS + "cs_sun_mosaic", .72), "shell": (CS + "cs_glazed_tiles", .70), "moss": (CS + "cs_mossy_courtyard", .70),
            "stone": (CS + "cs_travertine", .68), "gold": (CS + "cs_gold_leaf_floor", .66)},
    walls={"wall": (CS + "cs_wall_marble_vines", .56), "wall_shell": (CS + "cs_wall_lichen_drip", .60), "wall_gold": (CS + "cs_wall_palace_gold", .56)},
    pools=[(70, 82, 13, 7, 0), (115, 34, 10, 3.6, 0), (115, 45, 10, 3.6, 0), (115, 56, 10, 3.6, 0)], water=(CS + "cs_turquoise_pool", .94, CS + "cs_turquoise_pool", .64),
    glows=[("pool", (110, 225, 220), 2.4, .30)], cfg=dict(lip_col=(0.95, 0.90, 0.78)), effects=_air(0.40, 0.22, 0.20, ["p_wisp_light"], 5, 0.4, -2, 0, 6),
    bosses=[(70, 23, "Sovereign")], final="Sovereign", chests=[(14, 40), (14, 98), (124, 62)], bits=[("cs_mote_bush", 1)],
    dressing=[
        # the party, as it was left
        ("ab_banquet_table", 54, 98, 5, "core"), ("ab_banquet_table", 86, 98, 5, "core"), ("cs_star_fountain", 70, 66, 6, "core"), *[("sk_vine_column", x, y, 5, "core") for x, y in ((50, 74), (90, 74), (50, 88), (90, 88))],
        ("cs_pergola_bench", 34, 74, 5, "core"), ("cs_pergola_bench", 107, 80, 5, "core"), ("cs_tea_kiosk", 98, 98, 5, "core"), ("sk_toppled_statue", 42, 96, 3, "core"),
        # his gate, and the presents
        ("cs_estate_gate", 57, 35, 6, "core"), ("ae_belongings", 82, 37, 3, "core"), ("cs_overturned_cart", 86, 34, 3, "core"), ("bone_pile", 79, 34, 2, "core"), ("cs_fruit_baskets", 88, 31, 2, "core"), ("cs_trunk_stack", 84, 30, 3, "core"),
        ("ab_cage", 50, 20, 5, "core"), ("ab_cage", 58, 14, 5, "core"), ("ab_cage", 82, 14, 5, "core"), ("ab_cage", 90, 20, 5, "core"), ("ae_golden_throne", 70, 13, 5, "core"), ("cs_crystal_lantern", 62, 31, 4, "core"),
        # the shell room
        ("cs_offering_bowl", 27, 36, 4, "core"), *[("grotto_giant_clam", x, y, 3, "core") for x, y in ((16, 34), (37, 34), (17, 47), (36, 47))], ("ae_arched_window", 27, 28, 4, "core"),
        # the hermit they paid to live there
        ("dh_bedrolls", 12, 90, 2, "core"), ("cs_camp_kettle", 19, 94, 3, "core"), ("ab_lectern", 14, 85, 3, "core"), ("cs_glow_mushrooms", 21, 86, 2, "core"),
        # the cascade
        ("cs_travertine_lip", 104, 31, 4, "core"), ("cs_travertine_lip", 127, 41, 4, "core"), ("sk_lantern_pillar", 103, 52, 4, "core"), ("sk_lantern_pillar", 127, 52, 4, "core"), ("sk_lantern_pillar", 103, 42, 4, "core"),
    ])

HX, HY = 72, 76
#: eleven chairs, one for every house that can't vote
_chairs = [("ae_captain_chair", round(HX + 11 * math.cos(math.radians(a))), round(HY + 8 * math.sin(math.radians(a))) + 1, 3, "core") for a in
           (270, 304, 338, 12, 46, 74, 106, 134, 168, 202, 236)]
_STRONG = [("ae_supply_crates", 3), ("tl_vault_crate", 3), ("ae_guard_statue", 5), ("cs_banner_pole", 5), ("ae_crystal_crates", 3)]
P_VAULTS = _plan(
    "levy_vaults", 1073, size=(146, 140), door=(72, 139), start=(72, 135),
    desc="The strongrooms where the levy goes. The Counting Hall's in the middle, the passage runs right round it, and every door off the passage "
         "is thicker than the last. There's a council table in the hall, set for eleven, and only one of the chairs has been sat in.",
    rooms={
        "The South Stair": room(rect(60, 118, 84, 130, 2), "paving"),
        "The Ring Passage": room(poly((28, 56), (50, 34), (94, 34), (116, 56), (116, 96), (94, 118), (50, 118), (28, 96)), "paving", edge=[]),
        "The Counting Hall": room(lobes((HX, HY, 22, 18)), "vault", edge=[]),
        "The Coin Room": room(rect(118, 42, 140, 66, 2), "gold", "wall_gold", [("cs_trunk_stack", 3), ("ae_supply_crates", 3), ("vz_treasure_pile", 3)]),
        "The Plate Room": room(rect(118, 84, 140, 108, 2), "gold", "wall_gold", [("ab_plate_shelves", 4), ("ab_armour_rack", 4), ("cs_offering_bowl", 3)]),
        "The Grain Room": room(rect(5, 42, 27, 66, 2), "straw", edge=[("cs_hay_cart", 3), ("cs_wheat_stook", 3), ("cs_fruit_baskets", 3), ("cs_cider_barrel", 3)]),
        "The Deed Room": room(rect(5, 84, 27, 108, 2), "vault", edge=[("ab_plate_shelves", 4), ("cs_scroll_crate", 3), ("ae_instrument_shelf", 4)]),
        "The Seal Room": room(rect(46, 6, 98, 30, 3), "marble", "wall_gold", []),
    },
    links=[([(72, 122), (72, 108)], 11, "paving"), ([(72, 42), (72, 20)], 11, "marble"), ([(108, 60), (124, 56)], 9, "gold"), ([(108, 92), (124, 95)], 9, "gold"), ([(36, 60), (20, 56)], 9, "straw"),
           ([(36, 92), (20, 95)], 9, "vault")],
    floors={"paving": (CS + "cs_sandstone_paving", .66), "vault": (CS + "cs_vault_floor", .78), "gold": (SK + "ae_gold_floor", .62), "straw": (CS + "cs_camp_straw", .66), "marble": (SK + "ab_gold_black_marble", .80)},
    walls={"wall": (CS + "cs_wall_vault", .56), "wall_gold": (CS + "cs_wall_palace_gold", .54)},
    # what's left standing between the hall and the passage: four quarters of the hub, with four ways through
    rocks=[(44, 52, 62, 55), (82, 52, 100, 55), (44, 97, 62, 100), (82, 97, 100, 100), (44, 56, 46, 69), (98, 56, 100, 69), (44, 84, 46, 96), (98, 84, 100, 96)],
    cfg=dict(lip_col=(0.95, 0.88, 0.70)), effects=_air(0.42, 0.24, 0.15, ["p_mote_arcane"], 4, 0.4, 2, 0, 4),
    bosses=[(72, 19, "Lord-Warden Ilvane Kestrane")], final="Lord-Warden Ilvane Kestrane", chests=[(134, 48), (10, 62), (134, 102)],
    edge=_STRONG, bits=[],
    dressing=_chairs + [
        ("ae_council_table", HX, HY + 1, 6, "core"), ("ab_standard", 56, 66, 4, "core"), ("ab_standard", 88, 66, 4, "core"), ("ae_candelabra", 56, 86, 4, "core"), ("ae_candelabra", 88, 86, 4, "core"),
        # the ring: a statue at every turn, and a lamp between
        *[("ae_guard_statue", x, y, 5, "core") for x, y in ((38, 54), (107, 54), (38, 100), (107, 100), (54, 40), (91, 40), (54, 114), (91, 114))],
        *[("ae_lamp_post", x, y, 4, "core") for x, y in ((33, 76), (111, 76), (62, 104), (83, 104), (62, 48), (83, 48))],
        # the seal room: eleven seals on their stands, and his seat
        ("ab_command_seat", 72, 11, 6, "core"), *[("cs_spell_pedestal", x, 12, 3, "core") for x in (51, 57, 63, 81, 87, 93)], *[("cs_spell_pedestal", x, 27, 3, "core") for x in (51, 58, 64, 80, 87)],
        ("ab_scroll_brazier", 66, 14, 3, "core"), ("ab_scroll_brazier", 78, 14, 3, "core"), ("cs_quiet_lens_banner", 48, 20, 5, "core"), ("cs_quiet_lens_banner", 96, 20, 5, "core"),
        ("vz_treasure_pile", 129, 52, 4, "core"), ("vz_treasure_pile", 126, 60, 3, "core"), ("ab_lectern", 16, 96, 3, "core"), ("cs_notetaking_desk", 14, 102, 3, "core"),
    ])

KIT = CaveKit("caelora_crownlands", {GROTTOES: P_GROT, VAULTS: P_VAULTS})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


GROT_SIZE, GROT_PORTAL, GROT_BAKED, GROT_BOSSES, GROT_CHESTS, GROT_ROOMS, build_grottoes_full, generate_grottoes = _exports(GROTTOES)
VAULT_SIZE, VAULT_PORTAL, VAULT_BAKED, VAULT_BOSSES, VAULT_CHESTS, VAULT_ROOMS, build_vaults_full, generate_vaults = _exports(VAULTS)
CAVES = {GROTTOES: generate_grottoes, VAULTS: generate_vaults}
