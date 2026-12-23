"""
Hand-built Stratholme, both halves, levels 57-60 (docs/plaguelands_design.md). Rebuilt 22 Dec 2026 on
tools/cave_kit.py: a city now, with houses down its streets and some of them still on fire. Same rooms, bosses, fights and loot. What you
remember: everything on Market Row's burned but the Postmaster's, and his post is stacked and ready to go. There's a queue of meat wagons nose
to tail down the whole of the Gauntlet. And the Baron keeps a stall for his horse, with fresh hay in it.

Kyle, 16 Nov 2026: "Ensure that scholomance and Stratholme live up to their wow parts. Multiple bosses." And: "Dead is
two layers as it's massive. Live is one layer as its smaller." So classic's whole roster, in classic's order, seven a
side, through classic's streets (warcraft.wiki.gg's subzones; the classic guides for who stands where). The chest
token of the T0 set drops on both sides (20% a boss, always from the last). The Scarlet side pays the Order of the
Pale Flame, the Scourge side the Argent Dawn.

THE MAIN GATE: STRATHOLME (190x150), the living side, one map. The city's streets, then the Scarlet Bastion.
    the Main Gate (in, from East EPL's road) -> King's Square -> Market Row -> Crusaders' Square -> the Bastion:
    the Hall of the Crimson Legion, the Hoard west, the Archives east, the Hall of High Command north
        the Main Gate                 1 Skul                      a skeleton the gate guard never buried
        King's Square                 2 Hearthsinger Forresten    a bard's ghost: his song takes the party's nerve
        Market Row                    3 The Unforgiven            a death knight's shade with his court around him
        Crusaders' Square             4 Timmy the Cruel           the ghoul that runs out of the side street
        the Hoard                     5 Cannon Master Willey      the Bastion's cannons and the riflemen who load them
        the Archives                  6 Archivist Galford         burns the archive rather than let you read it
        the Hall of High Command      7 Grand Crusader Dathrohan  at 40% he is Balnazzar (the boss phases)

THE SERVICE ENTRANCE (190x130), the dead side's first floor: the streets the Scourge holds, and its three ziggurats.
    the Service Entrance (in) -> Elders' Square and the Alonsus Chapel -> the Gauntlet Gate -> the Gauntlet -> the
    three ziggurats off it -> the Portcullis -> down to Slaughter Square
        Elders' Square                8 Magistrate Barthilas      the city's magistrate, still keeping the key
        the Gauntlet                  9 Stonespine                a gargoyle that walks the street between ziggurats
        Nerub'enkan's Ziggurat       10 Nerub'enkan               crypt lord: scarabs and webs
        Anastari's Ziggurat          11 Baroness Anastari         banshee: she possesses one of you
        Maleki's Ziggurat            12 Maleki the Pallid         lich: frost, and drains your mana

SLAUGHTER SQUARE (140x124), the dead side's second floor: the square and the Slaughterhouse.
    the Portcullis Yard (up) -> Slaughter Square, its houses and its abomination pens -> the Slaughterhouse ->
    the fast exit, one way out to East EPL past the Baron
        Slaughter Square             13 Ramstein the Gorger       the abomination the square is kept for
        the Slaughterhouse           14 Baron Rivendare           the Baron, and his deathcharger
"""
from tools.cave_kit import CaveKit, rect, room

LIVE = "Stratholme"
DEAD_1 = "Stratholme: Service Entrance"
DEAD_2 = "Stratholme: Slaughter Square"
FLOORS = (LIVE, DEAD_1, DEAD_2)
REGION = "Eastern Plaguelands West"
BAKED = {LIVE: "assets/tiles/stratholme/baked_live", DEAD_1: "assets/tiles/stratholme/baked_service_entrance",
         DEAD_2: "assets/tiles/stratholme/baked_slaughter_square"}
LEVELS = {LIVE: [57, 59], DEAD_1: [58, 59], DEAD_2: [59, 60]}
#: where each half's door is in East EPL's west map (tools/handbuilt_epl_west.LATER_PORTALS)
OUTSIDE = {LIVE: (40, 5), DEAD_1: (88, 5)}

M, DG, PG = "durotar_caves/materials/", "plaguelands/dungeon_ground/", "plaguelands/ground/"
_quiet = dict(edge=[], bits=[])


def _p(level, x, y, *who):
    """A pull: whoever's in it, in a loose knot round the spot"""
    return (level, [(x + dx, y + dy, n) for n, (dx, dy) in zip(who, ((0, 0), (4, 1), (-4, 1)))])


def _rows(prop, h, xs, ys, how="core"):
    return [(prop, x, y, h, how) for y in ys for x in xs]


def _zig(name, x0, y0, floor, edge):
    """A ziggurat, from above: three steps up and a floor of its own on the top"""
    k = name[:3]
    return {name: room(rect(x0, y0, x0 + 34, y0 + 34, 4), "zig", "zig_w", edge=edge), f"_{k}1": room(rect(x0 + 5, y0 + 5, x0 + 29, y0 + 29, 3), "step", **_quiet), f"_{k}2": room(rect(x0 + 9, y0 + 9, x0 + 25, y0 + 25, 2), floor, **_quiet)}


def _braziers(x0, y0):
    return [("strat_ziggurat_brazier", x0 + dx, y0 + dy, 5, "core") for dx in (7, 27) for dy in (9, 28)]


_RUIN = [("strat_rubble", 4), ("ek_burnt_cottage", 7), ("strat_rubble", 4), ("pl_stall_burned", 5), ("pl_ruin_wall", 5)]
_SCOURGE = [("strat_rubble", 4), ("pl_scourge_banner", 5), ("ek_burnt_cottage", 7), ("pl_necro_obelisk", 6), ("pl_corpse_sacks", 3)]
_CRIMSON = [("hg_banner", 6), ("sm_weapon_rack", 4), ("sm_supply_crates", 4)]
_WALLS = {"wall": (M + "strat_wall_dgsl", .52), "zig_w": (PG + "pl_scourge_slab", .60)}
_AIR = dict(shade={"layer": "shade_cave_vignette", "strength": 0.24}, light={"layer": "light_crystal_cave", "strength": 0.08, "breathe": 0.3})
_EMBERS = {"sprites": ["p_mote_holy", "p_dust_puff"], "count": 7, "size": 0.35, "fall": -3, "wind": 3, "sway": 8, "spin": 0}

#: no floor with a pattern that repeats like wallpaper (Kyle)
PLANS = {
    LIVE: dict(
        seed=831, size=(190, 150), door=(30, 149), start=(30, 143),
        desc="Stratholme's streets from the Main Gate to the Scarlet Bastion, where the Crusade still holds the east of the city against the dead in the west of it.",
        rooms={"The Main Gate": room(rect(14, 126, 48, 148, 2), "market", edge=[("strat_rubble", 4), ("dg_wall_torch", 3), ("pl_ruin_wall", 5)]), "King's Square": room(rect(8, 60, 78, 118, 4), "market", edge=_RUIN), "_fount": room(rect(30, 78, 56, 100, 5), "ash", **_quiet), "Market Row": room(rect(76, 80, 130, 98), "burned", edge=[]),
               "The Baker's": room(rect(79, 63, 95, 78, 1), "wood", edge=[("strat_rubble", 3), ("strat_grain_cart", 3)]), "The Smithy": room(rect(107, 63, 123, 78, 1), "wood", edge=[("sm_weapon_rack", 4), ("strat_rubble", 3)]), "The Apothecary": room(rect(83, 100, 99, 115, 1), "wood", edge=[("scholo_specimen_jars", 4), ("strat_rubble", 3)]),
               "The Postmaster's": room(rect(109, 100, 125, 115, 1), "clean", edge=[("bs_crate_stack", 3), ("cs_scroll_crate", 3), ("cs_note_board", 4)]), "Crusaders' Square": room(rect(126, 56, 183, 116, 4), "bastion", edge=_CRIMSON + [("ek_scarlet_tent", 6)]), "_monument": room(rect(144, 76, 164, 94, 4), "stone", **_quiet),
               "Hall of the Crimson Legion": room(rect(118, 27, 166, 49, 2), "bastion", edge=[("hg_banner", 6), ("sm_glass_window", 6), ("sm_candelabra", 4)]), "The Hoard": room(rect(84, 23, 110, 48, 2), "iron", edge=[("sm_supply_crates", 4), ("bs_powder_barrels", 3), ("sm_supply_crates", 4), ("st_powder_kegs", 3)]),
               "The Archives": room(rect(170, 20, 188, 50, 2), "clean", edge=[("sm_bookshelf", 5), ("sm_bookshelf", 5), ("cs_scroll_crate", 3)]), "Hall of High Command": room(rect(118, 2, 166, 20, 2), "mosaic", edge=[("hg_banner", 6), ("sm_candelabra", 4), ("gz_guardian_statue", 5)])},
        links=[([(30, 130), (30, 112)], 12, "market"), ([(74, 89), (80, 89)], 14, "burned"), ([(124, 89), (132, 89)], 14, "burned"), ([(87, 74), (87, 84)], 6, "wood"), ([(115, 74), (115, 84)], 6, "wood"), ([(91, 94), (91, 104)], 6, "wood"), ([(117, 94), (117, 104)], 6, "clean"), ([(152, 60), (152, 44)], 10, "bastion"), ([(122, 37), (106, 37)], 8, "bastion"), ([(162, 37), (174, 37)], 8, "bastion"), ([(142, 32), (142, 14)], 10, "mosaic")],
        glows=[("burned", (255, 130, 50), 1.8, .12)],
        floors={"market": (M + "strat_market_dgsl", .92), "ash": (M + "mh_flag_dgsl", .84), "burned": (M + "strat_burned_cobble_dgsl", .96), "wood": (M + "strat_charred_wood_dgsl", .96), "clean": (DG + "sm_parquet", .96), "bastion": (M + "mh_flag_dgsl", .90), "stone": (M + "pl_lightshope_stone_sl", .70), "iron": (DG + "sm_armory", 1.0), "mosaic": ("frontier_town/interiors/floor_carpet_red", .60)}, walls=_WALLS, cfg=dict(ao=0.40, lip_col=(0.62, 0.50, 0.44), deep_dark=0.40, foam_col=(180, 170, 160)),
        bosses=[(30, 134, "Skul"), (24, 72, "Hearthsinger Forresten"), (103, 89, "The Unforgiven"), (136, 84, "Timmy the Cruel"), (96, 34, "Cannon Master Willey"), (179, 36, "Archivist Galford"), (142, 10, "Grand Crusader Dathrohan")], final="Grand Crusader Dathrohan", chests=[(82, 66), (121, 112), (88, 45), (184, 47)],
        dressing=[("strat_fountain", 43, 90, 9, "core"), ("strat_gates", 30, 127, 11, False), *[("dw_great_pyre", x, y, h, "core") for x, y, h in ((18, 84, 6), (66, 72, 7), (64, 108, 6), (92, 82, 4), (124, 96, 4), (20, 110, 5))], *[("ek_townhouse", x, y, 9, "core") for x, y in ((14, 100), (72, 98))], ("ek_village_inn_night", 52, 70, 10, "core"), ("pl_farmhouse_burned", 36, 70, 9, "core"), ("pl_farmhouse_burned", 48, 114, 9, "core"), ("silver_hand_symbol", 30, 64, 5, "core"), ("dm_harp", 28, 78, 4, "core"),
                  ("strat_stall_burned", 84, 95, 5, "core"), ("strat_stall_burned", 112, 82, 5, "core"), ("strat_grain_cart", 104, 96, 4, "core"), ("ek_smithy_forge_night", 115, 68, 6, "core"), ("di_forge_anvil", 111, 74, 3, "core"), ("bs_lamp_post", 113, 100, 5, "wall"), ("scholo_desk", 117, 106, 4, "core"), ("sm_candelabra", 112, 106, 4, "core"), ("scholo_alchemy_table", 91, 106, 4, "core"),
                  ("pl_knight_statue", 154, 86, 12, "core"), *_rows("bs_cannon_deck", 4, (134,), (68, 74, 98, 104)), ("vot_palisade", 131, 66, 5, "core"), ("vot_palisade", 131, 107, 5, "core"), ("hg_war_table", 170, 70, 4, "core"), ("ek_scarlet_tent", 172, 104, 8, "core"), ("pf_training_yard", 170, 88, 8, "core"), ("dw_great_pyre", 142, 110, 5, "core"),
                  *_rows("sm_stone_column", 9, (128, 136, 148, 156), (34, 46)), *_rows("bs_cannon_deck", 4, (90, 104), (30, 42)), ("sc_treasure_chest", 97, 27, 4, "core"), ("bs_treasure_open", 101, 27, 3, "core"), ("sm_lectern", 179, 29, 4, "core"), ("dw_burn_bin", 176, 43, 4, "core"), ("dw_burn_bin", 183, 43, 4, "core"), ("hg_war_table", 130, 12, 5, "core"), ("hg_throne", 142, 5, 6, "core"), ("hg_war_table", 154, 12, 5, "core")],
        bits=[("den_rock_rubble", 1), ("pl_skull_pile", 1)], effects=dict(**_AIR, particles=_EMBERS),
        packs=[_p(57, 24, 138, "Skeletal Guardian", "Plague Ghoul"), _p(57, 24, 94, "Ghostly Citizen", "Spectral Citizen"), _p(57, 58, 82, "Skeletal Berserker", "Plague Ghoul"), _p(58, 56, 106, "Wailing Banshee", "Ghostly Citizen"), _p(58, 84, 89, "Fleshflayer Ghoul", "Patchwork Horror"), _p(58, 120, 89, "Vengeful Phantom", "Rockwing Gargoyle"), _p(58, 142, 64, "Crimson Guardsman", "Crimson Conjuror"),
               _p(58, 168, 64, "Crimson Initiate", "Crimson Gallant"), _p(58, 170, 96, "Crimson Defender", "Crimson Priest"), _p(58, 150, 104, "Crimson Rifleman", "Crimson Monk"), _p(59, 130, 40, "Crimson Battle Mage", "Crimson Gallant"), _p(59, 156, 40, "Crimson Sorcerer", "Crimson Guardsman"), _p(59, 96, 44, "Crimson Rifleman", "Crimson Defender"), _p(59, 178, 25, "Crimson Inquisitor", "Crimson Monk"), _p(59, 126, 16, "Crimson Inquisitor", "Crimson Battle Mage")]),
    DEAD_1: dict(
        seed=832, size=(190, 130), door=(166, 129), start=(166, 123), more_doors=[(8, 95)],
        desc="The Scourge's half of Stratholme, in at the service gate: Elders' Square, the Gauntlet and its three ziggurats, and the portcullis down to Slaughter Square.",
        rooms={"The Service Entrance": room(rect(150, 108, 182, 128, 2), "market", edge=[("strat_rubble", 4), ("dg_wall_torch", 3), ("pl_corpse_sacks", 3)]), "Elders' Square": room(rect(120, 62, 184, 106, 4), "street", edge=_SCOURGE), "_well": room(rect(144, 74, 164, 92, 4), "cracked", **_quiet), "The Alonsus Chapel": room(rect(134, 34, 170, 61, 2), "chapel", edge=[("sm_glass_window", 6), ("sm_saint_statue", 5), ("sm_candelabra", 4)]),
               "The Gauntlet": room(rect(20, 72, 124, 92), "street", edge=[]), "_rut": room(rect(22, 82, 122, 87), "cracked", **_quiet), **_zig("Nerub'enkan's Ziggurat", 70, 28, "webs", [("den_web_cocoon", 5), ("den_web_wall", 5), ("den_web_boulder", 4)]), **_zig("Maleki's Ziggurat", 18, 28, "frost", [("ps_glacier_seracs", 5), ("pl_necro_obelisk", 6), ("scholo_ritual_stone", 4)]), **_zig("Anastari's Ziggurat", 44, 94, "baron", [("sm_sarcophagus", 4), ("pl_scourge_banner", 5), ("bbc_candelabra", 4)]),
               "The Portcullis": room(rect(3, 64, 22, 100, 2), "market", edge=[("strat_rubble", 4), ("pl_scourge_banner", 5)])},
        links=[([(166, 112), (166, 100)], 12, "market"), ([(152, 66), (152, 56)], 10, "chapel"), ([(118, 82), (126, 82)], 14, "street"), ([(87, 76), (87, 56)], 9, "zig"), ([(35, 76), (35, 56)], 9, "zig"), ([(61, 88), (61, 100)], 9, "zig"), ([(18, 82), (24, 82)], 14, "street"), ([(12, 90), (8, 95)], 6, "market")],
        glows=[("street", (150, 90, 210), 1.6, .08), ("frost", (120, 170, 255), 2.4, .30), ("webs", (190, 190, 210), 1.8, .10)],
        floors={"market": (M + "strat_market_dgsl", .90), "street": (M + "strat_scourge_street_dgsl", 1.0), "cracked": (M + "pl_scourge_cracked_sl", .90), "chapel": (M + "pl_andorhal_paving_sl", .90), "zig": (M + "strat_ziggurat_dgsl", .96), "step": (M + "strat_wall_dgsl", .64), "webs": ("deadwind/ground/dw_web_floor", .92), "frost": (M + "strat_frost_dgsl", .92), "baron": (M + "pl_scourge_cracked_sl", .92)}, walls=_WALLS, cfg=dict(ao=0.42, lip_col=(0.54, 0.46, 0.62), deep_dark=0.38, foam_col=(170, 160, 190)),
        bosses=[(136, 84, "Magistrate Barthilas"), (62, 80, "Stonespine"), (87, 43, "Nerub'enkan"), (61, 112, "Baroness Anastari"), (35, 43, "Maleki the Pallid")], final="Maleki the Pallid", chests=[(138, 38), (178, 102), (101, 59), (75, 124)],
        dressing=[*[("pl_meat_wagon", x, 77, 5, "core") for x in range(28, 122, 10) if x not in (38, 88)], *_braziers(70, 28), *_braziers(18, 28), *_braziers(44, 94), ("ek_farm_well", 154, 84, 7, "core"), ("strat_wall", 124, 66, 6, "core"), ("strat_wall", 124, 102, 6, "core"), ("ek_townhouse", 176, 76, 9, "core"), ("ek_burnt_cottage", 132, 104, 8, "core"), ("pl_ghoul_pit", 170, 94, 5, "core"), ("pl_meat_wagon", 142, 100, 5, "core"), ("pl_cauldron_live", 176, 88, 5, "core"),
                  *_rows("sm_pew", 4, (143, 160), (46, 51, 56)), ("sm_altar", 152, 40, 5, "core"), *_rows("sm_stone_column", 8, (138, 166), (44, 54)), *_rows("pl_necro_obelisk", 7, (50, 74, 100), (90,)), ("strat_rubble", 112, 90, 4, "core"), ("strat_rubble", 30, 90, 4, "core"), ("uc_portcullis", 9, 95, 7, False), ("scourge_bone_chest", 87, 35, 4, "core"), ("dw_ossuary", 13, 70, 5, "core")],
        bits=[("den_rock_rubble", 1), ("dw_bone_heap", 1)], effects=dict(**_AIR, particles=dict(_EMBERS, sprites=["p_dust_puff"], fall=-1)),
        packs=[_p(58, 158, 116, "Ghoul Ravener", "Rockwing Gargoyle"), _p(58, 134, 98, "Mangled Cadaver", "Broken Cadaver"), _p(58, 168, 82, "Ghoul Ravener", "Plagued Crypt Crawler"), _p(58, 152, 48, "Thuzadin Shadowcaster", "Thuzadin Acolyte"), _p(58, 108, 84, "Crypt Beast", "Undead Scarab"), _p(59, 88, 84, "Thuzadin Necromancer", "Rockwing Screecher"),
               _p(59, 88, 57, "Thuzadin Acolyte", "Plagued Crypt Crawler"), _p(59, 61, 100, "Thuzadin Acolyte", "Thuzadin Shadowcaster"), _p(59, 35, 57, "Thuzadin Acolyte", "Thuzadin Necromancer"), _p(59, 36, 84, "Eye of Naxxramas", "Broken Cadaver"), _p(59, 13, 80, "Rockwing Gargoyle", "Mangled Cadaver")]),
    DEAD_2: dict(
        seed=833, size=(140, 124), door=(70, 123), start=(70, 117), more_doors=[(98, 19)],
        desc="Slaughter Square, where the Scourge stitches its abominations, and the Slaughterhouse where the Baron waits.",
        rooms={"The Portcullis Yard": room(rect(52, 102, 88, 122, 2), "market", edge=[("strat_rubble", 4), ("dg_wall_torch", 3), ("pl_corpse_sacks", 3)]), "Slaughter Square": room(rect(18, 40, 122, 102, 6), "blood", edge=[("ek_gibbet", 6), ("pl_corpse_sacks", 3), ("pl_scourge_banner", 6), ("dw_body_cart", 4), ("strat_rubble", 4)]), "_drain1": room(rect(66, 44, 74, 100), "grate", **_quiet), "_drain2": room(rect(22, 67, 118, 74), "grate", **_quiet), "_pit": room(rect(58, 61, 82, 80, 5), "grate", **_quiet),
               "The West Houses": room(rect(2, 48, 14, 96, 1), "wood", edge=[("strat_rubble", 3)]), "The East Houses": room(rect(126, 48, 138, 96, 1), "wood", edge=[("strat_rubble", 3)]), "The Slaughterhouse": room(rect(42, 3, 98, 34, 3), "baron", edge=[("pl_scourge_banner", 6), ("strat_ziggurat_brazier", 5)]), "_run": room(rect(65, 8, 75, 40), "purple", **_quiet)},
        links=[([(70, 106), (70, 96)], 12, "market"), ([(70, 46), (70, 28)], 12, "purple"), *[(pts, 6, "wood") for pts in ([(10, 58), (24, 58)], [(10, 86), (24, 86)], [(130, 58), (116, 58)], [(130, 86), (116, 86)])], ([(92, 19), (98, 19)], 6, "baron")],
        glows=[("purple", (160, 90, 230), 1.8, .16)],
        floors={"market": (M + "strat_market_dgsl", .90), "blood": (M + "strat_slaughter_dgsl", 1.05), "grate": (M + "strat_grate_dgsl", 1.0), "wood": (M + "strat_charred_wood_dgsl", .92), "baron": (M + "pl_scourge_cracked_sl", .92), "purple": (PG + "pl_scourge_slab", .84)}, walls=_WALLS, cfg=dict(ao=0.42, lip_col=(0.58, 0.44, 0.46), deep_dark=0.38, foam_col=(170, 160, 190)),
        bosses=[(70, 71, "Ramstein the Gorger"), (70, 13, "Baron Rivendare")], final="Baron Rivendare", chests=[(6, 52), (134, 92), (46, 30)],
        dressing=[*[(n, x + dx, y + dy, h, "core") for x, y in ((38, 54), (102, 54), (38, 90), (102, 90)) for n, dx, dy, h in (("scholo_golem_table", 0, 0, 5), ("scholo_iron_cage", -7, 1, 6), ("scholo_iron_cage", 7, 1, 6), ("pl_butcher_block", 0, 5, 4))], *_rows("di_crane_hook", 7, (56, 84), (56, 90)), ("pl_ghoul_pit", 30, 72, 6, "core"), ("pl_ghoul_pit", 110, 72, 6, "core"), ("pl_cauldron_live", 54, 100, 5, "core"), ("pl_cauldron_live", 86, 100, 5, "core"),
                  *_rows("scholo_specimen_jars", 4, (5,), (60, 74, 84)), *_rows("scholo_specimen_jars", 4, (135,), (60, 74, 84)), ("uc_operating_table", 8, 68, 4, "core"), ("uc_operating_table", 132, 68, 4, "core"), *_rows("sm_stone_column", 9, (56, 84), (12, 22, 31)), ("uc_throne", 70, 8, 7, "core"), ("ek_stable_block", 50, 14, 8, "core"), ("ek_haystack", 47, 20, 4, "core"), ("cs_stone_trough", 53, 20, 3, "core"), ("pl_necro_obelisk", 61, 9, 7, "core"), ("pl_necro_obelisk", 79, 9, 7, "core")],
        bits=[("dw_bone_heap", 1), ("pl_skull_pile", 1)], effects=dict(**_AIR, particles=dict(_EMBERS, sprites=["p_dust_puff"], fall=-1)),
        packs=[_p(59, 62, 111, "Venom Belcher", "Bile Spewer"), _p(59, 30, 64, "Bile Spewer", "Bile Slime"), _p(59, 110, 64, "Venom Belcher", "Bile Slime"), _p(59, 8, 58, "Thuzadin Acolyte"), _p(59, 8, 88, "Thuzadin Acolyte"), _p(59, 132, 58, "Thuzadin Acolyte"), _p(59, 132, 80, "Thuzadin Acolyte"), _p(60, 60, 45, "Mindless Undead"), _p(60, 82, 45, "Mindless Undead"), _p(60, 62, 29, "Black Guard Sentry"), _p(60, 80, 29, "Black Guard Sentry")]),
}
for _n, _q in PLANS.items():
    _q.update(region=REGION, slug={LIVE: "stratholme", DEAD_1: "service_entrance", DEAD_2: "slaughter_square"}[_n], baked=BAKED[_n])
KIT = CaveKit("stratholme", PLANS)
#: what the content builder and the quests ask of a floor
FLOOR = {n: dict(size=p["size"], bosses=p["bosses"], final=p["final"], trash=[[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in p["packs"]],
                 rooms={k: r["shape"] for k, r in p["rooms"].items() if not k.startswith("_")}) for n, p in PLANS.items()}


def build(name):
    return KIT.build(name)


build_baked = build


def generate(name):
    """The floor as the game loads it (world/zone_generator.py)."""
    return KIT.generate(name)


if __name__ == "__main__":
    for n in FLOORS:
        z = generate(n)
        print(n, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", [k[1:] for k in KIT.E.SKIPPED if k[0] == n])
