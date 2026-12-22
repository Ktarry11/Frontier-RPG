"""
Hand-built: the Plaguelands' four caves, one off each map (docs/plaguelands_design.md). Caves, not dungeons: one or two bosses
pinned by the map, trash rolled from the cave's own table (zone.fixed_spawns = False), no set packs.

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement
when possible"). The first cut had good shapes and hardly anything in them. Same names, same bosses, same quests; everything
the people outside say about these places is still true, and now you can see it.

  THE WRITHING DEEP     South WPL, 53-55. THE WHEEL. The brood chamber in the middle, spokes out to a ring of rooms, and the
                        ring's whole, so there's always another way round. What you remember: the Larder, where they're hung
                        up in order of size, and the Bride's Pocket, where she's laid out a wedding and wrapped up the guests.
  THE WEEPING CAVE      North WPL, 55-57. THE TWO BANKS. It rains indoors. Two long galleries with a race of water running
                        down between them, three crossings, and everything drains into the pool at the end. People have been
                        leaving lanterns round it for her.
  THE MARRIS CRYPT      West EPL, 56-58. THE CHURCH. A nave, a hall at the crossing, a chapel at the head with an organ and
                        a full choir, and the family down both sides. The sexton's still digging, and he's one grave ahead.
  THE BONE MINES        East EPL, 58-60. THE COLOSSUS. It takes a while to see it: a long straight gallery with pairs of
                        curved ones off it. They aren't mining round a skeleton. They're building one, and you're in its ribs.

THE BUILDING is tools/cave_kit.py. Bake: PYTHONPATH=. python3 tools/cave_kit.py bake tools.handbuilt_plaguelands_caves
HARD CONTRACTS (world/portal_manager.py): DOOR and START, one door each.
"""
from tools.cave_kit import CaveKit, lobes, rect, room

WRITHING, WEEPING, MARRIS, BONE = "The Writhing Deep", "The Weeping Cave", "The Marris Crypt", "The Bone Mines"
CAVES = (WRITHING, WEEPING, MARRIS, BONE)
SLUG = {WRITHING: "writhing_deep", WEEPING: "weeping_cave", MARRIS: "marris_crypt", BONE: "bone_mines"}
BAKED = {n: f"assets/tiles/plaguelands/baked_{SLUG[n]}" for n in CAVES}
PARENT = {WRITHING: "Western Plaguelands South", WEEPING: "Western Plaguelands North",
          MARRIS: "Eastern Plaguelands West", BONE: "Eastern Plaguelands East"}
TF = "tirisfal/materials/tf_"
#: the way in from the open map: cave -> (parent tile, the mouth's sprite, w, h). Open ground, so that coming back
#: out (two tiles north of the mouth, world/portal_manager._offset_spawn) puts you on your feet.
MOUTHS = {WRITHING: ((150, 53), "ent_spider_lair", 8, 6), WEEPING: ((146, 28), "ent_wailing_maw", 8, 6),
          MARRIS: ((66, 122), "ent_crypt_mausoleum", 8, 6), BONE: ((106, 60), "ent_collapsed_mine", 8, 6)}


def _plan(name, seed, **kw):
    return dict(region=PARENT[name], slug=SLUG[name], baked=BAKED[name], seed=seed, **kw)


# ============================================================================================ THE WRITHING DEEP
_WEB = [("den_web_boulder", 3), ("den_egg_cluster", 2), ("spider_husk", 3), ("den_web_cocoon", 3), ("den_chitin_husk", 2),
        ("den_stalagmites", 3), ("ek_web_boulder", 3), ("den_eggshell_pile", 2)]
_EGGS = [("den_egg_cluster", 3), ("ek_egg_sacs", 3), ("den_eggshell_pile", 2), ("spider_nest", 3), ("den_egg_cluster", 2)]
_HUSKS = [("den_chitin_husk", 3), ("spider_husk", 4), ("den_chitin_husk", 2), ("skull_pile", 2), ("spider_husk", 3)]
_FARM = [("pl_fence_broken", 2), ("pl_wheat_stook", 3), ("pl_pumpkin_rot", 2), ("den_buried_crate", 2)]
P_WRITHING = _plan(
    WRITHING, 401, size=(132, 124), door=(66, 123), start=(66, 119),
    desc="Burrows under the Writhing Haunt, dug by crypt fiends in the shape of a web. Everything down here leads back to the "
         "brood chamber in the middle, and somebody keeps the place very tidy.",
    rooms={
        "The Crawl": room(lobes((66, 112, 13, 8)), "earth"),
        "The Brood Chamber": room(lobes((66, 62, 20, 15), (55, 71, 9, 7), (78, 54, 9, 7)), "web", "wall_web", _EGGS),
        "The Larder": room(lobes((27, 94, 17, 11), (39, 103, 8, 6)), "bone", edge=[]),
        "The Nursery": room(lobes((18, 58, 12, 15), (28, 47, 8, 7)), "web", "wall_web", _EGGS),
        "The Moulting Floor": room(lobes((36, 21, 19, 12), (22, 30, 9, 8)), "earth", edge=_HUSKS),
        "The Bride's Pocket": room(rect(92, 5, 122, 33, 4), "aisle", "wall_web", []),
        "_the aisle": room(rect(104, 12, 110, 33), "carpet", "wall_web"),
        "The Fallen Cellar": room(lobes((112, 74, 14, 14), (103, 88, 8, 6)), "cellar", edge=_FARM),
    },
    links=[([(66, 105), (66, 74)], 7, "earth"),
           # the ring
           ([(58, 110), (42, 104)], 7, "earth"), ([(22, 86), (17, 70)], 7, "earth"), ([(20, 46), (22, 34)], 7, "earth"),
           ([(52, 20), (74, 22), (90, 38), (108, 62)], 7, "earth"), ([(102, 90), (92, 105), (76, 112)], 7, "earth"),
           # the tunnel off the ring to the bride, and the spokes
           ([(88, 36), (98, 30)], 5, "web"),
           ([(50, 62), (28, 58)], 6, "earth"), ([(56, 52), (42, 30)], 6, "earth"), ([(84, 62), (102, 72)], 6, "earth"),
           ([(52, 72), (38, 88)], 6, "earth")],
    floors={"earth": (TF + "scourge_earth", .92), "web": (TF + "cobweb_floor", .86), "bone": (TF + "bone_dirt", .88),
            "aisle": (TF + "crypt_floor", .80), "carpet": (TF + "cobweb_floor", 1.08), "cellar": (TF + "rotten_planks", .80)},
    walls={"wall": (TF + "cave_wall", .72), "wall_web": (TF + "cobweb_floor", .50)},
    pools=[(66, 47, 6, 2.6, 0), (118, 84, 3, 2, 0)], water=(TF + "plague_slime", .62, TF + "plague_slime", .85),
    glows=[("pool", (120, 190, 70), 2.6, .55)],
    bosses=[(66, 62, "Broodlord Szarak"), (107, 12, "The Silken Bride")], final="Broodlord Szarak",
    chests=[(20, 98), (16, 34), (122, 74)],
    edge=_WEB, bits=[("den_eggshell_pile", 1), ("skull_pile", 1), ("den_leg_bones", 1), ("web_tangle", 2)],
    dressing=[
        # the Larder: hung up in order of size, smallest by the door, with gaps left at the big end
        ("cocoon_victim", 40, 96, 2, "core"), ("cocoon_victim", 35, 95, 3, "core"), ("cocoon_victim", 29, 95, 3, "core"),
        ("cocoon_victim", 22, 95, 4, "core"), ("cocoon_victim", 15, 95, 5, "core"), ("den_web_cocoon", 36, 88, 3, "core"),
        ("den_web_cocoon", 30, 87, 3, "core"), ("den_web_cocoon", 24, 88, 4, "core"), ("den_web_cocoon", 39, 105, 3, "core"),
        ("pl_butcher_block", 30, 103, 3, "core"), ("pl_corpse_sacks", 22, 103, 3, "core"), ("skull_pile", 44, 101, 2, "core"),
        # the wedding: pews either side of the aisle, a full house, and the top table
        ("pl_ruin_arch", 107, 9, 5, "wall"), ("web_curtain", 98, 10, 4, "core"), ("web_curtain", 116, 10, 4, "core"),
        ("sm_candelabra", 102, 13, 3, "core"), ("sm_candelabra", 112, 13, 3, "core"),
        ("sm_pew", 99, 18, 3, "core"), ("sm_pew", 115, 18, 3, "core"), ("den_web_cocoon", 99, 22, 3, "core"),
        ("cocoon_victim", 115, 22, 3, "core"), ("sm_pew", 99, 26, 3, "core"), ("sm_pew", 115, 26, 3, "core"),
        ("cocoon_victim", 96, 30, 3, "core"), ("den_web_cocoon", 118, 30, 3, "core"), ("banquet_table", 119, 15, 3, "core"),
        # the cellar that came down through the roof, farm and all
        ("ek_farm_cart", 114, 66, 3, "core"), ("pl_farmhouse_burned", 119, 78, 6, "core"), ("scarecrow", 106, 72, 4, "core"),
        ("pl_wheat_stook", 104, 86, 3, "core"),
        # the brood chamber
        ("spider_nest", 48, 58, 5, "core"), ("spider_nest", 82, 68, 5, "core"), ("ek_egg_sacs", 60, 54, 3, "core"),
        ("ek_egg_sacs", 74, 72, 3, "core"), ("den_web_wall", 54, 50, 4, "core"), ("den_web_wall", 78, 50, 4, "core"),
        ("den_web_boulder", 52, 66, 4, "core"), ("den_web_boulder", 80, 60, 4, "core"), ("ek_egg_sacs", 56, 74, 3, "core"),
        ("den_egg_cluster", 70, 52, 3, "core"), ("cocoon_victim", 62, 73, 4, "core"), ("cocoon_victim", 71, 74, 4, "core"),
        ("web_tangle", 60, 114, 3, "core"), ("den_web_wall", 74, 109, 3, "core"), ("cocoon_victim", 57, 110, 3, "core"),
        ("spider_husk", 36, 17, 5, "core"), ("den_stalagmites", 66, 24, 4, "core"), ("den_torch", 70, 108, 2, "core"),
    ])

# ============================================================================================ THE WEEPING CAVE
_WET = [("grotto_kelp_stalks", 3), ("den_stalagmites", 3), ("den_glow_mushrooms", 2), ("ps_reed_clump", 2), ("den_rock_rubble", 2),
        ("den_stalagmite_pair", 3), ("ps_bog_oak_stump", 3)]
_LOW = [("den_stalagmites", 3), ("grotto_tide_pool", 2), ("den_glow_mushrooms", 2), ("grotto_pirate_skeletons", 3), ("ps_reed_clump", 3),
        ("den_rock_rubble", 2)]
P_WEEPING = _plan(
    WEEPING, 409, size=(152, 104), door=(16, 103), start=(16, 99),
    desc="A long cave in the hill above the Thondroril where it never stops raining. It comes off the roof and runs down the walls, "
         "and two galleries go along either side of the water, down to the pool that everything drains into.",
    rooms={
        "The Drip": room(lobes((16, 91, 11, 9)), "stone"),
        "The Lower Gallery": room(lobes((34, 78, 24, 10), (66, 74, 22, 10), (98, 76, 21, 9)), "mud", edge=_LOW),
        "The Upper Gallery": room(lobes((30, 30, 21, 10), (62, 27, 23, 10), (96, 29, 21, 9)), "moss"),
        "The Race": room(lobes((24, 53, 15, 8), (50, 53, 18, 7), (80, 53, 20, 7), (104, 53, 14, 7)), "shore", edge=[]),
        "The Weeping Pool": room(lobes((126, 52, 21, 27)), "shore", "wall_wet", []),
        "The Hermit's Cell": room(rect(52, 3, 76, 13, 2), "planks", edge=[]),
    },
    links=[([(18, 84), (24, 80)], 8, "stone"), ([(16, 72), (13, 52), (16, 36)], 7, "stone"),
           # the crossings, where the water's shallow
           ([(36, 32), (36, 74)], 8, "stone"), ([(65, 30), (65, 72)], 8, "stone"), ([(96, 32), (96, 72)], 8, "stone"),
           ([(110, 74), (120, 68)], 9, "mud"), ([(110, 32), (118, 38)], 9, "moss"), ([(64, 10), (64, 22)], 5, "planks")],
    floors={"stone": (TF + "cave_floor", .86), "mud": (TF + "mud_puddles", .80), "moss": (TF + "marsh_moss", .84),
            "shore": (TF + "shore_mud", .74), "planks": (TF + "rotten_planks", .86)},
    walls={"wall": (TF + "rock_wall", .66), "wall_wet": (TF + "cave_wall", .58)},
    pools=[(23, 53, 15, 4.6, 0), (51, 53, 17, 4.6, 0), (81, 53, 18, 4.6, 0), (106, 53, 14, 4.2, 0), (130, 52, 15, 20, 0),
           (118, 29, 3, 2, 0)],
    water=(TF + "pond_shallow", .80, TF + "pond_deep", .72),
    glows=[("pool", (110, 165, 215), 2.4, .35)],
    bosses=[(112, 44, "The Weeper"), (68, 8, "The Drowned Hermit")], final="The Weeper",
    chests=[(14, 28), (66, 80), (132, 28)],
    edge=_WET, bits=[("den_rock_rubble", 1), ("ps_reed_clump", 1), ("grotto_tide_pool", 1), ("den_glow_mushrooms", 1)],
    dressing=[
        # what people have left for her, all round the pool
        ("ps_bog_lantern_post", 113, 36, 4, "core"), ("ps_bog_lantern_post", 122, 31, 4, "core"), ("ps_bog_lantern_post", 136, 31, 4, "core"),
        ("ps_bog_lantern_post", 112, 65, 4, "core"), ("ps_bog_lantern_post", 122, 75, 4, "core"), ("ps_bog_lantern_post", 137, 75, 4, "core"),
        ("ql_lantern_post", 110, 61, 3, "core"), ("pl_darrowshire_doll", 115, 39, 2, "core"), ("ek_angel_statue", 108, 41, 5, "core"),
        ("ps_fallen_lantern", 118, 62, 2, "core"),
        # the hermit at home: his nets, his ledger and eleven years of barrels
        ("grotto_fishing_net", 56, 9, 3, "core"), ("grotto_barrel_stack", 73, 8, 3, "core"), ("scholo_desk", 60, 7, 3, "core"),
        ("ps_hide_rack", 72, 12, 3, "core"),
        # along the galleries
        ("grotto_ship_bow", 84, 80, 4, "core"), ("grotto_pirate_skeletons", 46, 82, 3, "core"), ("vz_flooded_stair", 28, 24, 4, "core"),
        ("grotto_tide_pool", 80, 23, 3, "core"), ("grotto_barnacle_pillar", 50, 70, 5, "core"), ("grotto_barnacle_pillar", 80, 34, 5, "core"),
        ("grotto_barnacle_pillar", 20, 86, 5, "core"), ("grotto_barnacle_pillar", 104, 68, 5, "core"), ("ps_bog_lantern_post", 10, 94, 4, "core"),
        ("ps_bog_lantern_post", 41, 62, 4, "core"), ("ps_bog_lantern_post", 70, 43, 4, "core"), ("ps_bog_lantern_post", 101, 62, 4, "core"),
    ])

# ============================================================================================ THE MARRIS CRYPT
_NICHE = [("sm_sarcophagus", 3), ("candelabra", 3), ("fr_burial_niche", 3), ("skull_pile", 2), ("sm_sarcophagus", 3), ("ek_grave_hand", 2)]
P_MARRIS = _plan(
    MARRIS, 419, size=(124, 124), door=(62, 123), start=(62, 119),
    desc="The Marris family's crypt under the stead, laid out like a church, with the family down both sides of it. They don't stay "
         "in their niches any more. There's a choir, and somebody's digging.",
    rooms={
        "The Stair Foot": room(rect(50, 104, 74, 118, 2), "flags", edge=[]),
        "The Long Nave": room(rect(53, 72, 71, 104), "flags", edge=[]),
        "_the runner": room(rect(60, 74, 64, 118), "marble"),
        "The Sexton's Hall": room(rect(40, 43, 84, 73, 4), "gravel", "wall_oss", []),
        "_the crossing": room(rect(54, 50, 70, 66, 3), "marble", "wall_oss"),
        "The Choir Chapel": room(rect(42, 6, 82, 32, 3), "marble", "wall_oss", []),
        "The West Niches": room(rect(8, 30, 28, 96, 1), "flags", edge=_NICHE),
        "The East Niches": room(rect(96, 30, 116, 96, 1), "flags", edge=_NICHE),
        "The Next Row": room(rect(8, 102, 40, 116, 2), "earth", edge=[]),
        "The Family Supper": room(rect(86, 102, 116, 116, 2), "carpet", edge=[]),
    },
    links=[([(62, 32), (62, 44)], 9, "marble"), ([(27, 58), (42, 58)], 7, "flags"), ([(82, 58), (97, 58)], 7, "flags"),
           ([(27, 88), (54, 88)], 7, "flags"), ([(70, 88), (97, 88)], 7, "flags"),
           ([(18, 32), (18, 19), (44, 19)], 7, "flags"), ([(106, 32), (106, 19), (80, 19)], 7, "flags"),
           ([(18, 94), (18, 104)], 7, "earth"), ([(106, 94), (106, 104)], 7, "flags"),
           ([(38, 111), (52, 111)], 6, "earth"), ([(72, 111), (88, 111)], 6, "flags")],
    floors={"flags": (TF + "crypt_floor", .84), "marble": (TF + "mausoleum_marble", .82), "gravel": (TF + "grave_gravel", .78),
            "earth": (TF + "graveyard_earth", .86), "carpet": (TF + "scarlet_floor", .58)},
    walls={"wall": (TF + "crypt_wall", .62), "wall_oss": (TF + "ossuary_wall", .66)},
    bosses=[(62, 58, "Sexton Hollowell"), (62, 17, "The Bone Choir")], final="Sexton Hollowell",
    chests=[(12, 62), (112, 62), (101, 113)], bits=[("skull_pile", 1), ("den_leg_bones", 1)],
    dressing=[
        # the choir: an organ at the head, stalls facing each other, pews behind, and glass with no daylight behind it
        ("hg_organ", 62, 11, 6, "wall"), ("sm_glass_window", 52, 10, 4, "wall"), ("sm_glass_window", 72, 10, 4, "wall"),
        ("hg_choir_stall", 50, 17, 3, "core"), ("hg_choir_stall", 74, 17, 3, "core"), ("hg_choir_stall", 50, 22, 3, "core"),
        ("hg_choir_stall", 74, 22, 3, "core"), ("sm_lectern", 56, 14, 3, "core"), ("sm_candelabra", 68, 14, 3, "core"),
        ("sm_pew", 54, 28, 3, "core"), ("sm_pew", 70, 28, 3, "core"), ("sm_candelabra", 46, 28, 3, "core"),
        ("sm_candelabra", 78, 28, 3, "core"),
        # the sexton's hall: spoil, a cart, the tools, and a ring of open ones
        ("ek_open_grave", 46, 52, 3, "core"), ("ek_open_grave", 46, 60, 3, "core"), ("ek_open_grave", 46, 68, 3, "core"),
        ("ek_open_grave", 78, 52, 3, "core"), ("ek_open_grave", 78, 68, 3, "core"), ("rf_tool_rack", 56, 47, 3, "core"),
        ("ek_plague_cart", 70, 47, 3, "core"), ("sm_candelabra", 54, 69, 3, "core"), ("sm_candelabra", 71, 69, 3, "core"),
        # the nave
        ("sm_saint_statue", 55, 78, 5, "core"), ("sm_saint_statue", 69, 78, 5, "core"), ("sm_saint_statue", 55, 97, 5, "core"),
        ("sm_saint_statue", 69, 97, 5, "core"), ("candelabra", 54, 113, 3, "core"), ("candelabra", 70, 107, 3, "core"),
        *[("sm_pew", x, y, 3, "core") for x in (56, 68) for y in (83, 94, 102)],
        ("sm_pew", 54, 25, 3, "core"), ("sm_pew", 70, 25, 3, "core"),
        # the next row: neat, evenly spaced, and the last one has a lantern by it and nobody in it
        ("ek_open_grave", 14, 113, 3, "core"), ("ek_open_grave", 21, 113, 3, "core"), ("ek_open_grave", 28, 113, 3, "core"),
        ("ek_open_grave", 35, 106, 3, "core"), ("ps_bog_lantern_post", 31, 106, 3, "core"), ("gravestone_cluster", 11, 106, 3, "core"),
        ("sm_saint_statue", 26, 106, 3, "core"),
        # the family, sat down to eat
        ("banquet_table", 101, 108, 4, "core"), ("hg_throne", 101, 104, 3, "core"), ("sm_candelabra", 95, 108, 3, "core"),
        ("sm_candelabra", 108, 111, 3, "core"), ("sm_bookshelf", 113, 107, 3, "core"), ("dg_chandelier", 101, 115, 2, "core"),
        ("scholo_golem_table", 92, 114, 3, "core"),
        # down the middle of the niches, so that there's a way up one side and back down the other
        *[("sm_sarcophagus", x, y, 3, "core") for x in (18, 106) for y in (40, 48, 67, 75)],
    ])

# ============================================================================================ THE BONE MINES
_MINE = [("rf_ore_cart", 3), ("pl_skull_pile", 2), ("rf_supply_crates", 3), ("skull_pile", 2), ("rf_tool_rack", 3), ("pl_corpse_sacks", 3)]
_ribs = []
for _y in (116, 97, 78, 59):
    for _s in (-1, 1):
        _ribs.append(([(78 + _s * 6, _y), (78 + _s * 24, _y - 6), (78 + _s * 42, _y - 2), (78 + _s * 52, _y + 6)], 7, "bone"))
P_BONE = _plan(
    BONE, 421, size=(156, 160), door=(78, 159), start=(78, 155),
    desc="The Scourge's mine under the Pestilent Scar. There's one long gallery, and there are others off it in pairs, and they all "
         "curve the same way. It's a while before you work out what you're walking about in.",
    rooms={
        "The First Workings": room(lobes((78, 142, 24, 12), (56, 136, 11, 9), (100, 136, 11, 9)), "rubble"),
        "The Spine": room(rect(70, 46, 86, 136, 2), "spine", "wall_bone", []),
        "The West Cut": room(lobes((25, 121, 9, 8), (25, 66, 9, 9)), "rubble"),
        "The East Cut": room(lobes((131, 121, 9, 8), (131, 66, 9, 9)), "rubble"),
        "The Ossifier's Workshop": room(lobes((14, 92, 11, 13)), "ritual", "wall_bone", []),
        "The Weighing Floor": room(lobes((132, 38, 15, 11)), "planks", edge=[]),
        "The Marrow Pit": room(lobes((78, 21, 28, 16), (78, 36, 15, 7)), "marrow", "wall_bone", []),
    },
    links=_ribs + [
        # the cuts that join the ribs' tips, so that every rib's a way through
        ([(26, 118), (25, 103), (25, 84), (25, 70)], 7, "rubble"), ([(130, 118), (131, 103), (131, 84), (131, 70)], 7, "rubble"),
        ([(26, 91), (20, 91)], 6, "ritual"), ([(78, 48), (78, 38)], 11, "spine"),
        ([(131, 60), (132, 46)], 7, "rubble"), ([(120, 36), (96, 28)], 7, "rubble"), ([(26, 60), (40, 38), (58, 28)], 7, "rubble")],
    floors={"rubble": (TF + "rocky_ground", .80), "bone": (TF + "bone_dirt", .92), "spine": (TF + "bone_dirt", 1.05),
            "ritual": (TF + "ritual_floor", .84), "planks": (TF + "rotten_planks", .84), "marrow": (TF + "scourge_earth", .86)},
    walls={"wall": (TF + "rock_wall", .62), "wall_bone": (TF + "ossuary_wall", .84)},
    # its eyes, and they're lit
    pools=[(65, 18, 5.5, 4.6, 0), (91, 18, 5.5, 4.6, 0)], water=(TF + "plague_slime", .80, TF + "plague_slime", 1.10),
    glows=[("pool", (110, 235, 90), 3.4, .85)],
    bosses=[(78, 27, "Overseer Marrowgrim"), (13, 92, "The Ossifier")], final="Overseer Marrowgrim",
    chests=[(131, 126), (25, 62), (140, 36)],
    edge=_MINE, bits=[("skull_pile", 1), ("den_leg_bones", 1), ("pl_skull_pile", 1), ("den_rock_rubble", 1)],
    dressing=[
        # its backbone, one post at a time
        *[("fz_rib_arch", x, y, 4, "core") for y in (126, 107, 88, 69) for x in (73, 83)],
        *[(n, 78 + side * dx, y - 3 + dy, 2, "core") for y, n, dx, dy in ((116, "pl_skull_pile", 26, 0), (97, "rf_tool_rack", 34, 0),
                                                                          (78, "pl_corpse_sacks", 26, 0), (59, "den_torch", 34, 0)) for side in (-1, 1)],
        *[("den_torch", 78 + side * 18, y - 7, 2, "core") for y in (116, 97, 78, 59) for side in (-1, 1)],
        ("rf_ore_cart", 74, 116, 3, "core"), ("rf_ore_cart", 82, 78, 3, "core"), ("den_torch", 72, 98, 2, "core"), ("den_torch", 84, 98, 2, "core"),
        # the workshop: a table with half a hand on it, jars, a circle
        ("scholo_golem_table", 10, 86, 3, "core"), ("scholo_specimen_jars", 17, 84, 3, "core"), ("scholo_alchemy_table", 9, 100, 3, "core"),
        ("scholo_iron_cage", 18, 102, 3, "core"), ("fz_bone_altar", 6, 93, 3, "core"), ("strat_ziggurat_brazier", 21, 97, 3, "core"),
        # the weighing floor: carts in, sacks out, and he's written it all down
        ("pl_meat_wagon", 124, 36, 4, "core"), ("rf_ore_cart", 139, 34, 3, "core"), ("rf_ore_cart", 139, 41, 3, "core"),
        ("scholo_desk", 131, 32, 3, "core"), ("pl_corpse_sacks", 126, 43, 3, "core"), ("pl_corpse_sacks", 143, 38, 3, "core"),
        ("rf_supply_crates", 134, 45, 3, "core"),
        # the pit, inside its head
        ("pl_necro_obelisk", 58, 27, 5, "core"), ("pl_necro_obelisk", 98, 27, 5, "core"), ("pl_bone_barricade", 70, 39, 3, "core"),
        ("pl_bone_barricade", 86, 39, 3, "core"), ("pl_ghoul_pit", 78, 13, 4, "core"), ("rf_ore_cart", 88, 32, 3, "core"),
        ("fz_rib_arch", 70, 11, 5, "core"), ("fz_rib_arch", 86, 11, 5, "core"), ("strat_ziggurat_brazier", 68, 32, 3, "core"),
        # the way in
        ("fz_collapsed_support", 66, 148, 4, "core"), ("fz_collapsed_support", 90, 148, 4, "core"), ("pl_scourge_banner", 70, 136, 4, "core"),
        ("pl_scourge_banner", 86, 136, 4, "core"), ("pl_cauldron_live", 54, 134, 3, "core"),
    ])

KIT = CaveKit("plaguelands", {WRITHING: P_WRITHING, WEEPING: P_WEEPING, MARRIS: P_MARRIS, BONE: P_BONE})
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES, KIT.CHESTS, KIT.ROOM_NAMES
SIZE = {n: p["size"] for n, p in KIT.plans.items()}
DESC = {n: p["desc"] for n, p in KIT.plans.items()}
PORTAL = {n: p["door"] for n, p in KIT.plans.items()}
START = {n: p["start"] for n, p in KIT.plans.items()}
build, generate = KIT.build, KIT.generate


if __name__ == "__main__":
    for n in CAVES:
        z, _b = build(n)
        walk = sum(1 for y in range(z.height) for x in range(z.width) if z.is_walkable(x, y))
        print(n, z.width, "x", z.height, "| walkable", walk, "| props", len(z.landmarks), "| skipped",
              [s[1:] for s in KIT.E.SKIPPED if s[0] == n])
