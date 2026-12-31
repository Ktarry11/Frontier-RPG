"""Which pool sprite a fishing spot shows, by zone.

A fishing spot is a node on a shore tile; what the player SEES is a patch of disturbed water on
the tile beside it (assets/gathering_nodes/fishing_pools/, sliced from Kyle's sheet by
tools/slice_fishing_pools.py). Each zone lists the pools that suit its water; a spot picks one
when it is placed. A zone not listed here gets DEFAULT.

The eighteen FISH pools are picked here. The junk and salvage sprites (crates, barrels, bottles, the
sunken chest) are dealt out by world/gathering_manager._populate_fishing, now and then in place of a fish
pool, and their catches are world/harvest_finds.py's.
"""
from pathlib import Path

ART_DIR = Path(__file__).parent.parent / "assets" / "gathering_nodes" / "fishing_pools"
FOLDER = "fishing_pools"
DEFAULT = ("pool_fresh", "pool_bubbling")

#: Thunvald's countries with a shore (tools/build_fishing_more.py)
THUNVALD = {
    "skarhavn": ("pool_coast", "pool_deep_sea"), "vidmark": ("pool_fresh", "pool_river"), "sunnavang": ("pool_reeds", "pool_fresh"), "kvernfoss": ("pool_river", "pool_whirlpool"), "regndal": ("pool_storm", "pool_river"),
    "holmgang": ("pool_fresh", "pool_bubbling"), "stenmel": ("pool_river", "pool_fresh"), "tordenvik": ("pool_storm", "pool_coast"), "myrvann": ("pool_swamp", "pool_reeds"), "glodmark": ("pool_bubbling", "pool_river"),
    "isbrodd": ("pool_ice_hole", "pool_coast"), "dypnatt": ("pool_moonlit", "pool_glowing"),
}

ZONE_POOLS = {
    **THUNVALD,
    "backwater": ("pool_swamp", "pool_reeds"), "batad_terraces": ("pool_fresh", "pool_reeds"), "crater_floor": ("pool_jungle", "pool_bubbling"),
    "drowned_road": ("pool_coast", "pool_brine"), "headwaters": ("pool_river", "pool_fresh"), "low_sky": ("pool_moonlit", "pool_storm"), "old_bed": ("pool_oasis", "pool_brine"),
    "open_cage": ("pool_fresh", "pool_river"), "quiet_kingdom": ("pool_cave", "pool_glowing"), "shady_rest": ("pool_oasis", "pool_fresh"), "sixteen_lakes": ("pool_fresh", "pool_glowing"),
    "under_the_wave": ("pool_coast", "pool_storm"), "underbed": ("pool_cave", "pool_glowing"), "where_theramore_was": ("pool_coast", "pool_swamp"),
    "valley_of_trials": ("pool_oasis", "pool_fresh"),
    "durotar": ("pool_coast", "pool_oasis"),
    "echo_isles": ("pool_coast", "pool_jungle"),
    "deathknell": ("pool_plagued", "pool_fresh"),
    "eastern_tirisfal": ("pool_plagued", "pool_fresh", "pool_reeds"),
    "western_tirisfal": ("pool_plagued", "pool_coast"),
    "northern_barrens": ("pool_oasis", "pool_reeds"),
    "central_barrens": ("pool_oasis", "pool_reeds"),
    "southern_barrens": ("pool_oasis", "pool_bubbling"),
    "silverpine_north": ("pool_fresh", "pool_moonlit"),
    "silverpine_south": ("pool_fresh", "pool_coast"),
    "fenris_isle": ("pool_fresh", "pool_moonlit"),
    "ashenvale_west": ("pool_moonlit", "pool_river"),
    "ashenvale_east": ("pool_moonlit", "pool_river"),
    "western_hillsbrad": ("pool_river", "pool_coast"),
    "eastern_hillsbrad": ("pool_river", "pool_coast"),
    "southern_thousand_needles": ("pool_brine", "pool_oasis"),
    "northern_stranglethorn": ("pool_jungle", "pool_river"),
    "central_stranglethorn": ("pool_jungle", "pool_swamp"),
    "southern_stranglethorn": ("pool_jungle", "pool_coast"),
    "northern_tanaris": ("pool_oasis", "pool_coast"),
    "glittervein": ("pool_cave", "pool_glowing"),
    "arathi_west": ("pool_river", "pool_reeds"),
    "arathi_central": ("pool_river", "pool_reeds"),
    "arathi_east": ("pool_coast", "pool_storm"),
    "tempest_shallows": ("pool_storm", "pool_whirlpool"),
    "south_felwood": ("pool_moonlit", "pool_river"),     # Ashenvale's water, running out of Felwood
    "stonetalon_east": ("pool_river", "pool_reeds"),     # Ashfall Creek, grey with silt off the volcano
    "stonetalon_west": ("pool_river", "pool_moonlit"),   # Mistfall Creek and the crater lake
    "north_felwood": ("pool_bubbling", "pool_plagued"),
    "western_plaguelands_south": ("pool_plagued", "pool_fresh"),     # Darrowmere and the creek, plague in both
    "western_plaguelands_north": ("pool_river", "pool_plagued"),     # the Thondroril
    "eastern_plaguelands_west": ("pool_plagued", "pool_bubbling"),
    "eastern_plaguelands_east": ("pool_plagued", "pool_coast"),       # Blackwood Lake and the coast at Tyr's Hand  # the Bloodvenom: poisoned water
    "ashen_reach": ("pool_lava", "pool_bubbling"),
    "west_azshara": ("pool_river", "pool_fresh"),        # the autumn woods' streams
    "central_azshara": ("pool_river", "pool_reeds"),
    "east_azshara": ("pool_coast", "pool_deep_sea"),     # the drowned coast
    "deadwind_west": ("pool_plagued", "pool_swamp"),     # the Black Tarn and the Sickwater
    "deadwind_east": ("pool_river", "pool_glowing"),     # the gorge's river and the seep's glow
    "moonwell_hollow": ("pool_moonlit", "pool_glowing"),
    "rootwater_isle": ("pool_coast", "pool_jungle"),       # the World Tree's reef and its lagoons (19 Nov 2026)
    "lower_boughs": ("pool_river", "pool_jungle"),         # the river down the Great Bough (20 Nov 2026)
    "middle_boughs": ("pool_fresh",),                      # rain held in hollows of the bark (20 Nov 2026)
    "upper_boughs": ("pool_fresh",),                       # rain caught in the forks (20 Nov 2026)
    "sunward_crown": ("pool_fresh",),                      # dew pools in the golden canopy (20 Nov 2026)
    "celestial_expanse": ("pool_fresh",),                  # the great sky river and its pools (20 Nov 2026)
    "white_expanse": ("pool_fresh", "pool_reeds"),         # the Spillgate's stream and the farm pond (28 Nov 2026)
    "shattered_reaches": ("pool_fresh",),                  # the rain pools on the broken islands (28 Nov 2026)
    "coffer_ring": ("pool_fresh",),                        # the storm pools and the Yards' dock basin (28 Nov 2026)
    "north_shardcut": ("pool_fresh",),                     # the sump pools and the flooded quarry face (29 Nov 2026)
    "south_shardcut": ("pool_fresh",),                     # the violet sump pools (29 Nov 2026)
    "low_hoist": ("pool_fresh",),                          # the Assay Yard's cistern (29 Nov 2026)
    "crownlands": ("pool_fresh",),                         # the Sun Road's canals and the temple pool (29 Nov 2026)
    "ardenhall": ("pool_fresh",),                          # the parterre canal (29 Nov 2026)
    "lenswold": ("pool_fresh",),                           # the old reflecting pools on the terraces (28 Nov 2026)
    "gilded_canopy": ("pool_fresh",),                      # the forest floor's pools and the Sanctuary's (28 Nov 2026)
    "tilting_fields": ("pool_fresh", "pool_reeds"),        # the Millwater Isles' mill ponds (17 Dec 2026)
    "rootdark": ("pool_cave", "pool_glowing"),             # the glow pools on the Shelves, under the island (17 Dec 2026)
    "stormbelt": ("pool_storm", "pool_fresh"),             # the storm's rain pools and the Breakwater (17 Dec 2026)
    "stonefallen": ("pool_ice_hole", "pool_fresh"),        # frozen pools, and meltwater in the thaw ring (17 Dec 2026)
    "veyrward_march": ("pool_fresh",),                     # the rain pools behind the wall (17 Dec 2026)
    "drydock_reach": ("pool_fresh", "pool_brine"),         # the slip basins and the Foundry's quench pools (17 Dec 2026)
    "anchorfields": ("pool_fresh",),                       # the Estates' pool, the coolant pond, Tiltside's spring
    "ascendant_bastions": ("pool_fresh",),                 # the fort's cistern, the Proving Grounds' pool, the rain basin
    "fading_firmament": ("pool_fresh",),                   # the last wellstone pools: Lastlight, the Gardens, the Forge, the Breaking
    "raincatch": ("pool_fresh", "pool_reeds"),
    "kapok_crowns": ("pool_river", "pool_jungle"),
    "high_wilderness": ("pool_river", "pool_fresh"),       # Feralas's east arm: forest rivers and pools
    "forgotten_coast": ("pool_coast", "pool_deep_sea"),    # Feralas's coast and the sound off Feathermoon
    "twin_colossals": ("pool_river", "pool_reeds"),        # the falls under the Colossals and the fog groves' fens
    "aspen_wilderness": ("pool_river", "pool_reeds"),
    "crystalline_underdark": ("pool_glowing", "pool_cave"),
    "drowning_floor": ("pool_deep_sea", "pool_cave"),
    "weeping_ice": ("pool_ice_hole",),
    "thunder_ridge": ("pool_storm", "pool_bubbling"),
    "black_strand": ("pool_cave", "pool_glowing"),
    # hidden open maps (data/world/hidden_zones.json)
    "saltgrave": ("pool_brine", "pool_coast"),
    "glasswaste": ("pool_oasis", "pool_bubbling"),
    "weeping_pines": ("pool_moonlit", "pool_fresh"),
    "tanglewood_shoals": ("pool_jungle", "pool_coast"),
    "drowned_idols": ("pool_jungle", "pool_glowing"),
    "buried_caravan": ("pool_oasis", "pool_brine"),
    "sunken_kraal": ("pool_swamp", "pool_reeds"),
    "moonless_glade": ("pool_moonlit", "pool_glowing"),
    "stormcrag": ("pool_storm", "pool_river"),
    "ashen_orchard": ("pool_plagued", "pool_bubbling"),
    "painted_springs": ("pool_bubbling", "pool_river"),
    "coal_forest": ("pool_swamp", "pool_reeds"),
    "lanternmere": ("pool_swamp", "pool_reeds"),
    "long_winter": ("pool_ice_hole", "pool_river"),
    "sunward_waystation": ("pool_moonlit", "pool_fresh"),
    # Dawnhaven (21 Nov 2026): the coast round the isle, the mere and the tarn
    "amberleaf_glade": ("pool_coast", "pool_fresh"),
    "duskfall_woods": ("pool_coast", "pool_moonlit"),
    # Caelora's hidden maps (21 Nov 2026): the wellstones' pools on the islands, never the cloud
    "stormroost": ("pool_storm", "pool_fresh"),
    "orrery": ("pool_fresh", "pool_glowing"),
    "cloudwreck": ("pool_fresh",),
    "lost_tepui": ("pool_fresh", "pool_reeds"),
    # the sea: pools out over the open blue off the ledges (claude/underwater_zone_brief.md)
    "pearl_lagoon": ("pool_coast", "pool_brine"), "outer_reef": ("pool_coast", "pool_brine"),
    # (the deep-sea pool is too dark to read against the underwater shading, so the brighter two)
    "sunlit_canopy": ("pool_brine", "pool_whirlpool"), "kelp_halls": ("pool_brine", "pool_whirlpool"),
    "holdfasts": ("pool_whirlpool",), "reef_wall": ("pool_whirlpool", "pool_brine"),
    "coral_gardens": ("pool_whirlpool", "pool_brine"), "brine_marches": ("pool_whirlpool",),
    "glow_plains": ("pool_glowing",), "lantern_trench": ("pool_glowing",),
    # the Unwound Hours (24 Dec 2026): each age's own water
    "unnamed_shore": ("pool_coast", "pool_fresh"), "unfinished_hills": ("pool_river", "pool_fresh"),
    "lantern_provinces": ("pool_moonlit", "pool_river"), "moon_road": ("pool_moonlit",),
    "quiet_azeroth": ("pool_river", "pool_oasis"), "stopped_sea": ("pool_brine", "pool_coast"),
    "long_burning": ("pool_bubbling",), "grown-over_city": ("pool_river", "pool_reeds"),
    "under_the_drag": ("pool_cave", "pool_glowing"), "red_court": ("pool_plagued",),
    # 14 Dec 2026: the zones built since the sheet, each on the water its map has
    "wetlands_north": ("pool_swamp", "pool_reeds"),        # the fens and the marsh channels
    "wetlands_south": ("pool_swamp", "pool_river"),
    "desolace_middle": ("pool_coast", "pool_bubbling"),    # the grey sea off Shadowprey, and the springs
    "desolace_south": ("pool_coast", "pool_bubbling"),     # the grey sea off Badwater, and the springs
    "shadowprey_village": ("pool_coast",),                 # off the pier
    "lakkari_basin": ("pool_river", "pool_reeds"),          # the marsh and the slow river
    "terror_run": ("pool_river", "pool_bubbling"),         # Hell Creek, and the hot springs
    "understory": ("pool_cave", "pool_glowing"),           # the Blind Water
    "fire_plume_ridge": ("pool_river", "pool_reeds"),
    "desolace_north": ("pool_coast", "pool_bubbling"),     # the grey sea off Ethel Rethor, and the last springs
    "badlands_north": ("pool_river", "pool_oasis"),        # the canyon river and the seeps under the mesas
    "badlands_south": ("pool_oasis", "pool_river"),
    "gorge_rim": ("pool_lava", "pool_bubbling"),           # the Gorge's hot runoff
    "cauldron": ("pool_lava", "pool_bubbling"),
    "east_steppes": ("pool_river", "pool_bubbling"),       # the creeks through the burning grass
    "west_steppes": ("pool_river", "pool_bubbling"),
    "scorch": ("pool_lava", "pool_bubbling"),              # the black glass and the hot pools
    "winterspring_north": ("pool_ice_hole", "pool_river"),
    "winterspring_east": ("pool_ice_hole", "pool_river"),
    "winterspring_south": ("pool_ice_hole", "pool_river"),
    "winterspring_west": ("pool_ice_hole", "pool_fresh"),
    # hidden maps added since (data/world/hidden_zones.json), each on its parent's water
    "amber_run": ("pool_fresh",), "lowfold": ("pool_fresh",), "coil": ("pool_fresh",),
    "splitlight": ("pool_fresh", "pool_glowing"), "salar": ("pool_brine", "pool_fresh"),
    "hedgewild": ("pool_fresh", "pool_reeds"), "rougarous_run": ("pool_swamp", "pool_moonlit"),
    "grand_stair": ("pool_river",), "hidden_folks_field": ("pool_bubbling", "pool_ice_hole"),
    "flaming_cliffs": ("pool_oasis", "pool_bubbling"), "eight_lakes": ("pool_fresh", "pool_river"),
    "hollow_fangs": ("pool_ice_hole", "pool_fresh"), "ten_thousand_smokes": ("pool_bubbling", "pool_ice_hole"),
    "singing_ice": ("pool_ice_hole",),
    "white_reef": ("pool_coast", "pool_brine"), "bakunawas_cradle": ("pool_brine", "pool_whirlpool"),
    "ryugus_ruin": ("pool_whirlpool", "pool_brine"), "taniwhas_deep": ("pool_glowing",),
    "challenger_deep": ("pool_glowing",),
}


def pools_for(zone_key):
    """The pool sprites this zone may show, only those whose art is on disk."""
    names = ZONE_POOLS.get(zone_key or "", DEFAULT)
    return [n for n in names if (ART_DIR / f"{n}.png").exists()]
