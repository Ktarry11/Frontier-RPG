"""
Hand-built Jaedenar (160x190): the Shadow Council's hold in North Felwood. EIGHT BOSSES, 52-55.

claude/felwood_brief.md. Kyle, 14 Nov 2026: "likely something 51-55 with a dungeon thats 52-55 to drop
the hands", "Jaedenar", and "dungeon should be about 8 bosses." Every boss has a 20% chance at the T0
hands token and the last always drops one (tools/build_tempest_loot.py); one fight is two bosses at
once and drops three.

TWO LEVELS ON ONE MAP, the Khaz Varun shape:

    THE SHADOW HOLD (south). Built: squared halls of dressed stone the Council took from the
    Highborne and made its own. You come in at the Black Gate, cross the Bloodied Yard and go up
    through the Hall of Whispers to the Summoner's Sanctum. The Barracks, the Kennels, the Black
    Library and the Shadow Chapel hang off the way.
    THE SUMMONING PIT (north). Carved: under the Sanctum the floor goes down into the caves the
    Council has been opening to the Nether. Round chambers, fel underfoot, and the thing they
    summoned sitting on a throne at the bottom.

    gate -> 1 Hold-Warden Gorvash (yard) -> 2 Inquisitor Xel'thas (hall) -> 4 Master Summoner Kaz'reth
                                               \\-> 3 the Duskwhisper Sisters and Zeth'rak (library, west)
         -> the stair down -> 6 Doomlord Kazrak (the pit) -> 8 Zar'gothrax the Unbound (the throne)
                                 \\-> 5 the Entropic Horror (the Maw, east, optional)
                                 \\-> 7 Grimbark the Chained (the Chained Grove, west, optional)

EVERY BOSS ASKS ONE THING (kits in tools/build_isle_dungeon_kits.py, JAEDENAR):
    1 Hold-Warden Gorvash        plants his banner: his guards fight harder near it. Kill the guards.
    2 Inquisitor Xel'thas        reflects spells he's hit with: casters ease off while it's up
    3 the Duskwhisper Sisters    two warlock sisters and the eredar they made their pact with, one
      and Zeth'rak the Pactbound fight: the Sisters drain life to heal, Zeth'rak hits back. Kill the
                                 Sisters first. Drops three.
    4 Master Summoner Kaz'reth   opens portals: imps keep coming until he falls
    5 the Entropic Horror        its hits make you take more from everything: a tank swap, or heal through
    6 Doomlord Kazrak            armour that grows each turn he isn't stunned or slowed: bring armour pen
    7 Grimbark the Chained       a corrupted ancient: heals off the fel in the grove. Burst it.
    8 Zar'gothrax the Unbound    everything at once, and holds at the brink once

Packs of four or five between bosses (Kyle: "in dungeons enemies are in packs of 4 to 5"), through
world/dungeon_packs.attach_packs.

Rebuilt 22 Dec 2026 (Kyle: "make them more unique or beautiful etc. Make them memorable when possible", "keep in mind movement when possible") on
tools/cave_kit.py: the same halls, bosses, fights, loot and quests, with room to turn round in. What you remember: they've got Grimbark chained up in
the grove, and every little tree round him's got a little chain on as well.

HARD CONTRACTS (world/portal_manager.py)
  (80, 189) <-> North Felwood (19, 106)   the Black Gate, cut into North Felwood's west wall
"""
from tools.cave_kit import CaveKit, lobes, rect, room

NAME, PARENT = "Jaedenar", "North Felwood"
BAKED = "assets/tiles/jaedenar/baked"
SP, CS, AV = "silverpine/materials/", "caves/seamless/", "ashenvale/materials/av_"
#: One encounter, two bosses: Zeth'rak folds into the Sisters' spawn (world/cave_spawns, zone.boss_pack).
SISTERS_PACK = {"The Duskwhisper Sisters": [(29, 93, "Zeth'rak the Pactbound")]}

_PIT = [("rf_obsidian_spikes", 4), ("fw_fel_crystals", 4), ("fw_demon_bones", 3), ("bbc_obsidian_spikes", 4)]
#: he's the big one. They've done the saplings too.
_grove = [("fw_corrupted_tree", 28, 21, 11, "core"), ("na_chain_pillar", 20, 24, 5, "core"), ("na_chain_pillar", 36, 24, 5, "core")] + \
         [t for x, y in ((14, 21), (15, 29), (20, 34), (36, 34), (41, 29), (42, 20)) for t in (("fw_dead_ironwood", x, y, 5, "core"), ("na_shackle_stake", x + 3, y + 1, 3, "core"))]
PLAN = dict(
    region=PARENT, slug="jaedenar", baked=BAKED, seed=571, size=(160, 190), door=(80, 189), start=(80, 183),
    desc="The Shadow Council's hold in North Felwood: Highborne halls they made their own, and under them the pit where they open the way for the Legion.",
    rooms={"The Black Gate": room(rect(62, 170, 98, 188, 1), "keep", edge=[]), "The Bloodied Yard": room(rect(20, 143, 140, 167, 2), "yard", edge=[]), "The Felguard Barracks": room(rect(4, 114, 42, 137, 1), "keep", edge=[("bbc_weapon_rack", 4), ("rf_supply_crates", 3), ("bbc_tent", 5)]),
           "The Kennels": room(rect(118, 114, 156, 137, 1), "yard", edge=[("kennel_cage_worg", 4), ("kennel_cage_empty", 4), ("bone_pile", 2)]), "The Hall of Whispers": room(rect(50, 112, 110, 137, 2), "keep", edge=[]),
           "The Black Library": room(rect(4, 80, 48, 106, 1), "cult", edge=[("bbc_bookshelf", 5), ("bbc_bookshelf", 5), ("bbc_warlock_desk", 3)]), "The Shadow Chapel": room(rect(112, 80, 156, 106, 1), "cult", edge=[]),
           "The Summoner's Sanctum": room(rect(54, 80, 106, 106, 2), "ritual", edge=[]), "The Descent": room(lobes((80, 69, 15, 7)), "ash", "rock", edge=_PIT), "The Binding Cells": room(lobes((32, 58, 18, 11)), "ash", "rock", edge=[("rf_prison_cage", 4), ("rf_shackle_frame", 4), ("bbc_cage", 4), ("bbc_skull_pile", 3)]),
           "The Maw": room(lobes((130, 56, 17, 11)), "fel", "rock", edge=_PIT), "The Summoning Pit": room(lobes((80, 42, 26, 13)), "fel", "rock", edge=_PIT), "The Chained Grove": room(lobes((28, 25, 20, 14)), "corrupt", "rock", edge=[("fw_fel_mushrooms", 3)]),
           "The Burning Throne": room(lobes((80, 13, 24, 11)), "fel", "rock", edge=[("bbc_fel_pylon", 5), ("rf_obsidian_spikes", 4)])},
    links=[([(80, 178), (80, 154)], 15, "keep"), ([(26, 152), (22, 126)], 11, "yard"), ([(134, 152), (138, 126)], 11, "yard"), ([(80, 152), (80, 126)], 14, "keep"), ([(56, 118), (44, 109), (34, 96)], 9, "cult"), ([(104, 118), (116, 109), (126, 96)], 9, "cult"),
           ([(80, 118), (80, 96)], 13, "ritual"), ([(80, 86), (80, 70)], 12, "ash"), ([(74, 68), (40, 60)], 9, "ash"), ([(86, 68), (122, 58)], 9, "ash"), ([(80, 68), (80, 46)], 13, "ash"), ([(30, 54), (28, 30)], 9, "ash"), ([(80, 38), (80, 16)], 14, "fel")],
    pools=[(136, 53, 7.5, 4.6, 0)], solid_pools=True, water=("stonetalon/materials/st_obsidian", .60, AV + "fel_pool_water", 1.0), glows=[("pool", (100, 210, 45), 3.2, .52)],
    floors={"keep": (SP + "sp_keep_floor", 1.10), "ritual": (SP + "sp_ritual_floor", 1.0), "yard": (CS + "rf_basalt_floor_a", 1.05), "cult": (CS + "rf_cult_floor_a", .74), "ash": (CS + "rf_ash_floor_a", .80), "fel": (AV + "fel_earth", .86), "corrupt": (AV + "corrupt_ground", .80)},
    walls={"wall": (SP + "sp_keep_wall", .90), "rock": (CS + "rf_basalt_wall_a", .72)}, cfg=dict(ao=0.42, lip_col=(0.52, 0.78, 0.36), deep_dark=0.40),
    bosses=[(80, 153, "Hold-Warden Gorvash"), (80, 122, "Inquisitor Xel'thas"), (24, 92, "The Duskwhisper Sisters"), (80, 91, "Master Summoner Kaz'reth"), (128, 58, "The Entropic Horror"), (80, 40, "Doomlord Kazrak"), (28, 28, "Grimbark the Chained"), (80, 13, "Zar'gothrax the Unbound")],
    final="Zar'gothrax the Unbound", chests=[(10, 120), (150, 120), (150, 86), (8, 102), (22, 64), (142, 62), (42, 24)], bits=[("den_rock_rubble", 1), ("bone_pile", 1)],
    packs=[
            (52, [(80, 180, "Shadow Council Acolyte"), (76, 176, "Jaedenar Felguard"), (84, 176, "Shadow Council Acolyte")]),
            (52, [(44, 160, "Jaedenar Hound Handler"), (48, 156, "Jaedenar Felhound"), (40, 156, "Jaedenar Felhound")]),
            (52, [(116, 160, "Jaedenar Felguard"), (112, 156, "Shadow Council Acolyte"), (120, 156, "Jaedenar Imp")]),
            (53, [(22, 128, "Jaedenar Felguard"), (16, 132, "Jaedenar Felguard"), (28, 132, "Shadow Council Warlock")]),
            (53, [(136, 128, "Jaedenar Hound Handler"), (130, 132, "Jaedenar Felhound"), (142, 124, "Jaedenar Felhound")]),
            (53, [(80, 136, "Shadow Council Warlock"), (74, 132, "Bound Voidwalker"), (86, 132, "Shadow Council Acolyte")]),
            (53, [(64, 120, "Jaedenar Felguard"), (60, 126, "Shadow Council Warlock")]),
            (53, [(96, 120, "Jaedenar Felguard"), (100, 126, "Shadow Council Warlock")]),
            (54, [(36, 102, "Shadow Council High Warlock"), (40, 96, "Bound Voidwalker"), (30, 104, "Shadow Council Acolyte")]),
            (54, [(126, 100, "Shadow Council High Warlock"), (132, 104, "Bound Voidwalker"), (140, 98, "Jaedenar Imp")]),
            (54, [(140, 90, "Shadow Council Summoner"), (130, 92, "Jaedenar Felguard")]),
            (54, [(80, 104, "Shadow Council Summoner"), (72, 100, "Jaedenar Imp"), (88, 100, "Jaedenar Imp")]),
            (54, [(64, 96, "Shadow Council High Warlock"), (96, 96, "Shadow Council High Warlock")]),
            (54, [(80, 74, "Jaedenar Doomguard"), (74, 70, "Jaedenar Felhound"), (86, 70, "Jaedenar Felhound")]),
            (54, [(44, 60, "Bound Voidwalker"), (36, 62, "Shadow Council Summoner"), (28, 56, "Bound Voidwalker")]),
            (55, [(116, 58, "Jaedenar Infernal"), (124, 62, "Jaedenar Imp"), (122, 50, "Jaedenar Imp")]),
            (55, [(80, 52, "Jaedenar Doomguard"), (72, 48, "Jaedenar Felguard"), (88, 48, "Jaedenar Felguard")]),
            (55, [(64, 42, "Jaedenar Infernal"), (96, 42, "Jaedenar Infernal")]),
            (55, [(32, 32, "Jaedenar Felhound"), (26, 28, "Bound Voidwalker"), (38, 26, "Jaedenar Felhound")]),
            (55, [(80, 26, "Jaedenar Doomguard"), (72, 20, "Jaedenar Doomguard"), (88, 20, "Shadow Council High Warlock")]),
    ],
    dressing=_grove + [
        ("rf_cult_banner", 70, 173, 6, "core"), ("rf_cult_banner", 90, 173, 6, "core"), ("bbc_fel_brazier", 67, 184, 4, "core"), ("bbc_fel_brazier", 93, 184, 4, "core"),
        # the yard: whose court it was's still stood along the front of it
        *[("fw_highborne_column", x, y, 7, "core") for x in (30, 46, 62, 98, 114, 130) for y in (149, 165)], ("fw_fallen_statue", 54, 158, 6, "core"), ("bbc_fel_bonfire", 104, 158, 5, "core"), ("bbc_weapon_rack", 38, 149, 4, "core"), ("rf_prison_cage", 122, 150, 5, "core"), ("fw_cult_tent", 122, 163, 5, "core"), ("bbc_fel_barrels", 26, 163, 3, "core"),
        ("sm_training_dummy", 16, 126, 4, "core"), ("sm_training_dummy", 28, 126, 4, "core"),
        # the hall
        *[("bbc_rune_pillar", x, y, 6, "core") for x in (58, 68, 92, 102) for y in (118, 134)], *[("bbc_candelabra", x, 126, 4, "core") for x in (56, 104)], ("bbc_idol", 68, 126, 5, "core"), ("bbc_idol", 92, 126, 5, "core"),
        ("ab_lectern", 24, 88, 3, "core"), ("bbc_candelabra", 16, 96, 4, "core"), ("bbc_candelabra", 38, 88, 4, "core"), ("bbc_summon_circle", 24, 99, 5, False),
        # the chapel, pews and all
        ("bbc_altar", 134, 86, 5, "core"), ("bbc_candelabra", 124, 86, 4, "core"), ("bbc_candelabra", 144, 86, 4, "core"), *[("sm_pew", x, y, 3, "core") for x in (122, 146) for y in (93, 97, 101)], ("rf_cult_banner", 118, 85, 5, "core"), ("rf_cult_banner", 151, 85, 5, "core"),
        # the sanctum
        ("fw_summoning_dais", 80, 97, 7, False), ("fw_fel_obelisk", 60, 88, 7, "core"), ("fw_fel_obelisk", 100, 88, 7, "core"), ("fw_fel_brazier", 60, 102, 4, "core"), ("fw_fel_brazier", 100, 102, 4, "core"), ("fw_shard_cage", 68, 85, 5, "core"), ("fw_shard_cage", 92, 85, 5, "core"),
        # the pit, and the two doors they've got open
        ("fw_demon_portal", 63, 38, 8, "core"), ("fw_demon_portal", 97, 38, 8, "core"), ("rf_summoning_circle", 80, 47, 6, False), ("fw_infernal_crater", 68, 50, 4, "core"), ("fw_infernal_crater", 93, 50, 4, "core"),
        ("rf_obsidian_throne", 80, 8, 7, "core"), ("bbc_fel_brazier", 70, 9, 4, "core"), ("bbc_fel_brazier", 90, 9, 4, "core")])

KIT = CaveKit("jaedenar", {NAME: PLAN})
W, H = PLAN["size"]
PORTAL = PLAN["door"]
BOSSES, CHESTS, ROOM_NAMES = KIT.BOSSES[NAME], KIT.CHESTS[NAME], KIT.ROOM_NAMES[NAME]
TRASH = []


def build_jaedenar():
    zone, b = KIT.build(NAME)
    zone.boss_pack = {k: list(v) for k, v in SISTERS_PACK.items()}
    return zone, b


def generate_jaedenar():
    zone = KIT.generate(NAME)
    zone.boss_pack = {k: list(v) for k, v in SISTERS_PACK.items()}
    TRASH[:] = list(zone.trash_spawns)
    return zone


def _trash():
    """The packs as (x, y, creature, level), for tools/build_isle_dungeon_kits.py."""
    return [[(x, y, m, lvl) for (x, y, m) in spots] for lvl, spots in PLAN["packs"]]


if __name__ == "__main__":
    z = generate_jaedenar()
    print(z.name, z.width, "x", z.height, "| bosses", len(z.boss_positions), "| trash", len(z.trash_spawns), "| skipped", KIT.E.SKIPPED)
