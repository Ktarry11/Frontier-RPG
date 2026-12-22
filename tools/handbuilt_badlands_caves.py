"""
Hand-built Badlands caves (claude/badlands_gorge_steppes_brief.md, "One cave per half"). Caves, not dungeons: three bosses pinned by the
map, trash rolled from the cave's own table (zone.fixed_spawns = False). Uldaman is its own module. Kyle, 8 Dec 2026: "Dont make them bare
bones", "still want quality". Rebuilt 22 Dec 2026
(Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible"). Same
names, bosses, loot and quests.

  DUSTBELCH GROTTO  under the ogre mounds in Badlands North (176,24), 39-41. THE HOURGLASS. The Brawl Pit at the bottom with standing room all
                    round it, a neck, and the Feasting Hall above with its larders; the chieftains' den's behind the pit. What you remember:
                    there's a line of skulls down the middle of the den, and one half's spotless and the other's a tip.
  THE BONE HOLLOW   under the dragon bones in the Scar, Badlands South (172,16), 45-47. THE BACKBONE. One great hall down a buried dragon's
                    spine, rib chambers off both sides, the Heart Cavity below and the Skull at the end. What you remember: those are its
                    ribs you're walking under, all the way along, and you fight the thing at the end inside its head.

HARD CONTRACTS (world/portal_manager.py): the door and the start in each plan. THE BUILDING is tools/cave_kit.py.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

GROTTO, HOLLOW = "Dustbelch Grotto", "The Bone Hollow"
CAVES = (GROTTO, HOLLOW)
SLUG = {GROTTO: "dustbelch_grotto", HOLLOW: "bone_hollow"}
BAKED = {n: f"assets/tiles/badlands/baked_{SLUG[n]}" for n in CAVES}
PARENT = {GROTTO: "Badlands North", HOLLOW: "Badlands South"}
SN, STM, CS = "southern_needles/materials/sn_", "stonetalon/materials/st_", "caves/seamless/"


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


_OGRE = [("fe_ogre_skull_totem", 4), ("fe_ogre_hut", 5), ("dw_carcass_heap", 3), ("fe_woodpile", 3), ("dw_ogre_banner", 4), ("fe_bone_pile", 3), ("vot_hide_rack", 3)]
#: the line down the middle of the den
_line = [("bbc_skull_pile", 124, y, 3, "core") for y in (68, 73, 78, 88, 93, 98)]
P_GROTTO = _plan(
    GROTTO, 1237, size=(152, 144), door=(64, 143), start=(64, 139),
    desc="The ogres' warren under the Dustbelch mounds: a feasting hall on top, a brawling pit underneath, and a neck of rock between them that they've had to widen "
         "with their shoulders. Somebody in the back is having an argument, and it sounds like he's losing it to himself.",
    rooms={
        "The Mound Tunnel": room(lobes((64, 126, 18, 9)), "dirt"),
        "The Brawl Pit": room(lobes((60, 88, 42, 27)), "dirt", edge=[]),
        "_sand": room(lobes((60, 88, 25, 14)), "sand", edge=[]),
        "The Neck": room(rect(51, 52, 69, 66, 2), "stone", edge=[]),
        "The Feasting Hall": room(lobes((60, 30, 42, 20)), "hall", edge=[]),
        "The Larders": room(lobes((118, 30, 16, 15)), "stone", edge=[("fe_smokehouse", 5), ("dw_carcass_heap", 3), ("fe_ogre_spit", 4), ("vot_hide_rack", 3), ("mu_kodo_ribcage", 4)]),
        "The Chieftains' Den": room(rect(106, 62, 142, 102, 4), "stone", "wall_den", []),
    },
    links=[([(64, 122), (62, 106)], 14, "dirt"), ([(60, 74), (60, 40)], 13, "stone"), ([(96, 30), (108, 30)], 11, "hall"), ([(98, 84), (114, 82)], 12, "stone"), ([(120, 42), (122, 68)], 10, "stone")],
    floors={"dirt": (SN + "camp_dirt", .76), "sand": (SN + "camp_dirt", 1.02), "stone": (SN + "scree", .74), "hall": (SN + "hoof_churned", .76)},
    walls={"wall": (SN + "undercut", .58), "wall_den": (SN + "layered_stone", .60)},
    bosses=[(60, 88, "Brawlmaster Urg"), (124, 83, "Krog and Vagga, the Two Heads"), (60, 24, "Gorlash the Glutton")], final="Krog and Vagga, the Two Heads", chests=[(126, 22), (24, 84), (138, 66)],
    edge=_OGRE, bits=[("den_leg_bones", 1), ("den_rock_rubble", 1)],
    dressing=_line + [
        # one half
        ("bbc_throne", 113, 72, 6, "core"), ("dh_bedrolls", 111, 92, 3, "core"), ("bbc_weapon_rack", 111, 82, 3, "core"), ("bbc_candelabra", 118, 68, 3, "core"), ("bbc_bookshelf", 118, 97, 4, "core"),
        # and the other
        ("bbc_throne", 135, 72, 6, "core"), ("dw_carcass_heap", 132, 90, 4, "core"), ("vot_broken_cart", 138, 82, 3, "core"), ("fe_bone_pile", 130, 80, 3, "core"), ("den_leg_bones", 134, 96, 2, False), ("den_leg_bones", 129, 74, 2, False), ("loot_crate_barrel", 138, 98, 3, "core"),
        # the pit, and the crowd's side of it
        *[("rf_skull_spears", x, y, 4, "core") for x, y in ((38, 80), (82, 80), (38, 99), (82, 99))], *[("ds_gelkis_drum", x, y, 4, "core") for x, y in ((24, 78), (96, 74))], *[("dw_ogre_banner", x, 68, 5, "core") for x in (44, 77)], ("rf_brazier", 28, 96, 4, "core"), ("rf_brazier", 92, 98, 4, "core"),
        # the feast
        ("fe_ogre_bonfire", 60, 34, 6, "core"), ("fe_ogre_spit", 44, 32, 5, "core"), ("fe_ogre_spit", 77, 32, 5, "core"), ("dw_ogre_cookpot", 32, 26, 4, "core"), ("dw_ogre_cookpot", 88, 26, 4, "core"), ("dw_mess_table", 46, 20, 5, "core"), ("dw_mess_table", 75, 20, 5, "core"), ("mu_kodo_ribcage", 60, 15, 6, "core"),
        ("mu_kodo_ribcage", 30, 38, 4, "core"), ("mu_kodo_ribcage", 92, 38, 4, "core"), ("fe_bone_pile", 52, 42, 3, "core"),
    ])

#: the ribs: a pair every so often, all the way along
_ribs = [("fz_rib_arch", x, y, 9, "core") for x in (30, 52, 96, 118) for y in (56, 78)]
_vert = [("ds_kodo_spine", x, 67, 4, False) for x in range(24, 128, 13)]
_CULT = [("rf_cult_banner", 4), ("fz_carcass_heap", 3), ("den_egg_cluster", 3), ("den_nest_mound", 3), ("fz_rib_arch", 5), ("rf_obsidian_spikes", 4), ("rf_brazier", 3)]
P_HOLLOW = _plan(
    HOLLOW, 1249, size=(180, 136), door=(0, 66), start=(5, 66),
    desc="Down under the dragon bones there are more of them. You're walking up a backbone. The black flight's cult have cut rooms out between the ribs, and "
         "there's a red light coming up through a crack about halfway along.",
    rooms={
        "The Tail": room(lobes((18, 66, 14, 11)), "dirt"),
        "The Spine": room(rect(20, 50, 142, 84, 4), "bone", edge=[]),
        "The Ribs": room(lobes((40, 26, 17, 15), (106, 26, 17, 15), (40, 108, 17, 14), (124, 108, 16, 13)), "dirt"),
        "The Heart Cavity": room(lobes((82, 111, 25, 15)), "ash", "wall_hot", []),
        "The Skull": room(lobes((152, 62, 23, 25)), "skull", "wall_skull", []),
    },
    links=[([(40, 36), (40, 54)], 12, "dirt"), ([(106, 36), (106, 54)], 12, "dirt"), ([(40, 80), (40, 98)], 12, "dirt"), ([(80, 80), (82, 100)], 15, "ash"), ([(122, 80), (124, 98)], 11, "dirt"), ([(54, 26), (92, 26)], 9, "dirt"), ([(54, 110), (62, 111)], 9, "dirt"),
           ([(102, 111), (112, 110)], 9, "dirt")],
    floors={"dirt": (SN + "shaded_red", .72), "bone": ("desolace/ground/ds_bone_dust", .70), "ash": (CS + "rf_ash_floor_a", .74), "skull": ("desolace/ground/ds_bone_dust", .84)},
    walls={"wall": (SN + "undercut", .52), "wall_hot": (CS + "rf_lava_wall_a", .62), "wall_skull": ("desolace/ground/ds_salt_cliff", .46)},
    solid_pools=True, pools=[(68, 112, 6, 5, 0), (96, 112, 6, 5, 0)], water=(CS + "rf_ash_floor_a", .60, CS + "rf_lava_floor_a", 1.05), glows=[("pool", (255, 120, 34), 3.4, .44)],
    bosses=[(153, 62, "Ashvex, Brood of the Scar"), (82, 112, "Flamecaller Ozrath"), (107, 25, "Cinderwing")], final="Ashvex, Brood of the Scar", chests=[(34, 18), (130, 112), (150, 82)],
    edge=_CULT, bits=[("den_leg_bones", 1), ("den_rock_rubble", 1)],
    dressing=_ribs + _vert + [
        # its head
        ("fz_bone_altar", 160, 46, 5, "core"), ("ds_kodo_skull_giant", 164, 62, 6, "core"), *[("rf_obsidian_spikes", x, y, 5, "core") for x, y in ((140, 46), (140, 80), (168, 76))], ("den_egg_cluster", 156, 80, 4, "core"), ("den_egg_cluster", 148, 44, 4, "core"), ("den_eggshell_pile", 162, 52, 2, False),
        # the fire
        ("rf_sacrificial_altar", 82, 101, 5, "core"), ("rf_cult_circle", 82, 118, 6, False), ("rf_cult_banner", 66, 103, 5, "core"), ("rf_cult_banner", 98, 103, 5, "core"),
        # the drake's chains
        *[("bbc_chains", x, 16, 4, "core") for x in (98, 116)], ("rf_shackle_frame", 118, 30, 4, "core"), ("rf_shackle_frame", 95, 30, 4, "core"),
    ])

KIT = CaveKit("badlands", {GROTTO: P_GROTTO, HOLLOW: P_HOLLOW})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
PORTALS = {n: [d] for n, d in PORTAL.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate
