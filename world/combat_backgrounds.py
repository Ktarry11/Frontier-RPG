"""
Maps world biome_ids (world.tile_textures.ZONE_BIOME / CAVE_BIOME) to combat
background asset folders under assets/backgrounds/. The background pack only
covers 7 folders (desert, jungle, mountain, mossy_forest, dark_dungeon,
fire_dungeon, ice_dungeon) while the world defines ~19 biome tags, so every
biome not covered directly is nearest-matched onto one of the 7 rather than
falling back to one single generic image everywhere.

Three of the seven folders have Morning/Afternoon/Night or Dark/Normal
sub-variants; the other three (dark/fire/ice dungeon) are flat. Callers pass
a variant hint and get silently routed to the flat folder if the biome has
no variants.
"""

# Folders that have time-of-day (or Dark/Normal) subfolders vs. flat ones.
VARIANT_FOLDERS = {
    # The Morning/Afternoon/Night split on desert, jungle, mountain and mossy_forest went away
    # with the art it was built for: those packs held ~30 images each, enough to fill three times
    # of day. The replacement set is 2-8 per pack, and splitting 2 desert images across 3 folders
    # left two of them empty - which is not a thin pack, it is ELEVEN PLACES WITH NO BACKGROUND,
    # because the loader resolves into a variant folder and only falls back to a flat base that
    # by then held no files either. Found by qa_combat_backgrounds, not by playing.
    #
    # nautical's variants are not times of day, they are three different PLACES a sea fight
    # happens: an open weather deck, below decks, and standing water underground. A caller must
    # pin one - the default-to-first behaviour that suits Morning/Afternoon/Night would put a
    # drowned mine on a sunlit quarterdeck. ZONE_BACKGROUND pins every nautical place.
    "nautical": ("Deck", "Hold", "Flooded"),
}
FLAT_FOLDERS = ("dark_dungeon", "fire_dungeon", "ice_dungeon", "desert", "savanna", "savanna_oasis", "coast", "jungle", "mountain",
                "mossy_forest", "fantasy_forest", "blighted", "crystal", "fungal", "sky", "hive", "salt_flat",
                "keep", "arena", "abyssal_sands", "glittervein", "frozen_ruins",
                "mossy_dungeon",
                # Stonetalon (docs/archive/stonetalon_background_prompts.md, Kyle's art 15 Nov 2026): one look per place
                "st_redwoods", "st_sequoia_slopes", "st_blowdown", "st_salvage_yard", "st_windshear_crag",
                "st_mulgore_rim", "st_ashvent", "st_heartwood", "st_crown",
                # the Caelora route (docs/caelora_canopy_art_prompts.md, CB1 and CB2, Kyle's art 28 Nov 2026)
                "cb_gilded_canopy", "cb_felling_camp", "cb_strangled_sanctuary", "cb_rootward", "cb_glimmerpools", "cb_rootmothers_hollow",
                "cb_loftwood", "cb_severed_vein", "cb_white_expanse", "cb_cistern_grotto", "cb_shattered_reaches", "cb_anchorhold",
                "cb_stormreach", "cb_pylon_fields", "cb_boneshelf", "cb_hanging_deep",
                # Winterspring (docs/winterspring_background_prompts.md, WS1 and WS2, Kyle's art 4 Dec 2026)
                "ws_spruce_snowfield", "ws_starfall", "ws_kel_theril", "ws_hot_springs", "ws_frostfire_grotto",
                "ws_winterfall_village", "ws_ice_thistle", "ws_owl_wing", "ws_ice_thistle_caves", "ws_high_glacier",
                "ws_tundra_river", "ws_deep_dens", "ws_ice_cavern", "ws_glacier_foot", "ws_hyjal_border", "ev_streets",
                "mz_ice_halls", "mz_lair", "dw_gorge", "dw_depths",
                # the Wetlands, Uldaman and the Searing Gorge (claude/ek_zones_art_prompts.md, EK1, Kyle's art 8 Dec 2026)
                "sg_gorge_rim", "sg_cauldron", "sg_thorium_point", "sg_blackrock_gate", "ul_excavation",
                "ul_hall_of_records", "wl_bayou", "wl_menethil",
                # the Burning Steppes (SB1, Kyle's art 9 Dec 2026)
                "bs_east_steppes", "bs_burn_line", "bs_scorch", "bs_flame_crest", "bs_nine_banners",
                "bs_altar_of_storms", "bs_blackrock_stronghold", "bs_egg_cave",
                # Desolace and the places that borrowed a pack (claude/backgrounds_round_dec20.md, BG1 and BG2, 20 Dec 2026)
                "ds_burning_road", "ds_thunder_axe", "ds_kodo_graveyard", "ds_superbloom", "ds_shadowprey",
                "ds_sunken_coven", "ds_maraudon", "ds_earth_song_falls",
                "fe_giant_forest", "fe_fog_groves", "bd_slot_canyons", "wl_marsh", "az_autumn_forest",
                "aw_aspen_wilderness", "fw_demon_wastes", "tn_gadgetzan_ruins",
                # Mulgore under the eclipse, and the Fallen Bluff (Kyle's art, in the folder unused until 23 Dec 2026)
                "mulgore", "fallen_bluff", "fallen_bluff_sun")

# Nearest-match: every ZONE_BIOME / CAVE_BIOME tag in world/tile_textures.py
# routed to whichever of the 7 available packs reads closest. Chosen by eye
# from the biome's actual visual character (see tile_textures.py's own
# comments on each), not just name similarity.
BIOME_TO_BACKGROUND = {
    # Direct/near-direct matches
    "desert": "desert",
    "desert_oasis": "desert",
    "tropical": "jungle",
    # Ashenvale, Astranaar, Zoram Strand, Splintertree Post. Routed to jungle when jungle was the
    # only pack with big trees in it, so they drew the same overgrown stepped temple as Booty
    # Bay, a continent away - Kyle: "Ashenvale is a forest not troll ruins". Moving them to
    # mossy_forest was not enough either, because that pack also holds a farm cottage and a barn,
    # which is Hillsbrad. fantasy_forest is woodland only: the glowing-motes forest and the
    # autumn lakeshore, matching tile_textures' own description of these zones ("teal/gold
    # fantasy trees... the sparkle/beauty read").
    "mythical_forest": "fantasy_forest",
    # The undead belt - Silverpine, Tirisfal, the Sepulcher, Fenris Isle, Deathknell, Brill and
    # Undercity itself - fought in a healthy green forest and a generic stone dungeon until the
    # blighted pack existed. Nine zones, all of them explicitly written as dead country.
    "decayed_forest": "blighted",
    "undead": "blighted",
    "orgrimmar": "desert",          # red-rock urban stone, closest to desert set
    "bael_modan": "mountain",

    # Savanna variants. These pointed at "desert" because no savanna pack
    # existed - Kyle, 7 Nov: "We need to fix up barrens background, its a
    # savanna, not a desert." He was right twice over: the Barrens is dry
    # grassland, AND the desert pack it borrowed from is Tanaris art -
    # pyramids, dunes and a sun-bleached kodo skeleton on cracked hardpan.
    # Every fight in the Crossroads was happening in Egypt.
    #
    # THE ART ALREADY EXISTED, FILED WRONG. desert/ held five images and
    # two of them were not deserts: s2_01 is an acacia against golden grass
    # at sunset, which is the Barrens exactly, and s7_02 is a palm-ringed
    # pool, which is Lushwater. Both moved to assets/backgrounds/savanna/
    # rather than copied - desert keeps the three that really are desert
    # (bone field, open dunes, sandstone ruins) and is no longer carrying
    # art that contradicts it.
    #
    # They are two SEPARATE packs, not one pack of two. Open scrub and a
    # palm-ringed pool are different places, and a single savanna/ folder
    # holding both would have put the oasis on screen for half the fights
    # in the open Crossroads - the same category of wrongness as the desert
    # it replaced, just prettier. One image each for now, which is thin but
    # honest; prompts for more are in docs/archive/background_prompts.md.
    "savanna": "savanna",
    "savanna_bones": "savanna",
    "savanna_thornscrub": "savanna",
    # The three Central Barrens oases. savanna_oasis was in SUBZONE_BIOME
    # but NEVER IN THIS TABLE, so it fell through get_background_folder's
    # default and Lushwater fought in a mossy forest.
    "savanna_oasis": "savanna_oasis",
    # Orphaned by the oasis remap (see SUBZONE_BIOME) but still routed, so
    # it degrades to savanna rather than a rainforest if anything revives it.
    "savanna_pond": "savanna_oasis",
    "savanna_cliff": "mountain",
    # Slug Fens - waterlogged bog. jungle is right for this one: standing
    # water and dense green, not open grass.
    "barrens_fen": "jungle",
    # COAST, new 7 Nov. Seven shorelines were fighting inland - The Wrackline
    # Shore in mossy_forest, Scuttle Coast in desert, Razorjaw Reef in
    # jungle - because no coast pack existed and `nautical` is the WRONG
    # answer for them: its three variants are a weather deck, a hold and
    # flooded ruins, so a beach would have been fought on a ship. Kyle
    # generated the pack against docs/archive/background_prompts.md; the four
    # climates in it are why one folder can serve Durotar's red rock and
    # Tirisfal's dead northern shore from the same table.
    "coast": "coast",

    # Cave variants -> the three dungeon packs by color temperature, per
    # tile_textures.py's own warm/cold/sick/dark/mossy descriptions.
    "cave_warm": "fire_dungeon",
    "cave_cold": "ice_dungeon",
    "cave_sick": "dark_dungeon",    # purple/wine reads closest to dark, not fire or ice
    "cave_dark": "dark_dungeon",
    # THE GREEN-CAVE PACK NOW EXISTS. This line used to end "but no green-cave
    # pack exists", which was honest and also 26 places fighting in a dry
    # crypt. mossy_dungeon is vine-hung stone and standing water.
    "cave_mossy": "mossy_dungeon",
    "cave_swamp": "dark_dungeon",
    "cave_thornscrub": "dark_dungeon",

    # Cave biomes added after this table was first written, each of which defines its own
    # BIOME_TILES palette at the bottom of tile_textures.py but was never routed to a pack. All
    # ten silently became mossy_forest, which is how Ragefire Chasm, Shadowfang Keep and
    # Blackfathom Deeps ended up fighting in a sunny green forest.
    "cave_ragefire": "fire_dungeon",     # basalt, ash, molten floor
    "cave_sunken": "ice_dungeon",        # built from cave_cold; kelp and tidepool blues
    "cave_grotto": "ice_dungeon",        # built from cave_naga; same cold water read
    "cave_webbed": "dark_dungeon",
    # Dressed stone, not rock - which is the keep pack, and was the argument
    # for this line in the first place. Shadowfang Keep and Tiragarde Keep
    # are buildings; they were drawing a cave. 15 places.
    "cave_keep": "keep",
    "cave_demonic": "fire_dungeon",      # Burning Blade Coven, Skull Rock
    "cave_canyon": "mountain",           # Drygulch Ravine - open-air cut, not a roofed cave
    "cave_dustwind": "desert",
    # NOT dark_dungeon. This biome IS nautical/Flooded's subject - standing
    # water in drowned stonework - and that variant holds eight images,
    # including the coral temple added 7 Nov. Eight places were fighting in a
    # dry crypt next door to the art that was made for them.
    "cave_flooded_ruins": ("nautical", "Flooded"),
    "cave_troll_ruins": "jungle",        # Zalazane's Hollow, in the Echo Isles

    # Fallback used by get_biome_for_zone() itself when a zone has no entry.
    "grassland": "mossy_forest",
}


# ---------------------------------------------------------------------------
# PER-PLACE BACKGROUND OVERRIDE.
#
# Deliberately NOT done by adding entries to ZONE_BIOME / CAVE_BIOME, even though that is where
# a biome "belongs". Those tables are read by ui/tilemap_renderer.py to choose the actual FLOOR
# AND WALL TEXTURES of a zone, so adding 43 entries to fix 43 backdrops would have quietly
# repainted 43 hand-built zones. The backdrop behind a fight and the palette of the ground you
# walk on are two different questions that happened to share one answer; this is the seam.
#
# Checked before the biome path, so a place listed here needs no biome entry at all and nothing
# about its tiles moves. Value is a pack folder name, or (folder, variant) to pin a variant.
#
# Everything here was read off the zone's own tools/handbuilt_*.py docstring rather than guessed
# from its name - those docstrings state the visual character outright ("A salt pan is dead
# flat", "the whole lower half is one great SUMP of standing water").
ZONE_BACKGROUND = {
    # --- the Scarlet Monastery (tools/handbuilt_scarlet_monastery.py): crypts under the graveyard, then the house --
    "Scarlet Monastery Grounds": "keep",
    "Scarlet Monastery: Graveyard": "dark_dungeon",
    "Scarlet Monastery: Library": "keep",
    "Scarlet Monastery: Armory": "keep",
    "Scarlet Monastery: Cathedral": "keep",
    # --- the Plaguelands' dungeons: the school's crypts, the dead city, the Crusade's town and keep --------------
    "Scholomance": "dark_dungeon",
    "Scholomance: Lower Halls": "dark_dungeon",
    "Stratholme": "keep",
    "Stratholme: Service Entrance": "dark_dungeon",
    "Stratholme: Slaughter Square": "dark_dungeon",
    "Hearthglen": "keep",
    "Hearthglen: Mardenholde Keep": "keep",
    # --- the Plaguelands' caves (tools/handbuilt_plaguelands_caves.py): fiend burrows, a wet cave, a crypt, a mine --
    "The Writhing Deep": "dark_dungeon",
    "The Weeping Cave": ("nautical", "Flooded"),
    "The Marris Crypt": "dark_dungeon",
    "The Bone Mines": "dark_dungeon",
    # --- Stonetalon (docs/stonetalon_brief.md). Kyle drew one for each place, 15 Nov 2026 -------------------
    "Stonetalon East": "st_blowdown",             # the blast zone: grey trunks in rows, the volcano behind
    "The Blowdown": "st_blowdown",
    "Venture Salvage Yard": "st_salvage_yard",
    "Windshear Crag": "st_windshear_crag",
    "The Standing Grove": "st_redwoods",          # the forest the blast missed
    "Grimtotem Compound": "mountain",
    "The Mulgore Rim": "st_mulgore_rim",          # the stuck eclipse over Mulgore
    "Sun Rock Retreat": "mountain",
    "Stonetalon West": "st_redwoods",
    "Greatwood Vale": "st_redwoods",
    "Mistwalker Camp": "st_redwoods",
    "The Venture Cutline": "st_redwoods",
    "The Sequoia Slopes": "st_sequoia_slopes",
    "Stonetalon Peak": "mountain",
    "The Ashvent": "st_ashvent",                  # the lava tube cave
    "The Eldest Sequoia": "st_heartwood",         # the dungeon, inside the trunk
    "The Eldest's Crown": "st_crown",             # the dungeon, out on the branches

    # --- open country ------------------------------------------------------
    "Eastern Hillsbrad": "mossy_forest",          # "the first HEALTHY country"
    "Western Hillsbrad": "mossy_forest",          # worked green fields, farm country
    "Southshore": "coast",                        # the Alliance harbour town, its own map
    "West Azshara": "az_autumn_forest",             # Azshara's autumn forest (until its own background)
    "Talrendis Landing": "coast",                 # the salvage camp on the bay
    "Amberleaf Glade": "fantasy_forest",          # Dawnhaven (docs/dawnhaven_brief.md): autumn woods to the shore
    "Duskfall Woods": "fantasy_forest",
    "Dawnrest": "fantasy_forest",                 # the waystation town (no fights)
    "Firstlight Spire": "fantasy_forest",
    "Brinecoil Grotto": "dark_dungeon",
    "The Quiet Vault": "dark_dungeon",
    "Saltspine Hollow": "dark_dungeon",
    "The Lightwell Deep": "dark_dungeon",
    "Rootwater Isle": "coast",                    # the World Tree's roots on the reef (until its own background)
    "The Lower Boughs": "jungle",                 # the World Tree's first tier, over the canopy
    "The Knothollow": "jungle",                   # the cave into the trunk
    "The Middle Boughs": "jungle",                # the tree's heart above the city
    "Shriekhollow": "jungle",                     # the harpies' hollow in the trunk
    "The Upper Boughs": "jungle",                 # the top of the tree, over the cloud tops
    "The Stormsplit": "jungle",                   # the lightning split in the trunk
    "The Golem Vault": "crystal",                 # the Kharad's vault under the Golem Fields
    "Gallery Zero": "crystal",                    # the Underdark raid: the dig, then the ancient halls
    "The Underforge of the First House": "crystal",   # the Celestial raid: the broken seal
    "The Underforge: The Thanes' Watch": "keep",      # the Kharad's longhall
    "The Underforge: The Foundry": "fire_dungeon",    # the pour and the hammers
    "The Underforge: The Storm Heart": "sky",         # the caged storm
    "The Storm-Well": "crystal",                  # the vault's second floor, the bound storm
    "The Keel": "crystal",                        # the third anchor's cracking keel
    "The Hearthdeep": "fire_dungeon",             # the Threefold Forge's roots: the flues and the deep anvil
    "The Wellspring": "crystal",                  # where the wellstones were grown
    "The Hollow Engine": "crystal",               # inside a dead crystal engine
    "The Cloudbreak": "jungle",                   # the last branches (no fights)
    "The Sunward Crown": "sky",                   # above the cloud, in full sun
    "Lenswatch": "sky",                           # the survey's island (a town: no fights)
    "Mossroof": "jungle",                         # the Lower Boughs' village (no fights)
    "Heartwatch": "jungle",                       # the Middle Boughs' hold (no fights)
    "Highrest": "jungle",                         # the Upper Boughs' camp (no fights)
    "Spearhold": "sky",                           # the trolls' war camp on the Crown (no fights)
    "The Celestial Expanse": "sky",               # the open day sky
    "Halcyon Rest": "sky",                        # the Expanse's town (no fights)
    "The White Expanse": "sky",                   # the Aetherian start zone (28 Nov 2026)
    "Lumen Reach": "sky",                         # its town (no fights)
    "The Wellstone Cistern": "crystal",           # the waterworks under Lumen Reach
    "The Shardlight Grotto": "crystal",           # the crystal bubbles under the Glasswater Terraces
    "The Shattered Reaches": "sky",               # the route's second map (28 Nov 2026)
    "Anchorhold": "sky",                          # its refugee camp (no fights)
    "The Gilded Canopy": "mythical_forest",       # the route's third map (28 Nov 2026): golden forest
    "The Lenswold": "sky",                        # the route's fourth map (28 Nov 2026): marble terraces
    "The Meridian Athenaeum": "crystal",          # the Lenswold's dungeon, the sealed academy
    "The Coffer Ring": "sky",                     # the island off the Lenswold (28 Nov 2026): the storm atoll
    "The Underhang": "sky", "The Bonded Vaults": "crystal",
    "The North Shardcut": "crystal", "Low Hoist": "crystal", "The South Shardcut": "crystal",   # the gem quarries
    "The Old Workings": "crystal", "The Seam Heart": "crystal",
    "The Crownlands": "sky", "Ardenhall": "sky", "The Folly Grottoes": "crystal", "The Levy Vaults": "crystal",
    "The Rootdark": "fungal", "Lanternhang": "fungal", "The Spore Gallery": "fungal", "The Chain Socket": "crystal",
    "The Wardens' Deep": "crystal", "The Marrow Shaft": "crystal",
    "The Stonefallen": "sky", "Kindlewatch": "sky", "The Stormbelt": "sky", "Rodhaven": "sky", "The Veyrward March": "sky", "Wardenrise": "sky",
    "The Drydock Reach": "sky", "Ribhold": "sky",
    "The Hollow Bole": "crystal", "The Ballast Hold": "crystal", "The Slag Run": "crystal",
    "The Admiralty Yards: The Slipways": "crystal", "The Admiralty Yards: The Flagship": "crystal",
    "The Sundered Bastion: The Keep": "crystal", "The Sundered Bastion: The Footings": "crystal",
    "The Lapidary": "crystal",
    "The Founders' Deep": "dark_dungeon",
    "The Eighth Ring": "sky",
    "The Oubliette": "dark_dungeon", "The Oubliette: The Forgetting": "dark_dungeon",
    "The Spire's Root": "crystal", "The Spire's Root: The Brace Halls": "crystal",
    "The Spire's Root: The Anchor Heart": "crystal",
    "The Sallyports": "crystal", "The Bastion Undercroft": "crystal", "The Hollow Nest": "crystal", "The Sleeping Tomb": "crystal", "The Rime Cellars": "crystal",
    "The Snapped Chain": "crystal", "Vorgrun Hall: The Upper Hall": "crystal", "Vorgrun Hall: The Frozen Deep": "crystal",
    "Strikeglass Hollow": "crystal", "The Flooded Adit": "crystal", "The Thunderwell": "crystal",
    "The Tilting Fields": "sky", "Bracewell": "sky", "The Seedvault": "crystal", "Slip Hollow": "crystal",
    "The Anchor Pit": "crystal",
    "The Meridian Athenaeum: The Sealed Wing": "crystal",
    "Loftwood": "mythical_forest",                # its hanging village (no fights)
    "The Severed Vein": "crystal",                # the crack down the anchor's root
    "The Hanging Deep": "sky",                    # Veyl, hanging by its chains over open sky
    "The Glimmerpools": "crystal",                # the Canopy's glowing pool grotto
    "Rootmother's Hollow": "mythical_forest",     # down among the fastest tree's roots
    "Keelstone": "sky",                           # the Anchorfields' town (no fights)
    "Dawnspear Wreck": "sky",                     # the Bastions' town (no fights)
    "Lastlight": "sky",                           # the Firmament's town (no fights)
    "The Anchorfields": "sky",                    # the dawn sky over the shelf
    "The Ascendant Bastions": "sky",              # the storm sky over the star fort
    "The Stormroost": "sky",                      # Caelora's hidden maps fight under their own sky
    "The Orrery": "sky",
    "The Cloudwreck": "sky",
    "The Lost Tepui": "sky",
    "The Fading Firmament": "sky",                # the failing violet dusk over the dying heart
    "The Gravity Foundry": "fire_dungeon",        # the citadel's foundry: the pour and the furnaces
    "The Gravity Foundry: The Keelworks": "fire_dungeon",
    "The Ascendant Spire": "keep",                # the citadel's keep: the halls of the Ascendancy's command
    "The Ascendant Spire: The Command Spire": "sky",   # the top of the keep, open to the sky
    "Aurelion": "sky",                            # the golden sky over the capital
    "The Great Settlement": "jungle",             # the troll city in the tree's heart
    "The High Wilderness": "fe_giant_forest",        # Feralas's giant forest (BG2, 20 Dec 2026)
    "The Forgotten Coast": "fe_fog_groves",
    "The Twin Colossals": "fe_giant_forest",
    "Camp Mojache": "fe_giant_forest",               # the tauren camp in the forest clearing
    "Eclipsed Taurajo": "st_mulgore_rim",         # the town wall's defence; stand-in until Mulgore has its own
    "The Quillboar Ground": "mulgore",
    "Narache": "mulgore",
    "The Bloodhoof Approach": "mulgore",
    "The Survivors' Cave": "cave_warm",
    "Western Mulgore": "mulgore",
    "The Venture Co. Mine": "cave_warm",
    "The Eighteen Thrones": "et_door", "The Eighteen Thrones: The Low Thrones": "et_rain", "The Eighteen Thrones: The High Thrones": "et_wood", "The Eighteen Thrones: The Lit Thrones": "et_forge", "The Eighteen Thrones: The Last Throne": "et_last",          # the large one
    "Longfall": "lf_field", "Longfall: The Ship on Her Side": "lf_hall",
    "The Three Nights": "tn_causeway", "The Three Nights: No Lamps Lit": "tn_street", "The Three Nights: The Last of the Ground": "tn_step",          # the second (tools/raid_scenes.py)
    "Himmelhval": "th_hvalship",                     # the first T2 raid (docs/himmelhval_raid.md)
    "Himmelhval: The Cutting Floor": "th_redcut",
    "Himmelhval: The Red Halls": "th_hvalhalls",
    "Himmelhval: The Heart": "th_hvalheart",
    "The Fallen Bluff Approach": "fallen_bluff",     # the rises, over everything
    "The Fallen Bluff": "fallen_bluff",
    "The Fallen Bluff: The Hunter Rise": "fallen_bluff",
    "The Fallen Bluff: The Spirit Rise": "fallen_bluff",
    "The Fallen Bluff: The Elder Rise": "fallen_bluff",
    "The Fallen Bluff: The High Rise": "fallen_bluff",
    "The Fallen Bluff: The Black Sun": "fallen_bluff_sun",
    "Feathermoon Stronghold": "coast",            # the Sentinels' island
    "The Zukk'ash Hive": "hive",                  # the silithid dig
    "Timbermaw Hold": "mountain",                 # the Timbermaw's caldera
    "Central Azshara": "az_autumn_forest",          # Azshara's autumn forest and the Bay of Storms
    "East Azshara": "coast",                      # the drowned coast and the Drowned Court
    "Haldarr Den": "dark_dungeon",                # the satyrs' root warren
    "Hetaera's Grotto": "dark_dungeon",           # the naga's sea cave
    "The Rotroot Deeps": "dark_dungeon",          # the fel rot under Timbermaw Hold
    "The Drowned Palace": "dark_dungeon",         # Azshara's palace, half in the sea
    "The Drowned Palace: The Queen's Vault": "dark_dungeon",
    # --- Deadwind Pass (docs/deadwind_brief.md; its own art, sheet H3, 18 Nov 2026) -----------------------
    # --- Winterspring (docs/winterspring_background_prompts.md, sheets WS1 and WS2, Kyle's art 4 Dec 2026) --------
    "Everlook": "ev_streets",                     # the boomtown street, the zeppelin tower and the aurora
    "Menethil Harbor": "wl_menethil",             # the half-drowned harbour (EK1)
    "Wetlands North": "wl_marsh",             # the old marsh: wet grass, willows, grey light
    "Wetlands South": "wl_bayou",                 # the bayou: cypress, moss and black water (EK1)
    "Thelgen Rock": "mossy_dungeon",              # the ooze cave under the crag
    "The Drowned Pens": "mossy_dungeon",          # the flooded dragon pens under Grim Batol
    "Kargath": "bd_slot_canyons",                        # the Horde's canyon town
    # --- Desolace (claude/desolace_brief.md; Kyle's BG1, 20 Dec 2026)
    # --- Silithus (docs/silithus_brief.md, 22 Dec 2026): Tanaris's backdrops, and the hive's own
    "The Salt Road": "desert",
    "The Barrow Dens": "mossy_dungeon", "The Empty Glade": "mg_empty_glade",
    "The Drowned Moon": "mg_drowned_moon", "The Drowned Moon: The Full": "mg_the_full",
    "Tin Tamat": "tn_gadgetzan_ruins",
    "The Hive's Throat": "hive",
    "The Hive's Throat: The Hundred Mouths": "hive",
    # --- the Unwound Hours (docs/caverns_of_time_brief.md): Kyle's sheets CG-A to CG-C, 24 Dec 2026
    "The Long Lodge": "cv_lodge", "The Unnamed Shore": "cv_first_morning", "The Unfinished Hills": "cv_first_morning",
    "First Fire": "cv_first_morning", "Lanternwake": "cv_night_before", "The Last Open Shop": "cv_old_orgrimmar", "The Makers' Yard": "cv_first_morning", "The Hour That Stuck": "cb_athenaeum_sealed_wing", "The Hour That Stuck: Half Past": "cb_athenaeum_sealed_wing",
    "The Hour That Stuck: One Minute To": "coast", "The Festival House": "dm_evening_before", "The Ninth Generation": "cv_long_burning",
    "The Old Drag": "cave_warm", "The Old Drag: The First Camp": "cave_warm",
    "The Lantern Provinces": "cv_night_before", "The Moon Road": "cv_night_before", "The Quiet Azeroth": "savanna",
    "The Stopped Sea": "cv_stopped_sea", "The Long Burning": "cv_long_burning", "The Grown-Over City": "cv_old_orgrimmar", "Under the Drag": "cave_warm", "The Red Court": "cv_red_court",
    "Cenarion Hold": "desert",
    "The White Pans": "salt_flat",
    "The Listening Posts": "hive",
    "The Drowned Dunes": "abyssal_sands",
    "The Buried Town's Roofs": "tn_gadgetzan_ruins",
    "The Hivelands": "hive",
    "The Copied Street": "tn_gadgetzan_ruins",
    # --- Un'Goro Crater (docs/ungoro_brief.md, 21 Dec 2026): the game's own backdrops
    "The Lakkari Basin": "jungle",
    "Marshal's Refuge": "jungle",
    "The Terror Run": "jungle",
    "Hell Creek": "fe_giant_forest",
    "Fire Plume Ridge": "jungle",
    "The Plume": "st_ashvent",
    "The Fire Runs": "sg_gorge_rim",
    "The Cinder Fields": "sg_gorge_rim",
    "The Slithering Scar": "hive",
    "The Golakka Springs": "ws_hot_springs",
    "The Understory": "mossy_dungeon",
    "The Broken Wall": "hive",
    "The Hall of Sorting": "cb_athenaeum_sealed_wing",
    "The Breach": "hive",
    "The Plume's Throat": "st_ashvent",
    "The Dug Gallery": "hive",
    "The Dripping Seep": "dark_dungeon",
    "The Steaming Hollow": "ws_hot_springs",
    "The Glass Pipes": "st_ashvent",
    "Desolace North": "ds_burning_road",          # the grey waste and the road under the fortress
    "Ethel Rethor": "coast",                      # the Highborne ruins on the grey coast
    "The Golden Breaks": "ds_superbloom",         # the graft: badland, Joshua trees, the first flowers
    "Thunder Axe Fortress": "ds_thunder_axe",     # the Burning Blade's courtyard (tools/handbuilt_thunder_axe_fortress.py)
    "The Fel Pit": "ds_sunken_coven",
    # DIRE MAUL (21 Dec 2026): the ruin's rooms, and the rooms where it's still the evening before
    "Dire Maul": "dm_warpwood",
    "Dire Maul: The Warpwood Quarter": "dm_warpwood",
    "The Whole Glasshouse": "dm_moon_garden",
    "The Moonlit Walk": "dm_moon_garden",
    "Dire Maul: The Capital Gardens": "dm_capital_gardens",
    "Long Table Feast": "dm_evening_before",
    "Dire Maul: The Gordok Commons": "dm_gordok_commons",
    "The Hall of Guests": "dm_evening_before",
    "Dire Maul: The Evening Before": "dm_evening_before",
    "The Moon Garden": "dm_moon_garden",
    "Maraudon": "ds_maraudon",                    # Maraudon's mouth and its wings (tools/handbuilt_maraudon.py)
    "Maraudon: The Wicked Grotto": "ds_maraudon",
    "Maraudon: Foulspore Cavern": "fungal",       # the poisoned wing: spore and slime
    "The Hollow Below: The Ancient Burial Grounds": "dark_dungeon",   # the Hollow Below's tombs
    "The Hollow Below: The Hidden Depths": "ds_earth_song_falls",   # the spring cavern under the world
    "The Hollow Below: The Forgotten Sanctuary": "ul_hall_of_records",   # the old centaur city's halls
    "Maraudon: Earth Song Falls": "ds_earth_song_falls",             # under the fortress's hall: the pit they're calling something up from
    "Shadowprey Village": "ds_shadowprey",        # the village on the grey coast
    "Desolace South": "ds_burning_road",          # the sunken waste
    "Mannoroc Coven": "ds_sunken_coven",          # the demons' pit
    "The Coven Rim": "ds_sunken_coven",
    "The Mirror Flats": "salt_flat",              # the salt flats (the Shimmering Flats' pack)
    "Maraudon's Ravine": "ds_maraudon",           # the cut up to Maraudon's door
    "The Valley of Spears": "ds_maraudon",
    "The Grey Strand": "coast",
    "Desolace Middle": "ds_burning_road",         # the long grey between the camps
    "The Old Kodo Trail": "ds_kodo_graveyard",    # the herd's trail, bones along it
    "The Bone Fields": "ds_kodo_graveyard",       # the great graveyard
    "The Shadowprey Road": "ds_shadowprey",       # the road down to the coast
    "The Desert Gold": "ds_superbloom",           # the superbloom
    "The Saltglass": "salt_flat",                 # the salt pan (the Shimmering Flats' pack)
    "Hoofrock Hollow": "mossy_dungeon",           # the Kolkar's den under their camp: a plain dug cave
    "The Salt Sink": "crystal",                   # the salt cavern under the Saltglass, crusted white
    "The Hollow of Masks": "ds_sunken_coven",     # the satyrs' hollow under the Coven's rim
    "Badlands North": "bd_slot_canyons",                 # red mesas, slot canyons and sheer rims, the Needles' set
    "Badlands South": "bd_slot_canyons",                 # hoodoos, the Scar and the keepers' field
    "Dustbelch Grotto": "mossy_dungeon",          # the ogres' warren under the mounds: a plain dug cave
    "The Bone Hollow": "fire_dungeon",            # the black dragonflight cult's hollow, fire in the heart
    "Uldaman": "ul_excavation",                   # the dwarven dig under the Badlands (EK1)
    "Uldaman: The Hall of Records": "ul_hall_of_records",   # the titan vault (EK1)
    "Thorium Point": "sg_thorium_point",          # the Brotherhood's shelf on the rim (EK1)
    "The Gorge Rim": "sg_gorge_rim",              # black basalt, moss and steam, the glacier behind (EK1)
    "The Cauldron": "sg_cauldron",                # the Seam's lava and black crust (EK1)
    "The Blackrock Gate": "sg_blackrock_gate",    # the sealed gate at the Cauldron's end (EK1)
    "The East Steppes": "bs_east_steppes",        # golden grass under a big sky, one smoke on the horizon (SB1)
    "Flame Crest": "bs_flame_crest",              # the Horde's ridge fortress over the grass (SB1)
    "The West Steppes": "bs_burn_line",           # the burning half: gold on one side, black on the other (SB1)
    "The Scorch": "bs_scorch",                    # black glass and lava under the mountain's fist (SB1)
    "The Dreadmaul Den": "mossy_dungeon",         # the ogres' dug spiral
    "The Kurgan": "mossy_dungeon",                # the burial mound's passages
    "The Ember Clutch": "bs_egg_cave",            # the brood's egg-chambers; the Scorch's subzone too (SB1)
    "The Black Ordu": "bs_burn_line",             # the Tenth Banner's camp in its burned hollow (until its own art)
    "The Black Ordu: The Kiln Below": "bs_egg_cave",   # the dragons' kiln and brood cells under the ordu
    # the Steppes' subzones whose ground isn't their half's (names checked unique, 9 Dec 2026)
    "The Golden Edge": "bs_east_steppes",         # the west half's unburned grass
    "The Smoke Line": "bs_burn_line",             # where the east half is already burning
    "The Burn Line": "bs_burn_line",
    "The Black Grass": "bs_burn_line",
    "The First Camp": "bs_nine_banners",          # the herders' gers (SB1)
    "The Banners' Camp": "bs_nine_banners",
    "The Altar of Storms": "bs_altar_of_storms",  # the ogres' chained stones (SB1)
    "Blackrock Stronghold": "bs_blackrock_stronghold",   # the stronghold's gate (SB1)
    "The Slave Tunnels": "dark_dungeon",          # the Dark Irons' slave workings: their pipes and furnaces
    "The Glacier Tongue": "ws_glacier_foot",      # the piece of Vatnajokull that came down on the rim
    "The Steam Fields": "ws_hot_springs",         # the rim's fumarole field
    "The Seam Below": "fire_dungeon",             # the lava tube round the lake of fire
    "Winterspring West": "ws_spruce_snowfield",   # the snowfields: spruce, aspens and black peaks
    "The Snowfields": "ws_spruce_snowfield",
    "The Spruce Barrens": "ws_spruce_snowfield",
    "Timbermaw Post": "ws_spruce_snowfield",
    "Moonglade Pass": "ws_spruce_snowfield",
    "The Everlook Road": "ws_spruce_snowfield",
    "Starfall Village": "ws_starfall",            # the druids' lodges and the moonwell
    "Lake Kel'Theril": "ws_kel_theril",           # the frozen lake and the highborne ruins
    "The Ruins of Kel'Theril": "ws_kel_theril",
    "Frostfire Hot Springs": "ws_hot_springs",
    "The Frostfire Grotto": "ws_frostfire_grotto",  # West's cave, under the springs
    "Winterfall Hollow": "ws_winterfall_village", # the rot reaching West
    "Winterspring East": "ws_ice_thistle",        # the wind-scoured hills
    "The Frozen Reach": "ws_ice_thistle",
    "Owl Wing Thicket": "ws_owl_wing",            # the oldest spruce and the owls' roost
    "Winterfall Village": "ws_winterfall_village",  # the furbolgs' village going black
    "The Winterfall Creek": "ws_winterfall_village",
    "The Muskeg": "ws_spruce_snowfield",          # black spruce and frozen kettle ponds
    "The Ice Thistle Hills": "ws_ice_thistle",
    "The Ice Thistle Caves": "ws_ice_thistle_caves",  # East's cave, the yetis' (map goes in with the caves)
    "Frostwhisper Gorge": "ws_ice_thistle",
    "Winterspring North": "ws_tundra_river",      # the river running wide across the gravel
    "The Frozen North": "ws_tundra_river",
    "The Braided Flats": "ws_tundra_river",
    "The Trapline": "ws_spruce_snowfield",
    "Frostsaber Rock": "ws_high_glacier",
    "The High Glacier": "ws_high_glacier",
    "The Slumps": "ws_tundra_river",
    "The Deeps' West Door": "ws_deep_dens",
    "The Deeps' East Door": "ws_deep_dens",
    "The Long Thaw": "ws_ice_cavern",             # nobody fights in here
    "The Winterfall Deeps": "ws_deep_dens",       # North's two-door cave: the dens, and ice from the Throat on
    "The West Dens": "ws_deep_dens",
    "The East Dens": "ws_deep_dens",
    "The Warden's Burrow": "ws_deep_dens",
    "The Thaw-Mother's Den": "ws_deep_dens",
    "The Rot Hollow": "ws_deep_dens",
    "The Throat": "ws_ice_cavern",
    "The Ice Cavern": "ws_ice_cavern",
    # the Frostfire Grotto's rooms (the cave itself is mapped above) and the Ice Thistle Caves'
    "The Vent": "ws_frostfire_grotto",
    "The Spokes": "ws_frostfire_grotto",
    "The Western Basins": "ws_frostfire_grotto",
    "The Middle Basin": "ws_frostfire_grotto",
    "The Eastern Basins": "ws_frostfire_grotto",
    "The Scalding Basin": "ws_frostfire_grotto",
    "The Heel": "ws_ice_thistle_caves",
    "The Pad": "ws_ice_thistle_caves",
    "The Toes": "ws_ice_thistle_caves",
    "Icemaw's Den": "ws_ice_thistle_caves",
    "Shatterhide's Toe": "ws_ice_thistle_caves",
    "The Claws": "ws_ice_thistle_caves",
    "Winterspring South": "ws_glacier_foot",      # the icefall, the moraine and the meltwater lake
    "The Southern Snows": "ws_glacier_foot",
    "The Moraine": "ws_glacier_foot",
    "The Glacier Foot": "ws_glacier_foot",
    "The Hyjal Border": "ws_hyjal_border",        # winter stops at a wall of pale light
    "The Frostsaber Run": "ws_ice_thistle",
    "The Mazthoril Slopes": "ws_high_glacier",    # outside the caves: the dungeon gets mz_ice_halls
    "The Darkwhisper Approach": "dw_gorge",       # the open gorge up to the door is the WS3 gorge picture
    "Mazthoril": "mz_ice_halls",                  # WS3: the blue dragons' caves, the first floor
    "The Frozen Gate": "mz_ice_halls", "The Warden's Hall": "mz_ice_halls", "The Crystal Gallery": "mz_ice_halls",
    "The Shard Nursery": "mz_ice_halls", "The Rime Walk": "mz_ice_halls", "Neltheria's Study": "mz_ice_halls",
    "Mazthoril: The Deep Lair": "mz_lair",        # the lair, the hoard and the clutch
    "The Melt Steps": "mz_lair", "The Hoard": "mz_lair", "The Clutch Cavern": "mz_lair",
    "Darkwhisper Gorge": "dw_gorge",              # WS3: the gorge, the first floor
    "The Broken Seal": "dw_gorge", "The Whispering Narrows": "dw_gorge", "The Whisperer's Hollow": "dw_gorge",
    "The Fel-Lit Ledge": "dw_gorge", "The Pit": "dw_gorge",
    "Darkwhisper Gorge: The Rift": "dw_depths",   # the rift
    "The Rift's Edge": "dw_depths", "The Watcher's Chains": "dw_depths", "The Breach": "dw_depths",
    "Deadwind West": "deadwind_west",             # the dead forest and the Widows' Wood
    "Deadwind East": "deadwind_east",             # the stopped gorge and the rupture
    "Ariden's Watch": "aridens_watch",            # the liquidators' camp, in the dead forest
    # --- Moonglade (docs/moonglade_brief.md, 18 Nov 2026): no monsters yet, but every map has one
    "Moonglade": "fantasy_forest",
    "The Widows' Nest": "widows_nest",            # the spiders' funnel, in the webbed wood
    "The Drowned Seep": "drowned_seep",           # the drain under the Drowned Hollow
    "The Exclusion Zone": "ez_under_the_wheel",   # under the wheel
    "The Exclusion Zone: The Reactor Hall": "ez_reactor_hall",
    "The Exclusion Zone: The Foot": "ez_the_foot",
    "Eastern Kingdoms - Stranglethorn": "jungle",  # region label over the tropical zones

    # --- desert and salt ---------------------------------------------------
    "Northern Tanaris": "tn_gadgetzan_ruins",
    # THESE THREE NO LONGER BORROW. Kyle, 7 Nov: "We now have like 60+
    # backgrounds. No reason to reuse the same background over and over."
    # Each of these is a named, written place that was drawing generic art
    # from a neighbour's pack - the Abyssal Sands and Glittervein both drew
    # the same three Tanaris dunes, and Rocky Pass drew whatever the mountain
    # pack happened to pick. One bespoke image each is a thin pack, and that
    # is fine: a thin pack of the right place beats a deep pack of the wrong
    # one, which is the whole lesson of the Barrens-as-Egypt bug.
    "The Abyssal Sands": "abyssal_sands",         # collapse pits across open desert
    # "The Shimmering Flats" is set in the .update() below, to salt_flat. The salt pack DOES
    # exist (assets/backgrounds/salt_flat); the note that once sat here saying otherwise was
    # stale, and the dead "desert" entry it justified has been removed.
    "Glittervein": "glittervein",                 # dead desert rim; the lake is the floor, not the backdrop

    # --- rock, canyon, highland. The mountain pack has 30 images and until
    #     now served nothing at all.
    "Southern Thousand Needles": "mountain",      # mesas and sheer rims
    "The Aspen Wilderness": "aw_aspen_wilderness",           # real elevation, headwalls, glacial benches
    "Rocky Pass": "frozen_ruins",                 # "an alpine dungeon above the treeline... outside"
    "Serena's Hollow": "mountain",                # "THE CLIFF GORGE"
    "Thunder Ridge": "mountain",                  # canyon rooms in red-rock Durotar
    "Boulder Lode Mine": "mountain",              # switchback terraces cut into cliffs
    "Windshear Mine": "dark_dungeon",             # Stonetalon: a goblin dig, broken through into a chimney

    # --- roofed stone ------------------------------------------------------
    # A stepped pit with barred gates, which is what it is. It will not actually be seen until
    # the arena has fighters in it - it currently has no encounter table at all - but the wiring
    # should be right before the roster lands, not after.
    "Gurbashi Arena": "arena",
    # Tiragarde is a KEEP on cave_dark, so the biome split above misses it -
    # ten places in a stone fort drawing a rock cave. Overridden by name
    # rather than by changing its biome, which would repaint its floor.
    "Tiragarde Keep": "keep",
    "Dun Garok": "dark_dungeon",                  # "the dwarves cut it square"
    "Durnholde Keep": "dark_dungeon",             # curtain wall, dead keep, collapsed undercroft
    "The Broodspiral": "dark_dungeon",            # silithid hive spiralling into the earth
    "The Undercrust": "dark_dungeon",             # the hive under the salt pan
    "The Deep Bloom": "dark_dungeon",             # grown tissue imitating architecture; nearest fit

    # --- ice ---------------------------------------------------------------
    "The Weeping Ice": "ice_dungeon",             # "a dying glacier's plumbing"
}

# ---------------------------------------------------------------------------
# SUBZONES THAT ARE NOT THEIR PARENT.
#
# Kyle, 7 Nov: "subzones should not always look identical to overworld, some
# can. But they don't HAVE to be identical to overworld."
#
# They default to the parent, and for most of the 726 that is right - a named
# clearing in Ashenvale is still Ashenvale. These twenty-four are the ones
# where the subzone's own name states terrain the parent pack cannot show, so
# the default was actively lying: The Drownbell SHORE drew Tanaris dunes, the
# CRYSTAL Cavern drew a lava hall, and the Kelp Garden drew an ice cave.
#
# This is the same seam as the zone table above - a subzone listed here needs
# no SUBZONE_BIOME entry, so none of its floor or wall tiles move. The names
# were checked unique across the subzone set first; two subzones in different
# zones share a name ("The Cistern", "The Hollow Mouth") and neither is here,
# because one flat key cannot tell them apart.
ZONE_BACKGROUND.update({
    # Shorelines inside inland zones. Six more of the same bug the coast pack
    # was built for - they were fighting in desert, savanna, jungle, forest.
    "The Drownbell Shore": "coast",       # Northern Tanaris
    "Merchant Coast": "coast",            # Northern Barrens
    "The Drowned Coast": "coast",         # Southern Stranglethorn
    "The Western Strand": "coast",        # Western Hillsbrad
    "Purgation Shore": "coast",           # Western Hillsbrad
    "Whispering Shore": "coast",          # Western Tirisfal

    # Standing water in dry country. Lushwater and the Forgotten Pools already
    # had their own biome; these two never did.
    "Stagnant Oasis": "savanna_oasis",    # Northern Barrens
    "Trailwater Spring": "savanna_oasis", # Valley of Trials
    "Sludge Fen": "jungle",               # Northern Barrens; matches Slug Fens
    "Sagewood Grove": "savanna",          # Valley of Trials - green pocket in red rock

    # Rock standing out of grassland and desert.
    "Boulder'gor Crags": "mountain",      # Arathi West
    "Kolkar Crag": "mountain",            # Durotar
    "Thunder Ridge Approach": "mountain", # Durotar
    "Dreadmist Peak": "mountain",         # Central Barrens
    "Blackthorn Ridge": "mountain",       # Southern Barrens

    # Cut stone and buried stone.
    "Ruins of Lordaeron": "keep",         # Eastern Tirisfal - a city wall, not woodland
    "Twilight Barrow": "dark_dungeon",    # Ashenvale East - a burial mound is roofed
    # FELWOOD (claude/felwood_brief.md). The South is reclaimed Ashenvale and keeps the woodland pack,
    # but the North is the demon wastes and fought in that same glowing-motes forest until 15 Nov 2026.
    # The Fel Line is where the North bleeds into the South: the dead country starts there.
    "North Felwood": "fw_demon_wastes",
    "Timbermaw Tunnel": "mossy_forest",        # the furbolgs' tunnel through the mountain
    "The Fel Line": "fw_demon_wastes",
    "Deep Elem Mine": "dark_dungeon",     # Silverpine South
    "Agamand Family Crypt": "dark_dungeon",   # Western Tirisfal
    "The Crypt of Dun Garok": "dark_dungeon", # Dun Garok
    "The Crystal Cavern": "crystal",      # Burning Blade Coven - said so in the name

    # Underwater, which the game has art for and was not using.
    "Naga Ruins": ("nautical", "Flooded"),      # Echo Isles
    "Shipwreck Cove": ("nautical", "Flooded"),  # Sunken Grotto of the Deep
    "The Kelp Garden": ("nautical", "Flooded"), # Sunken Grotto of the Deep
    "The Pearl Lagoon": ("nautical", "Flooded"),   # the Shallows (claude/underwater_zone_brief.md)
    "The Outer Reef": ("nautical", "Flooded"),
    "The Sunlit Canopy": ("nautical", "Flooded"),
    "The Kelp Halls": ("nautical", "Flooded"),
    "The Holdfasts": ("nautical", "Flooded"),
    "The Reef Wall": ("nautical", "Flooded"),
    "The Coral Gardens": ("nautical", "Flooded"),
    "The Brine Marches": ("nautical", "Flooded"),
    "The Glow Plains": ("nautical", "Flooded"),
    "The Lantern Trench": ("nautical", "Flooded"),
    "Bellmoor": ("nautical", "Flooded"),
    "Tidelight": ("nautical", "Flooded"),
    "Lastglow": ("nautical", "Flooded"),
    'The White Reef': ("nautical", "Flooded"),
    "The Drowned Fleet": ("nautical", "Flooded"),
    "The Tide-Spire": ("nautical", "Flooded"),
    "The Coral Throne": ("nautical", "Flooded"),
    # the sea's four caves (tools/handbuilt_sea_caves.py)
    "The Humming Hole": ("nautical", "Flooded"),
    "The Bladder Grotto": ("nautical", "Flooded"),
    "The Pale Meander": ("nautical", "Flooded"),
    "The Whale Fall": ("nautical", "Flooded"),
    "The Black Chimneys": ("nautical", "Flooded"),
    "The Drowned Lantern": ("nautical", "Flooded"),
    "The Bakunawa's Cradle": ("nautical", "Flooded"),
    "Ryugu's Ruin": ("nautical", "Flooded"),
    "The Taniwha's Deep": ("nautical", "Flooded"),
    'The Challenger Deep': ("nautical", "Flooded"),
    "The Drowned Crypt": ("nautical", "Flooded"),  # Sunken Temple Grotto
    # the Sunless Call, the Tempest raid (tools/handbuilt_sunless_call.py): the rim, then under the water
    "The Sunless Call: The Rim": ("nautical", "Flooded"),
    "The Sunless Call: The Descent": ("nautical", "Flooded"),
    "The Sunless Call: The Floor": ("nautical", "Flooded"),
    "The Sunless Call: The Hush": ("nautical", "Flooded"),
})

ZONE_BACKGROUND.update({
    # --- at sea and on deck, variant pinned (see VARIANT_FOLDERS["nautical"]) -------------
    "Ratchet": ("nautical", "Deck"),                     # crescent harbour, the only waterfront
    "The Crossing": ("nautical", "Deck"),                # the boat home from Booty Bay
    "Pearlwatch": ("nautical", "Deck"),                  # the stilt village's boardwalks over the lagoon
    "The Bloodsail Anchorage": ("nautical", "Deck"),     # a cove, not a ship at all
    "The Bloodsail Raider": ("nautical", "Deck"),        # weather deck, stern to bow
    "The Sunless Call": ("nautical", "Deck"),            # the raid's boat (the Raider's deck, hired out)
    "The Galleon's Weather Deck": ("nautical", "Deck"),
    "The Lashings": ("nautical", "Deck"),                # nine hulls lashed together

    # --- below decks ----------------------------------------------------------------------
    "The Captain's Cabin": ("nautical", "Hold"),
    "The Galleon's Hold": ("nautical", "Hold"),
    "The Raider's Hold": ("nautical", "Hold"),

    # --- standing water underground ---------------------------------------------------------
    "Azurelode Mine": ("nautical", "Flooded"),           # "one great SUMP of standing water"
    "Rotvine Hollow": ("nautical", "Flooded"),           # flooded root cavern
    "The Cistern": ("nautical", "Flooded"),              # the outflow, pulled down and pushed up
    # --- under the Abyssal Sands (Kyle, 13 Nov 2026) ----------------------------------------
    # The Dry Deep is rock and dark. The Black Strand under it is three places and each fights
    # in its own light: the fungi, the hive, and bare cave everywhere else.
    "The Dry Deep": "dark_dungeon",
    "The Black Strand": "dark_dungeon",
    "Onyxhollow": "dark_dungeon",
    "The Lantern Wood": "fungal",
    "The Last Water": "fungal",
    "The Chitin Reach": "hive",
    "The Royal Cell": "hive",
    "The Drownbell": ("nautical", "Flooded"),            # pirate cove under the Tanaris range
    "The Drowned Shrine": ("nautical", "Flooded"),       # flooded colonnade
    "The Drowning Floor": ("nautical", "Flooded"),       # "where the year's flood goes"
    "Veilfall Cave": ("nautical", "Flooded"),            # ring terraces round a plunge pool

    # --- crystal and arcane -----------------------------------------------------------------
    "The Crystalline Underdark": "crystal",              # "IT MUST NOT READ AS A CAVE"
    "The Hollow Geode": "crystal",                       # the druse gallery
    "Gallery Zero": "crystal",                           # the Underdark raid under Kael's Bastion
    "The Mother Vein": "crystal",                        # walking inside the ore shoot
    "The Frostward Descent": "crystal",                  # ice into seam into arcane

    # --- grown, not built -------------------------------------------------------------------
    "The Deep Bloom": "fungal",                          # "FROM ARCHITECTURE INTO TISSUE"

    # --- hives ------------------------------------------------------------------------------
    "The Broodspiral": "hive",                           # the silithid hive spiralling down
    "The Undercrust": "hive",                            # the hive under the salt pan

    # --- a salt pan is not a desert ----------------------------------------------------------
    "The Shimmering Flats": "salt_flat",                 # "A salt pan is dead flat"

    # --- dressed stone, not rock --------------------------------------------------------------
    "Dun Garok": "keep",                                 # "the dwarves cut it square"
    "Durnholde Keep": "keep",                            # curtain wall and a dead keep

    # --- timber deck over open sky ------------------------------------------------------------
    "Zeppelin Tower": "sky",
    "Undercity Zeppelin Tower": "sky",
    "Grom'gol Zeppelin Tower": "sky",            # its Stranglethorn twin, missed when the pair was set

    # --- fel corruption is not a magma cave -----------------------------------------------------
    # Kyle, 2026-10-31: "grom's rest is a fel dungeon and it just has standard RFC background."
    # Exactly right, and the cause was structural rather than a typo: Grom's Rest is built on the
    # cave_warm biome, cave_warm routes to fire_dungeon, and fire_dungeon is the Ragefire pack. For
    # a Burning Blade magma cave that mapping is correct; for a demon-corrupted forest dungeon it
    # is the wrong colour entirely. blighted is the purple-and-fel-green corruption set.
    "Grom's Rest": "blighted",

    # --- built, not dug -------------------------------------------------------------------------
    # Ambermill is a mage tower with a library and a lab in it - "THE STACKED OCTAGONS", dressed
    # stone floor by floor. It was on cave_warm too, so it was fighting in Ragefire's magma as well.
    "Ambermill Tower": "keep",
    # Kael's Bastion is the Codex's index-town: "every line of it was decided in advance". A built
    # place of galleries and dressed stone, not the green field mossy_forest gave it.
    "Kael's Bastion": "keep",

    # --- height is the whole point --------------------------------------------------------------
    # Freewind Post's own builder says the job is "SELLING HEIGHT" in "the 'high in the air' style
    # that you did with the zepplin towers" - so it belongs in the same pack they use, not in a
    # forest it sits a thousand feet above.
    "Freewind Post": "sky",

    # --- salt, and a desert port ----------------------------------------------------------------
    "Saltwheel": "salt_flat",                    # a town ON the salt pan; it had a green forest
    "Steamwheedle Port": "desert",
    "Fourth Peg": "tn_gadgetzan_ruins",                      # the survey town on the Abyssal Sands               # the Tanaris town that won; it had a green forest
})


# THE CAELORA ROUTE (CB1 and CB2, 28 Nov 2026): every place on the route fought in borrowed sky, crystal or forest art
# until these. Zones and caves first, then the subzones whose ground isn't their parent's.
ZONE_BACKGROUND.update({
    "The White Expanse": "cb_white_expanse", "Lumen Reach": "cb_white_expanse",
    "The Wellstone Cistern": "cb_cistern_grotto", "The Shardlight Grotto": "cb_cistern_grotto",
    "The Shattered Reaches": "cb_shattered_reaches", "Anchorhold": "cb_anchorhold",
    "The Severed Vein": "cb_severed_vein", "The Hanging Deep": "cb_hanging_deep",
    "The Gilded Canopy": "cb_gilded_canopy", "Loftwood": "cb_loftwood",
    "The Lenswold": "cb_lenswold", "Lowstair": "cb_lowstair",   # CB3, 29 Nov 2026: the Lenswold, two subzones, both caves, both floors
    "The Orrery Gardens": "cb_orrery_gardens", "The Drift Platforms": "cb_drift_platforms",
    "The Coffer Ring": "cb_coffer_ring",          # CB4, 29 Nov 2026: the ring, its subzones and its two caves
    "The Underhang": "cb_underhang", "The Bonded Vaults": "cb_bonded_vaults",
    "The Wrack Shore": "cb_wrack_shore", "The Gnawed Rim": "cb_gnawed_rim", "The Tithe Yards": "cb_tithe_yards",
    "The Bonded Stores": "cb_bonded_stores", "The Sunward Causeway": "cb_sunward_causeway",
    "The North Shardcut": "cb_north_shardcut",    # CB5, 29 Nov 2026: both halves, four subzones, both caves
    "The South Shardcut": "cb_south_shardcut", "Low Hoist": "cb_north_shardcut",
    "The Cutting Ledges": "cb_cutting_ledges", "The Haul Road": "cb_haul_road",
    "The Splitstone Camp": "cb_splitstone_camp", "The Brightvein": "cb_brightvein",
    "The Old Workings": "cb_old_workings", "The Seam Heart": "cb_seam_heart",
    # the Tilting Fields (14 Dec 2026): borrowed from the route's own sheets, nearest in kind, until it has its own
    "The Tilting Fields": "cb_white_expanse", "The Gatefield": "cb_white_expanse", "Bracewell": "cb_white_expanse", "Bracewell Isle": "cb_white_expanse",
    "The Long Furrows": "cb_pylon_fields", "The Leaning Acre": "cb_hanging_gardens",
    "The Millwater Isles": "cb_sun_road", "The Sinking Pasture": "cb_gnawed_rim", "The Anchor Yards": "cb_tithe_yards",
    "The Seedvault": "cb_bonded_stores", "Slip Hollow": "cb_severed_vein", "The Anchor Pit": "cb_old_workings",
    # the Rootdark (15 Dec 2026): borrowed, nearest in kind, until it has its own
    "The Rootdark": "cb_underhang", "The Hoist Foot": "cb_underhang", "The Catch": "cb_underhang",
    "Lanternhang": "cb_rootmothers_hollow", "The Spore Gallery": "cb_glimmerpools", "The Chain Socket": "cb_old_workings",
    "The Wardens' Deep": "cb_undercroft", "The Marrow Shaft": "cb_severed_vein",
    "The Rootmat": "cb_rootmothers_hollow", "The Glowcap Shelves": "cb_glimmerpools", "The Chainwood": "cb_rootward",
    "The Warrens": "cb_severed_vein", "The Crystal Heart": "cb_severed_vein", "Wardens' Hollow": "cb_old_workings",
    # the Stonefallen (15 Dec 2026): borrowed, nearest in kind (white sky stone), until it has its own
    "The Stonefallen": "cb_white_expanse", "Kindlewatch": "cb_white_expanse",
    "The Stormbelt": "cb_crownlands", "Rodhaven": "cb_crownlands", "The Veyrward March": "cb_crownlands", "Wardenrise": "cb_crownlands",
    "The Sallyports": "cb_bonded_stores", "The Bastion Undercroft": "cb_undercroft", "The Hollow Nest": "cb_glimmerpools",   # borrowed, nearest in kind, until it has its own
    "The Sleeping Tomb": "cb_undercroft", "The Rime Cellars": "cb_bonded_stores", "The Snapped Chain": "cb_glimmerpools",
    "Vorgrun Hall: The Upper Hall": "cb_undercroft", "Vorgrun Hall: The Frozen Deep": "cb_glimmerpools",
    "Strikeglass Hollow": "cb_glimmerpools", "The Flooded Adit": "cb_bonded_stores", "The Thunderwell": "cb_undercroft",
    # the Drydock Reach (16 Dec 2026): the yards' own crane-and-crate yard for the Reach, the town and the flagship's
    # open deck; the Felling's logging camp where the windwood's coming down; borrowed, nearest in kind, below ground
    "The Drydock Reach": "cb_tithe_yards", "Ribhold": "cb_tithe_yards", "The Felling": "cb_felling_camp",
    "The Timberyards": "cb_felling_camp", "The Hollow Bole": "cb_rootmothers_hollow",
    "The Ballast Hold": "cb_bonded_vaults", "The Slag Run": "cb_old_workings",
    "The Admiralty Yards: The Slipways": "cb_bonded_vaults", "The Admiralty Yards: The Flagship": "cb_tithe_yards",
    "The Sundered Bastion: The Keep": "cb_undercroft", "The Sundered Bastion: The Footings": "cb_bonded_stores",   # borrowed, nearest in kind
    # the Lapidary (17 Dec 2026): the Shardcut's own crystal caverns, the nearest in kind to its cutting halls
    "The Lapidary": "cb_seam_heart",
    "The Founders' Deep": "cb_undercroft",
    "The Eighth Ring": "cb_drift_platforms",                 # the wreck in the cloud (17 Dec 2026)
    "The Oubliette": "cb_bonded_vaults",                     # the houses' gaol (17 Dec 2026)
    "The Oubliette: The Forgetting": "cb_undercroft",        # the bottom of the shaft
    "The Spire's Root": "cb_athenaeum_sealed_wing",          # the palace's foundations (17 Dec 2026)
    "The Spire's Root: The Brace Halls": "cb_severed_vein",  # the braces round the anchor's shaft
    "The Spire's Root: The Anchor Heart": "cb_anchorhold",   # the anchor itself
    "The Crownlands": "cb_crownlands", "Ardenhall": "cb_hanging_gardens",   # CB6, 29 Nov 2026: the Crownlands, its subzones, both caves
    "The Hanging Gardens": "cb_hanging_gardens", "The Founders' Isles": "cb_founders_isles", "The Sun Road": "cb_sun_road",
    "The Valcrest Bastide": "cb_valcrest_bastide", "The Gate Approach": "cb_gate_approach",
    "The Folly Grottoes": "cb_folly_grottoes", "The Levy Vaults": "cb_levy_vaults",
    "The Specimen Vaults": "cb_specimen_vaults", "The Undercroft": "cb_undercroft",
    "The Meridian Athenaeum": "cb_athenaeum_academy", "The Meridian Athenaeum: The Sealed Wing": "cb_athenaeum_sealed_wing",
    "The Glimmerpools": "cb_glimmerpools", "Rootmother's Hollow": "cb_rootmothers_hollow",
    "The Stormreach": "cb_stormreach", "The Pylon Fields": "cb_pylon_fields", "The Boneshelf": "cb_boneshelf",
    "The Felling Camp": "cb_felling_camp", "The Strangled Sanctuary": "cb_strangled_sanctuary",
    "The Rootward": "cb_rootward",
    # the 1-24 sky's hidden maps (29 Nov 2026), on the nearest of the route's own art until their sheet (CB7) lands
    "The Amber Run": "cb_rootmothers_hollow", "The Splitlight": "cb_brightvein", "The Coil": "cb_coil",
    "The Hedgewild": "cb_hedgewild", "The Salar": "cb_salar"   # CB7, 29 Nov 2026,
})

from world.homebrew_zones import backgrounds as _homebrew  # noqa: E402  (the homebrew levelling zones)
ZONE_BACKGROUND.update(_homebrew())


def get_background_for_place(place_name, biome_id):
    """-> (folder, variant_or_None) for a named zone/cave, falling back to its biome.

    The override wins because it is about this specific place, while the biome is about the
    palette of a whole family of places.
    """
    entry = ZONE_BACKGROUND.get(place_name)
    if isinstance(entry, tuple):
        return entry[0], entry[1]
    if entry:
        return entry, None
    return get_background_for_biome(biome_id)


def get_background_for_biome(biome_id):
    """Biome tag -> (folder, variant_or_None).

    BIOME_TO_BACKGROUND may hold a (folder, variant) pair, exactly as
    ZONE_BACKGROUND does, for a biome whose whole subject IS one variant of a
    variant pack - cave_flooded_ruins is nautical/Flooded and nothing else.
    Without this it would have to name a flat pack, which is how eight
    drowned-stonework places ended up in a dry crypt."""
    entry = BIOME_TO_BACKGROUND.get(biome_id, "mossy_forest")
    if isinstance(entry, tuple):
        return entry[0], entry[1]
    return entry, None


def get_background_folder(biome_id):
    """Biome tag -> background folder name, variant discarded. Always returns
    something valid (falls back to mossy_forest, the least visually-specific
    pack, for any biome tag this table hasn't seen yet - new zones/biomes
    shouldn't have to touch this file just to get *a* background).

    Prefer get_background_for_biome: a caller that drops the variant on a
    variant pack lands on whatever the loader picks first, which for nautical
    means a drowned mine resolves to a sunlit quarterdeck."""
    return get_background_for_biome(biome_id)[0]


def get_variant_options(folder_name):
    """Return the sub-variant folder names for a background folder, or None
    if that folder is flat (no sub-variants)."""
    return VARIANT_FOLDERS.get(folder_name)


def resolve_place(zone_name, subzone_name=None, is_cave=False):
    """-> (folder, variant_or_None, biome) for wherever a fight is happening.

    THE ONE PLACE this decision is made. It used to live inline in
    ui/combat_background_loader.py, which meant qa_combat_combat_backgrounds
    could only approximate it - and an audit that approximates the thing it
    is auditing reports bugs that are its own. Precedence, most specific
    first: a ZONE_BACKGROUND override on the subzone, the subzone's own
    SUBZONE_BIOME entry, an override on the parent zone, the parent's biome.
    """
    from world.tile_textures import get_biome_for_zone, get_subzone_biome_by_name

    # A HIDDEN ZONE fights in its parent's backdrop unless it has its own (world/hidden_zones.py):
    # Kyle, 14 Nov 2026, "hidden Dungeons can look similar to their base Dungeons".
    from world.hidden_zones import parent as _hidden_parent
    if zone_name not in ZONE_BACKGROUND and _hidden_parent(zone_name):
        zone_name = _hidden_parent(zone_name)
        if subzone_name and subzone_name not in ZONE_BACKGROUND:
            subzone_name = None
    own = get_subzone_biome_by_name(subzone_name)
    biome = own or get_biome_for_zone(zone_name, is_cave=is_cave)
    if subzone_name and subzone_name in ZONE_BACKGROUND:
        folder, variant = get_background_for_place(subzone_name, biome)
        return folder, variant, biome
    if own:
        folder, variant = get_background_for_biome(own)
        return folder, variant, biome
    folder, variant = get_background_for_place(zone_name, biome)
    return folder, variant, biome
