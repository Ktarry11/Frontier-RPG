"""
Hand-built underground of the Rootdark (project doc claude/caelora_24_48_brief.md). Rebuilt 22 Dec 2026 (Kyle: "make them
more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same names, bosses and quests.

  THE SPORE GALLERY  off the Glowcap Shelves (24,80), 27. THE FRUITING. One big glowing gallery with beds of fungus grown out of it on every
                     side, and past them the Black Bloom, where it's rotted. What you remember: the warden's lanterns. He hung one
                     at every turn on his way in, so he'd find his way out, and you follow them, and they stop.
  THE CHAIN SOCKET   off the Chainwood (228,120), 28. THE SQUARES. Two square galleries round the socket, one inside the other, and the
                     Breach the Gnawers chewed straight through both. What you remember: the keepers' log. There's four hundred years
                     of it on the shelves, and every page says "Holding."
  THE WARDENS' DEEP  under Wardens' Hollow (80,19), 30-31. THE LAST STAND. The processional with its oath alcoves, the Oath Chamber, and
                     past it the Breach. What you remember: every warden's sword is stuck in the floor where they stood, in a half
                     ring round the hole, and there's a gap in the middle.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
import math

from tools.cave_kit import CaveKit, lobes, rect, room

PARENT = "The Rootdark"
SPORE, SOCKET, DEEP = "The Spore Gallery", "The Chain Socket", "The Wardens' Deep"
CS, SK, UD = "caelora/ground/", "sky/ground/", "underdark/materials/"


def _plan(slug, seed, **kw):
    return dict(region=PARENT, slug=slug, baked=f"assets/tiles/caelora/baked_{slug}", seed=seed, **kw)


def _air(shade, light, breathe, sprites, count, size, fall, wind, sway, spin=0):
    return dict(shade={"layer": "shade_cave_vignette", "strength": shade}, light={"layer": "light_crystal_cave", "strength": light, "breathe": breathe},
                particles={"sprites": sprites, "count": count, "size": size, "fall": fall, "wind": wind, "sway": sway, "spin": spin})


_FUNGUS = [("ud_fungal_shelf", 4), ("ud_shroom_cluster_blue", 4), ("ud_fungal_node", 4), ("ud_shroom_canopy", 5), ("ud_shelf_fungus", 3), ("ud_shroom_small", 2), ("ud_lichen_boulder", 3)]
P_SPORE = _plan(
    "spore_gallery", 1081, size=(148, 132), door=(120, 131), start=(120, 127),
    desc="The Hangfolk's old spore beds, gone wild. Everything in here is growing, and most of it's lit. Somebody's hung a lantern by the way in, "
         "and there's another one further on, and another after that.",
    rooms={
        "The Trunk": room(lobes((118, 112, 17, 11)), "moss"),
        "The Weeping Gallery": room(lobes((80, 74, 33, 22)), "lichen"),
        "The Blue Beds": room(lobes((126, 72, 14, 17)), "moss"),
        "The Moth Loft": room(lobes((104, 26, 22, 14)), "moss"),
        "The Old Racks": room(lobes((62, 114, 22, 11)), "mat", edge=[]),
        "The Black Bloom": room(lobes((27, 50, 20, 24)), "black", "wall_black", []),
    },
    links=[([(112, 106), (98, 88)], 11, "moss"), ([(124, 102), (127, 86)], 9, "moss"), ([(104, 72), (116, 72)], 9, "moss"), ([(122, 58), (114, 36)], 9, "moss"), ([(94, 56), (100, 36)], 11, "moss"),
           ([(102, 114), (80, 114)], 9, "mat"), ([(66, 106), (70, 92)], 9, "mat"), ([(52, 68), (36, 58)], 12, "black"), ([(84, 24), (52, 24), (32, 34)], 9, "black"), ([(44, 110), (28, 92), (26, 70)], 9, "black")],
    floors={"moss": (UD + "ud_spore_moss", .74), "lichen": (UD + "ud_glow_lichen", .78), "mat": (UD + "ud_fungal_mat", .72), "black": (UD + "ud_cavern_dark", .56)},
    walls={"wall": (UD + "ud_shelf_wall", .54), "wall_black": (UD + "ud_bloom_wall", .42)},
    pools=[(66, 72, 8, 5, 0), (92, 80, 8, 5, 0), (128, 74, 5, 6, 0)], water=(UD + "ud_lumen_shallow", .86, UD + "ud_lumen_deep", .80), glows=[("pool", (90, 210, 255), 3.0, .42)],
    effects=_air(0.42, 0.22, 0.30, ["p_seed_glow"], 9, 0.35, -4, 2, 6),
    bosses=[(27, 48, "The Sporebound Warden")], final="The Sporebound Warden", chests=[(134, 64), (56, 118), (110, 20)],
    edge=_FUNGUS, bits=[("ud_shroom_small", 1), ("cs_glow_lilies", 1)],
    dressing=[
        # his lanterns, all the way in, and then not
        *[("ps_bog_lantern_post", x, y, 4, "core") for x, y in ((114, 121), (108, 98), (97, 94), (102, 66), (80, 60), (58, 78))], ("ps_fallen_lantern", 45, 57, 2, "core"),
        ("ud_shroom_tall_violet", 80, 76, 8, "core"), ("ud_shroom_canopy", 70, 86, 6, "core"), ("ud_moss_curtain", 78, 56, 4, "core"), ("ud_moss_curtain", 88, 56, 4, "core"),
        # what they grew on
        *[("cs_herb_drying_rack", x, y, 3, "core") for x, y in ((50, 108), (58, 108), (74, 119), (52, 120))], ("cs_fruit_baskets", 66, 120, 2, "core"), ("dh_bedrolls", 72, 109, 2, "core"),
        # the bloom
        *[("ud_cocooned_shape", x, y, 4, "core") for x, y in ((14, 44), (40, 40), (15, 60))], ("cs_rot_stump", 27, 32, 5, "core"), ("dw_tumour_growth", 38, 64, 5, "core"), ("dw_tumour_growth", 16, 36, 4, "core"),
        ("ud_spore_vent", 33, 38, 3, "core"), ("ud_spore_vent", 20, 66, 3, "core"),
    ])

_KEEP = [("cs_chain_anchor", 4), ("ab_chain_coil", 2), ("cs_gnawed_crystal_boulder", 3), ("cs_crystal_dark", 3), ("cs_lamp_sign", 4), ("cs_chain_pile", 2)]
P_SOCKET = _plan(
    "chain_socket", 1087, size=(144, 138), door=(66, 137), start=(66, 133),
    desc="One of the old anchor sockets, bored square into the rock. The keepers' log's by the door. It goes back four hundred years, one line a "
         "day, and every line says the same thing. \"Holding.\"",
    rooms={
        "The Keepers' Room": room(rect(52, 112, 80, 126, 1), "paving", edge=[]),
        "The Outer Gallery": room(rect(10, 12, 122, 106, 4), "bored", edge=[]),
        "The Inner Gallery": room(rect(32, 32, 100, 86, 3), "paving", edge=[]),
        "The Socket": room(rect(50, 46, 82, 72, 6), "socket", edge=[]),
        "The Breach": room(lobes((124, 60, 14, 13)), "chewed", "wall_chewed", [("cs_gnawer_burrow", 3), ("cs_mite_eggs", 2), ("cs_gnawed_crystal_boulder", 3), ("cs_spoil_pile", 2)]),
    },
    links=[([(66, 116), (66, 98)], 11, "paving"), ([(122, 60), (76, 60)], 12, "chewed")],
    floors={"bored": (CS + "cs_bored_rock", .66), "paving": (SK + "kh_gravity_paving_clean", .72), "socket": (SK + "sk_ancient_bronze", .72), "chewed": (CS + "cs_chewed_crystal", .74)},
    walls={"wall": (CS + "cs_wall_cut_face", .54), "wall_chewed": (CS + "cs_tooth_etched_stone", .60)},
    # the walls between the galleries: a way through north, south and west, and the Breach's own way through the east
    rocks=[(24, 26, 58, 30), (74, 26, 108, 30), (24, 88, 58, 92), (74, 88, 108, 92), (24, 31, 28, 52), (24, 67, 28, 87), (104, 31, 108, 53), (104, 67, 108, 87)],
    effects=_air(0.44, 0.24, 0.16, ["p_mote_arcane"], 4, 0.35, 4, 2, 4),
    bosses=[(66, 58, "Old Linkjaw")], final="Old Linkjaw", chests=[(16, 18), (116, 100), (38, 38)],
    edge=_KEEP, bits=[("cs_spoil_pile", 1), ("den_rock_rubble", 1)],
    dressing=[
        # the log
        ("ab_lectern", 72, 117, 3, "core"), *[("ab_plate_shelves", x, 116, 4, "core") for x in (56, 61, 77)], ("cs_lamp_sign", 58, 124, 4, "core"), ("cs_scroll_crate", 77, 124, 2, "core"),
        # the chain, coming down to the last link
        ("sk_sky_chain", 58, 42, 7, "core"), ("sk_sky_chain", 75, 42, 7, "core"), ("cs_chain_pile", 66, 49, 6, "core"), ("cs_chain_pile", 55, 66, 4, "core"), ("cs_chain_pile", 77, 68, 4, "core"),
        *[("cs_chain_anchor", x, y, 5, "core") for x, y in ((36, 37), (96, 37), (36, 83), (96, 83))], ("cs_crystal_winch", 45, 36, 4, "core"), ("cs_crystal_winch", 88, 36, 4, "core"), ("ab_chain_coil", 40, 62, 3, "core"),
        # the outer gallery
        *[("cs_lamp_sign", x, y, 4, "core") for x, y in ((18, 40), (18, 78), (44, 19), (88, 19), (44, 99), (88, 99), (113, 38), (113, 80))], *[("ab_ore_cart", x, y, 3, "core") for x, y in ((30, 19), (17, 96), (103, 19))],
        ("ae_chain_hoist", 58, 19, 5, "core"), ("ae_chain_hoist", 75, 19, 5, "core"), ("dh_bedrolls", 20, 60, 2, False), ("cs_star_bench", 16, 54, 2, "core"), ("cs_camp_kettle", 17, 66, 3, "core"),
        # what's been through it
        ("cs_gnawer_burrow", 112, 52, 3, "core"), ("cs_gnawed_crystal_boulder", 92, 70, 3, "core"), ("cs_gnawed_crystal_boulder", 88, 50, 3, "core"), ("cs_spoil_pile", 114, 70, 3, "core"),
    ])

BX, BY = 74, 24
#: a sword for every warden, in a half ring round the hole, and a gap where it came through
_swords = [("sk_giant_sword", round(BX + 27 * math.cos(math.radians(a))), round(BY + 1 + 16 * math.sin(math.radians(a))), 4, "core") for a in (4, 20, 36, 52, 68, 112, 128, 144, 160, 176)]
_ALCOVE = []
for _y in (64, 78, 92, 106):
    _ALCOVE += [("cs_guardian_statue", 33, _y, 5, "core"), ("cs_guardian_statue", 115, _y, 5, "core"), ("ae_candelabra", 45, _y + 1, 4, "core"), ("ae_candelabra", 103, _y + 1, 4, "core")]
P_DEEP = _plan(
    "wardens_deep", 1091, size=(148, 138), door=(74, 137), start=(74, 133),
    desc="The wardens' own deep, where every one of them came down and swore on the root. The lamps have been kept lit. Past the Oath Chamber the "
         "floor's gone, and there's a line of swords standing up in front of the hole.",
    rooms={
        "The Processional": room(rect(60, 58, 88, 128, 1), "paving", edge=[]),
        "The West Alcoves": room(rect(28, 58, 50, 114, 2), "vault", edge=[]),
        "The East Alcoves": room(rect(98, 58, 120, 114, 2), "vault", edge=[]),
        "The Oath Chamber": room(lobes((74, 58, 22, 12)), "oath", edge=[]),
        "The Breach": room(lobes((74, 24, 46, 19), (112, 18, 18, 12), (34, 20, 18, 12)), "chewed", "wall_breach", []),
    },
    links=[*[([(44, y), (66, y)], 8, "vault") for y in (70, 100)], *[([(82, y), (104, y)], 8, "vault") for y in (70, 100)], ([(74, 54), (74, 34)], 16, "paving"),
           ([(36, 62), (30, 44), (36, 28)], 9, "chewed"), ([(112, 62), (118, 44), (112, 28)], 9, "chewed")],
    floors={"paving": (CS + "cs_blue_flagstones", .62), "vault": (CS + "cs_vault_floor", .66), "oath": (CS + "cs_rune_circle_marble", .64), "chewed": (CS + "cs_tooth_etched_stone", .62)},
    walls={"wall": (CS + "cs_wall_vault", .52), "wall_breach": (UD + "ud_rock_wall", .52)},
    effects=_air(0.44, 0.20, 0.14, ["p_dust_mote"], 5, 0.35, 3, 1, 3),
    bosses=[(74, 22, "Hesk the Wardenbane")], final="Hesk the Wardenbane", chests=[(34, 110), (114, 110), (118, 14)], bits=[("den_rock_rubble", 1)],
    dressing=_swords + _ALCOVE + [
        ("cs_root_heart", 74, 50, 6, "core"), ("cs_banner_pole", 60, 53, 5, "core"), ("cs_banner_pole", 88, 53, 5, "core"),
        *[("ae_lamp_post", x, y, 4, "core") for x in (63, 86) for y in (78, 92, 108, 122)], *[("cs_star_bench", x, 85, 2, "core") for x in (63, 85)],
        ("ab_armour_rack", 40, 86, 4, "core"), ("dh_weapon_rack", 108, 86, 3, "core"), ("cs_armour_pile", 40, 108, 2, "core"), ("cs_name_memorial", 40, 63, 4, "core"), ("cs_name_memorial", 108, 63, 4, "core"),
        # the hole, and what came out of it
        ("cs_gnawer_burrow", 74, 11, 5, "core"), ("cs_gnawer_burrow", 60, 12, 4, "core"), ("cs_gnawer_burrow", 89, 12, 4, "core"), ("cs_mite_eggs", 108, 12, 3, "core"), ("cs_mite_eggs", 122, 20, 3, "core"), ("cs_mite_eggs", 28, 14, 3, "core"),
        ("cs_armour_pile", 66, 33, 2, "core"), ("cs_armour_pile", 84, 33, 2, "core"), ("cs_armour_pile", 42, 28, 2, "core"), ("bone_pile", 100, 27, 2, "core"), ("cs_gnawed_crystal_boulder", 22, 22, 4, "core"),
    ])

KIT = CaveKit("caelora_rootdark", {SPORE: P_SPORE, SOCKET: P_SOCKET, DEEP: P_DEEP})


def _exports(name):
    p = KIT.plans[name]
    return (p["size"], p["door"], p["baked"], KIT.BOSSES[name], KIT.CHESTS[name], KIT.ROOM_NAMES[name],
            lambda: KIT.build(name), lambda: KIT.generate(name))


SPORE_SIZE, SPORE_PORTAL, SPORE_BAKED, SPORE_BOSSES, SPORE_CHESTS, SPORE_ROOMS, build_spore_full, generate_spore = _exports(SPORE)
SOCKET_SIZE, SOCKET_PORTAL, SOCKET_BAKED, SOCKET_BOSSES, SOCKET_CHESTS, SOCKET_ROOMS, build_socket_full, generate_socket = _exports(SOCKET)
DEEP_SIZE, DEEP_PORTAL, DEEP_BAKED, DEEP_BOSSES, DEEP_CHESTS, DEEP_ROOMS, build_deep_full, generate_deep = _exports(DEEP)
CAVES = {SPORE: generate_spore, SOCKET: generate_socket, DEEP: generate_deep}
BUILDS = {SPORE: build_spore_full, SOCKET: build_socket_full, DEEP: build_deep_full}
