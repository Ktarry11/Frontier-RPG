"""Every way out of a map is framed by something that looks like a way out.

Kyle, 10 Nov 2026: entrance art is MISSING for most exits. Measured 12 Nov: 183 of them were a
glowing tile in open ground - 95 road links, 66 ways out of a cave seen from inside, 22 doors
into the newer dungeons. The hand-built zones each place their own cave mouths, and that is the
reason so many were bare: a link added to world/portal_manager.py later had nobody to draw it.

So this is a PASS OVER THE FINISHED WORLD, like world/portal_art.clear_exits and for the same
reason - a rule taught to one generator is forgotten by the next. It runs once, after every map
exists, finds each (map -> destination) link with no entrance art on it, picks the piece that
belongs there and stands it over the portal tile with the tile in its opening.

WHAT IT WILL NOT DO:
  * touch a link that already has entrance art - hand placement always wins;
  * block anything. A frame is drawn, not solid: these go onto finished maps with roads, NPCs
    and arrival tiles already where they are, and a gatepost that seals a road is a worse bug
    than a gatepost you can clip the corner of;
  * cover another door, or another frame.

Which piece goes where is the three tables below. They are data, on purpose: when a sheet of
better art arrives, a line changes here and nothing else does.
"""
import os
import re

from world.npc_clearance import covered
from world.portal_art import is_entrance_art

ART = "assets/tiles/cave_entrances/"

#: THE WAY OUT of a dungeon, by which dungeon. First match wins; each entry may list several
#: looks, and a dungeon with more than one exit takes them in turn.
OUT_OF = [
    # Caelora (docs/archive/caelora_gate_art_prompts.md, sheet CG1)
    (r"^The Seedvault$", ["ent_exit_stone_stairs"]),               # the Tilting Fields (14 Dec 2026)
    (r"^Slip Hollow$", ["ent_exit_crystal"]),
    (r"^The Anchor Pit$", ["ent_exit_mine_adit"]),
    (r"^The Spore Gallery$", ["ent_exit_fern_cavern"]),            # the Rootdark (15 Dec 2026)
    (r"^The Chain Socket$", ["ent_exit_dwarven_vault"]),
    (r"^The Wardens' Deep$", ["ent_exit_crypt_stairs"]),
    (r"^The Sleeping Tomb$", ["ent_exit_kharad_stair"]),           # the Stonefallen (15 Dec 2026)
    (r"^The Rime Cellars$", ["ent_exit_stone_stairs"]),
    (r"^The Snapped Chain$", ["ent_exit_ice_tunnel"]),
    (r"^Vorgrun Hall: The Upper Hall$", ["ent_exit_kharad_stair"]),
    (r"^Vorgrun Hall: The Frozen Deep$", ["ent_exit_ice_tunnel"]),
    (r"^Strikeglass Hollow$", ["ent_exit_crystal"]),                # the Stormbelt (15 Dec 2026)
    (r"^The Flooded Adit$", ["ent_exit_mine_adit"]),
    (r"^The Thunderwell$", ["ent_exit_ae_stair_up"]),
    (r"^The Sallyports$", ["ent_exit_stone_stairs"]),              # the Veyrward March (15 Dec 2026)
    (r"^The Bastion Undercroft$", ["ent_exit_crypt_stairs"]),
    (r"^The Hollow Nest$", ["ent_exit_crystal"]),
    (r"^The Hollow Bole$", ["ent_exit_root_hollow"]),               # the Drydock Reach (16 Dec 2026)
    (r"^The Ballast Hold$", ["ent_exit_wreck_hull"]),
    (r"^The Slag Run$", ["ent_exit_lava_fissure"]),
    (r"^The Admiralty Yards: The Slipways$", ["ent_exit_foundry"]),
    (r"^The Lapidary$", ["ent_exit_mine_adit"]),                      # the Shardcut (17 Dec 2026)
    (r"^The Founders' Deep$", ["ent_exit_crypt_stairs_b"]),          # the Crownlands (17 Dec 2026)
    (r"^The Eighth Ring$", ["ent_exit_ae_stair_up"]),                 # Aurelion (17 Dec 2026)
    (r"^The Oubliette", ["ent_exit_ae_stair_up"]),                    # Aurelion (17 Dec 2026), both floors' ways out
    (r"^The Spire's Root", ["ent_exit_crystal"]),                     # Aurelion (17 Dec 2026), its ways out
    (r"^The Admiralty Yards: The Flagship$", ["ent_exit_ship_hatch"]),
    (r"^The Sundered Bastion: The Keep$", ["ent_exit_keep_gate"]),      # the March (17 Dec 2026)
    (r"^The Sundered Bastion: The Footings$", ["ent_exit_stone_stairs"]),
    (r"^Thunder Axe Fortress$", ["ent_exit_keep_gate"]),                 # Desolace North (20 Dec 2026)
    (r"^Dire Maul: The Gordok Commons$", ["ent_exit_ogre_hall"]),         # Dire Maul (21 Dec 2026)
    (r"^Dire Maul: The Warpwood Quarter$", ["ent_exit_root_hollow"]),
    (r"^Dire Maul", ["ent_exit_stone_stairs"]),
    (r"^The Barrow Dens$|^The Empty Glade$", ["ent_exit_fern_cavern"]),   # Moonglade (23 Dec 2026)
    (r"^The Drowned Moon(: The Full)?$", ["ent_exit_stone_stairs"]),
    (r"^The Hour That Stuck", ["ent_exit_ship_hatch"]),                 # the Unwound Hours (24 Dec 2026)
    (r"^The Makers' Yard$", ["ent_exit_slot_canyon"]),
    (r"^The Festival House$|^The Ninth Generation$", ["ent_exit_keep_gate"]),
    (r"^The Old Drag", ["ent_exit_stone_stairs"]),
    (r"^Tin Tamat$", ["ent_exit_stone_stairs"]),                        # Silithus (22 Dec 2026)
    (r"^The Hive's Throat(: The Hundred Mouths)?$", ["ent_exit_slot_canyon"]),
    (r"^The Hall of Sorting$", ["ent_exit_dwarven_vault"]),              # Un'Goro (21 Dec 2026)
    (r"^The Plume's Throat$|^The Glass Pipes$", ["ent_exit_lava_fissure"]),
    (r"^The Dripping Seep$|^The Steaming Hollow$", ["ent_exit_fern_cavern"]),
    (r"^Maraudon", ["ent_exit_crystal"]),                                # Maraudon, the mouth and every wing
    (r"^The Hollow Below: The Ancient Burial Grounds$", ["ent_exit_crypt_stairs"]),   # the Hollow Below (20 Dec 2026)
    (r"^The Hollow Below: The Hidden Depths$", ["ent_exit_crystal"]),
    (r"^The Hollow Below: The Forgotten Sanctuary$", ["ent_exit_stone_stairs"]),
    (r"Golem Vault|Storm-Well|^The Keel$", ["ent_exit_kharad_stair"]),
    (r"Ascendant Spire|Hanging Deep", ["ent_exit_ae_stair_up"]),
    (r"Gravity Foundry", ["ent_exit_foundry"]),
    (r"Hollow Engine", ["ent_exit_engine_hatch"]),
    (r"Hearthdeep", ["ent_exit_forge_flue"]),
    (r"Wellspring|Wellstone Cistern", ["ent_exit_wellstone"]),
    (r"Crypt|Barrow|Shadowpine Altar", ["ent_exit_crypt_stairs", "ent_exit_crypt_stairs_b"]),
    (r"Night Web|Widow|Broodspiral", ["ent_exit_spider_web", "ent_exit_spider_web_b"]),
    (r"Zalazane|Drowned Shrine|Gurbashi|Gurubashi|Sunken Temple", ["ent_exit_troll_temple_b", "ent_exit_troll_temple"]),
    (r"Ragefire|Emberdeep|Burning Blade", ["ent_exit_lava_fissure_b", "ent_exit_lava_fissure"]),
    (r"Boulderfist|Boulder'gor", ["ent_exit_ogre_hall_b", "ent_exit_ogre_hall"]),
    (r"Drywhisker", ["ent_exit_kobold_tunnel_b", "ent_exit_kobold_tunnel"]),
    (r"Khaz Varun|Dun Garok", ["ent_exit_dwarven_vault_b", "ent_exit_dwarven_vault"]),
    (r"Stromgarde|Durnholde|Shadowfang|Wrackline", ["ent_exit_keep_gate_b", "ent_exit_keep_gate"]),
    (r"Ambermill", ["ent_exit_tower_door_b", "ent_exit_tower_door"]),
    (r"Moonwell|Grom's Rest|Rotvine|Veilfall", ["ent_exit_root_hollow_b", "ent_exit_root_hollow"]),
    (r"Plague|Scourge", ["ent_exit_sewer_grate_b", "ent_exit_sewer_grate"]),
    (r"Undercrust|Drowning Floor", ["ent_exit_salt_shaft_b", "ent_exit_salt_shaft"]),
    (r"Razorfen", ["ent_exit_bramble_b", "ent_exit_bramble"]),
    (r"Tidewrack|Lashings", ["ent_exit_wreck_hull_b", "ent_exit_wreck_hull"]),
    (r"Drownbell", ["ent_exit_bell_window_b", "ent_exit_bell_window"]),
    (r"Skull Rock|Thunder Ridge|Dustwind|Drygulch", ["ent_exit_slot_canyon_b", "ent_exit_slot_canyon"]),
    (r"Wailing|Serena", ["ent_exit_fern_cavern_b", "ent_exit_fern_cavern"]),
    (r"Blackfathom|Sunken Grotto", ["ent_exit_coral_arch_b", "ent_exit_coral_arch"]),
    (r"Weeping Ice|Frostward", ["ent_exit_ice_tunnel"]),
    (r"Hollow Geode|Deep Bloom|Cistern|Shardlight|Severed Vein", ["ent_exit_crystal"]),
    (r"Mine|Mother Vein|Lode", ["ent_exit_mine_adit"]),
    (r"Raider's Hold|Galleon's Hold|Captain's Cabin", ["ent_exit_ship_hatch"]),
    (r"Bloodsail Raider|Weather Deck", ["ent_exit_gangplank"]),
    (r"Rocky Pass", ["ent_exit_cave_daylight"]),
    (r"", ["ent_exit_cave_daylight", "ent_exit_stone_stairs"]),
]

#: THE WAY IN, by which dungeon it leads to.
INTO = [
    # Caelora (sheet CG1)
    (r"^The Seedvault$", ["ent_flagstone_trapdoor"]),              # the Tilting Fields (14 Dec 2026)
    (r"^Slip Hollow$", ["ent_door_crystal_rift"]),
    (r"^The Anchor Pit$", ["ent_sinkhole_stairs"]),
    (r"^The Spore Gallery$", ["ent_exit_root_hollow"]),            # the Rootdark (15 Dec 2026)
    (r"^The Chain Socket$", ["ent_dwarven_vault"]),
    (r"^The Wardens' Deep$", ["ent_door_stairs_down"]),
    (r"^The Sleeping Tomb$", ["ent_door_kharad_vault"]),           # the Stonefallen (15 Dec 2026)
    (r"^The Rime Cellars$", ["ent_flagstone_trapdoor"]),
    (r"^The Snapped Chain$", ["ent_door_ice_steps"]),
    (r"^Vorgrun Hall: The Upper Hall$", ["ent_gate_kharad"]),
    (r"^Vorgrun Hall: The Frozen Deep$", ["ent_door_ice_steps_b"]),
    (r"^Strikeglass Hollow$", ["ent_door_crystal_rift"]),           # the Stormbelt (15 Dec 2026)
    (r"^The Flooded Adit$", ["ent_collapsed_mine"]),
    (r"^The Thunderwell$", ["ent_door_bronze_pipe"]),
    (r"^The Sallyports$", ["ent_door_stairs_down"]),               # the Veyrward March (15 Dec 2026)
    (r"^The Bastion Undercroft$", ["ent_door_stairs_down_b"]),
    (r"^The Hollow Nest$", ["ent_door_crystal_rift_b"]),
    (r"^The Hollow Bole$", ["ent_hollow_tree"]),                    # the Drydock Reach (16 Dec 2026)
    (r"^The Ballast Hold$", ["ent_shipwreck_hull"]),
    (r"^The Slag Run$", ["ent_door_foundry"]),
    (r"^The Admiralty Yards: The Slipways$", ["ent_dock_slipway"]),
    (r"^The Lapidary$", ["ent_collapsed_mine"]),
    (r"^The Founders' Deep$", ["ent_sunken_crypt_stairs"]),
    (r"^The Eighth Ring$", ["ent_dock_ae_skiff_platform"]),         # the hoist line off the stub's tip
    (r"^The Oubliette$", ["ent_door_ae_stair_down"]),               # the houses' stair beside the Council Hall
    (r"^The Spire's Root$", ["ent_door_crystal_rift"]),             # the rift into the palace's foundations
    (r"^The Admiralty Yards: The Flagship$", ["ent_door_ship_hatch_down"]),
    (r"^The Sundered Bastion: The Keep$", ["ent_castle_portcullis"]),   # the keep's gate on the Fallen Bastion
    (r"^The Sundered Bastion: The Footings$", ["ent_door_stairs_down"]),  # the stair down to the footings
    (r"Golem Vault|Storm-Well", ["ent_door_kharad_vault"]),
    (r"^The Keel$|Ascendant Spire|Hanging Deep", ["ent_door_ae_stair_down"]),
    (r"Gravity Foundry", ["ent_door_foundry"]),
    (r"Hollow Engine", ["ent_door_engine_hatch"]),
    (r"Hearthdeep", ["ent_door_forge_flue"]),
    (r"Wellspring|Wellstone Cistern", ["ent_door_wellstone"]),
    (r"Boulderfist|Boulder'gor", ["ent_ogre_mound"]),
    (r"Drywhisker", ["ent_kobold_dig"]),
    (r"Tidewrack|Lashings", ["ent_shipwreck_hull"]),
    (r"Khaz Varun|Dun Garok", ["ent_dwarven_vault"]),
    (r"Undercrust|Drowning Floor", ["ent_salt_sinkhole"]),
    (r"Drownbell", ["ent_sunken_belltower"]),
    (r"Drowned Barrow", ["ent_burial_barrow"]),
    (r"Wrackline|Durnholde|Stromgarde", ["ent_castle_portcullis"]),
    (r"Frostward", ["ent_door_ice_steps"]),
    (r"Weeping Ice", ["ent_door_ice_steps_b"]),
    (r"Hollow Geode|Shardlight|Severed Vein", ["ent_door_crystal_rift"]),
    (r"Deep Bloom", ["ent_door_crystal_rift_b"]),
    (r"Mother Vein", ["ent_door_bronze_pipe"]),
    (r"Cistern", ["ent_door_bronze_pipe_b"]),
    (r"Mine|Lode", ["ent_collapsed_mine"]),
    (r"Rocky Pass", ["ent_cliff_road_tunnel"]),
    (r"Captain's Cabin", ["ent_door_ship_cabin", "ent_door_ship_cabin_b"]),
    (r"Hold$", ["ent_door_ship_hatch_down", "ent_door_ship_hatch_down_b"]),
    (r"Bloodsail Raider|Weather Deck", ["ent_exit_gangplank"]),
    (r"", ["ent_door_stairs_down", "ent_door_stairs_down_b"]),
]

#: A TOWN'S OWN GATE - used on the road into it and on the road out of it.
TOWN = [
    # Caelora: one people's towns, each with its own touch (sheet CG1)
    (r"Halcyon Rest", ["ent_town_halcyon_gate"]),
    (r"Lumen Reach", ["ent_town_ae_ceremonial_gate"]),
    (r"Anchorhold", ["ent_town_ae_ceremonial_gate"]),
    (r"^Wardenrise$", ["ent_town_ae_ceremonial_gate"]),            # the March's fortress (15 Dec 2026)
    (r"^Ribhold$", ["ent_town_whalerib_gate"]),                    # the Reach's town, inside a hull's ribs (16 Dec 2026)
    (r"Keelstone", ["ent_town_keelstone_gate"]),
    (r"Dawnspear", ["ent_town_dawnspear_gate"]),
    (r"Lastlight", ["ent_town_lastlight_gate"]),
    (r"Lenswatch", ["ent_town_lenswatch_gate"]),
    (r"Aurelion", ["ent_town_ae_ceremonial_gate"]),
    # the World Tree's troll villages and camps
    (r"Mossroof|Heartwatch|Highrest|Spearhold", ["ent_town_troll_gate"]),
    (r"Taurajo|Freewind", ["ent_town_tauren_totems"]),
    (r"Astranaar", ["ent_town_nightelf_bridge"]),
    (r"Zoram", ["ent_moonlit_arch"]),
    (r"Tarren Mill", ["ent_town_forsaken_gate"]),
    (r"Sepulcher|Deathknell|Brill", ["ent_gate_lychgate"]),     # stone and iron, like the town
    (r"Echo Isles", ["ent_town_troll_gate"]),
    (r"Saltwheel", ["ent_town_wheel_arch"]),
    (r"Onyxhollow", ["ent_town_dark_iron_gate"]),               # the Dark Iron gatehouse, both sides
    (r"Kael's Bastion|Dawnrest", ["ent_town_highelf_gate"]),
    (r"Glittervein", ["ent_town_headframe_gate"]),
    (r"Cinderwharf", ["ent_town_charred_gate"]),
    (r"Saltspur", ["ent_town_whalerib_gate"]),
    (r"Booty Bay|Anchorage", ["ent_town_pirate_gate"]),
    (r"Steamwheedle|Ratchet", ["ent_gate_goblin_port"]),
    (r"Crossroads|Razor Hill|Splintertree|Hammerfall|Grom'gol", ["ent_orc_palisade_gate"]),
    (r"Orgrimmar", ["entrance_orgrimmar_gate"]),
]

#: A ROAD between two open zones, by the country it runs through. Several looks per region so
#: a zone with four roads out does not have the same arch four times.
REGION = [
    # Caelora (sheet CG1): the Ascendancy's bronze round the Bastions, the dead grey round the Firmament, white marble
    # everywhere else
    (r"Ascendant Bastions|Dawnspear", ["ent_gate_ascendancy", "ent_gate_ae_marble_arch_b"]),
    (r"Fading Firmament|Lastlight", ["ent_gate_firmament"]),
    (r"Celestial Expanse|Halcyon", ["ent_gate_ae_marble_arch", "ent_gate_kharad", "ent_gate_ae_crystal_pylons"]),
    (r"White Expanse|Lumen Reach|Shattered Reaches|Anchorhold|Gilded Canopy|Loftwood|Lenswold|Lowstair|Coffer Ring|Shardcut|Low Hoist|Crownlands|Ardenhall", ["ent_gate_ae_marble_arch", "ent_gate_ae_crystal_pylons"]),
    (r"Sunward Crown|Lenswatch|Anchorfields|Keelstone|Aurelion",
     ["ent_gate_ae_marble_arch", "ent_gate_ae_crystal_pylons", "ent_gate_ae_marble_arch_b"]),
    (r"Barrens|Durotar|Valley of Trials|Crossroads|Razor Hill|Taurajo",
     ["ent_gate_kodo_tusks", "ent_gate_tusk_banners"]),
    (r"Tirisfal|Silverpine|Fenris|Deathknell|Sepulcher|Undercity|Brill",
     ["ent_gate_lychgate", "ent_gate_stone_pillars"]),
    (r"Hillsbrad|Tarren", ["ent_gate_tollgate", "ent_gate_logs"]),
    (r"Arathi|Hammerfall", ["ent_gate_standing_stones", "ent_gate_wall_breach"]),
    (r"Tanaris|Abyssal|Steamwheedle", ["ent_gate_sand_pylons", "ent_gate_sandstone"]),
    (r"Shimmering|Saltwheel", ["ent_gate_sandstone", "ent_town_wheel_arch"]),
    (r"Thousand Needles|Freewind", ["ent_gate_rope_bridge", "ent_gate_tusk_banners"]),
    (r"Aspen|Rocky Pass", ["ent_gate_snow_logs", "ent_gate_snowpine", "ent_gate_pass_cairns"]),
    (r"Tempest|Ashen Reach|Saltspur|Cinderwharf", ["ent_gate_basalt_storm", "ent_town_whalerib_gate"]),
    (r"Stranglethorn|Grom'gol|Booty Bay|Echo Isles", ["ent_gate_bamboo", "ent_town_troll_gate"]),
    (r"Ashenvale|Astranaar|Zoram|Splintertree", ["ent_moonlit_arch", "ent_elven_ruin_arch"]),
    (r"Underdark|Kael", ["ent_gate_crystal_arch"]),
    (r"Glittervein", ["ent_town_headframe_gate"]),
    (r"", ["ent_gate_logs", "ent_gate_stone_pillars"]),
]

#: A BOAT LANDING, by whose water it is.
DOCK = [
    (r"Ascendant Bastions|Dawnspear", ["ent_dock_ascendancy"]),
    (r"Fading Firmament|Lastlight", ["ent_dock_firmament"]),
    (r"Sunward Crown|Lenswatch|Celestial Expanse|Halcyon|Anchorfields|Keelstone|Aurelion",
     ["ent_dock_ae_landing", "ent_dock_ae_skiff_platform"]),
    (r"Echo Isles|Stranglethorn|Grom'gol", ["ent_dock_troll"]),
    (r"Booty Bay|Ratchet|Steamwheedle|Saltwheel", ["ent_dock_goblin"]),
    (r"Silverpine|Fenris|Tirisfal", ["ent_dock_forsaken"]),
    (r"Ashenvale|Zoram", ["ent_dock_nightelf"]),
    (r"Tempest|Saltspur|Arathi|Ashen|Cinderwharf", ["ent_dock_slipway"]),
    (r"", ["ent_dock_pier"]),
]

#: A ROAD LEAVING EAST OR WEST (Kyle, 14 Nov: side gates). Every gate above faces the camera, which
#: only reads right on a road leaving north or south. An image model draws a gate face-on whatever
#: it's asked, so these are single gateposts instead: post A stands on the north side of the road
#: and post B on the south side, and from above that is a gate across an east-west road. Keyed by
#: the face-on look the link would otherwise get, so the country decides the style as before.
SIDE = {
    "ent_gate_ae_marble_arch": "ae_marble", "ent_gate_ae_marble_arch_b": "ae_marble", "ent_gate_ae_crystal_pylons": "ae_marble",
    "ent_gate_kharad": "ae_marble", "ent_gate_ascendancy": "ascendancy", "ent_gate_firmament": "firmament",
    "ent_town_halcyon_gate": "ae_marble", "ent_town_keelstone_gate": "ae_marble", "ent_town_lenswatch_gate": "ae_marble",
    "ent_town_ae_ceremonial_gate": "ae_marble", "ent_town_dawnspear_gate": "ascendancy",
    "ent_town_lastlight_gate": "firmament",
    "ent_gate_standing_stones": "standing_stones", "ent_gate_wall_breach": "wall_breach",
    "ent_gate_lychgate": "lychgate", "ent_gate_stone_pillars": "stone_pillars",
    "ent_moonlit_arch": "moonlit", "ent_elven_ruin_arch": "moonlit",
    "ent_gate_kodo_tusks": "kodo_tusks", "ent_gate_tusk_banners": "kodo_tusks",
    "ent_orc_palisade_gate": "kodo_tusks", "ent_town_troll_gate": "kodo_tusks",
    "ent_gate_goblin_port": "goblin_port", "ent_town_whalerib_gate": "whalerib",
    "ent_gate_sand_pylons": "sand_pylons", "ent_gate_sandstone": "sand_pylons",
    "ent_gate_tollgate": "tollgate", "ent_gate_logs": "logs",
    "ent_town_charred_gate": "charred", "ent_gate_bamboo": "bamboo",
    "ent_gate_mulgore_waystone": "mulgore_waystone",
}

#: THE LINE round Eclipsed Taurajo (docs/mulgore_brief.md; sheet MW1): every road into or out of it is the eclipse's
#: edge, and gets the bloodied waystones whatever the town tables say ("Taurajo" would otherwise give Camp T's totems).
LINE = (r"^Eclipsed Taurajo$", "ent_gate_mulgore_waystone")
SIZES_POST = [(2, 4), (2, 3)]

#: Caelora's skiff links: the two ends are landings (DOCK), not a road gate.
SKIFFS = {frozenset(("Lenswatch", "The Celestial Expanse")), frozenset(("Aurelion", "The Ascendant Bastions"))}
#: THE SEA (claude/underwater_zone_brief.md). The swims between the sea's zones were left bare at first ("a dive isn't
#: a door"); Kyle, 14 Dec 2026: "Same with sea zone, we need this", and sheet SE1 (docs/sea_entrance_art_prompt.md)
#: gives each zone's water its own way through (SEA_PAIRS below, folded into PAIRS). Nothing is left unframed.
UNFRAMED = set()


def side_posts(look):
    """(post A, post B) sprite names for an east/west road that would otherwise get `look`, or
    None. A style drawn only once (bamboo, logs) stands the same post on both sides."""
    style = SIDE.get(look)
    if not style:
        return None
    a, b = f"ent_side_{style}_a", f"ent_side_{style}_b"
    if not os.path.exists(f"{ART}{a}.png"):
        return None
    return a, (b if os.path.exists(f"{ART}{b}.png") else a)


def leaves_sideways(tilemap, tiles):
    """True for a road that crosses the door east-west: the door sits near the map's east or west
    edge and its tiles run up and down it, or (a door out in the middle of a map) the ground is
    open to the east and west of it and closed to the north and south."""
    xs, ys = {x for x, _ in tiles}, {y for _, y in tiles}
    if len(xs) > len(ys):
        return False
    if max(xs) <= 5 or min(xs) >= tilemap.width - 6:
        return True

    def run(x, y, dx, dy):
        n = 0
        while n < 4:
            x, y = x + dx, y + dy
            if not (0 <= x < tilemap.width and 0 <= y < tilemap.height) or \
                    not tilemap.is_walkable(x, y) or tilemap.collision_layer[y][x]:
                break
            n += 1
        return n
    x, y = sorted(tiles)[len(tiles) // 2]
    across = min(run(x, min(ys), 0, -1), run(x, max(ys), 0, 1))
    along = min(run(min(xs), y, -1, 0), run(max(xs), y, 1, 0))
    return along >= 3 and across <= 1


#: Footprints tried, biggest first: (width, height) in tiles. The art is about 220px and a tile
#: is 32, so 7x6 is the art at its native size; the smaller ones are for tight corners.
SIZES_OPEN = [(7, 6), (5, 5), (3, 3)]
SIZES_CAVE = [(5, 5), (3, 3)]

#: A prop this small (in tiles) standing where a frame goes is scatter - a bush, a rock, a
#: stalagmite - and gives way. Anything bigger is a building or a set piece and the frame
#: shrinks or goes on top instead.
SCATTER_AREA = 16


def _first(table, name):
    for pattern, looks in table:
        if re.search(pattern, name):
            return looks
    return table[-1][1]


#: ONE LINK, ONE LOOK: a link whose frame depends on both ends, where the by-map tables can't tell (a raid whose maps
#: change what they are on the way down). (src, dest) -> sprite. First in choose().
#: the sea's ways through (sheet SE1)
SEA_PAIRS = {
    # the two boats off Feathermoon's pier, and their far ends (21 Dec 2026)
    ("Feathermoon Stronghold", "The Forgotten Coast"): "ent_dock_nightelf",
    ("The Forgotten Coast", "Feathermoon Stronghold"): "ent_dock_nightelf",
    ("Feathermoon Stronghold", "Shadowprey Village"): "ent_dock_troll",
    ("Shadowprey Village", "Feathermoon Stronghold"): "ent_dock_troll",
    ("Pearlwatch", "The Pearl Lagoon"): "ent_sea_dive_platform",
    ("The Pearl Lagoon", "Pearlwatch"): "ent_sea_anchor_line",
    ("The Pearl Lagoon", "The Outer Reef"): "ent_sea_lagoon_mouth",
    ("The Outer Reef", "The Pearl Lagoon"): "ent_sea_reef_gap",
    ("The Outer Reef", "The Sunlit Canopy"): "ent_sea_drop_off",
    ("The Sunlit Canopy", "The Outer Reef"): "ent_sea_canopy_arch",
    ("The Sunlit Canopy", "Bellmoor"): "ent_sea_bell_post",
    ("The Sunlit Canopy", "The Kelp Halls"): "ent_sea_kelp_tunnel",
    ("The Kelp Halls", "The Sunlit Canopy"): "ent_sea_kelp_hall_door",
    ("The Kelp Halls", "The Holdfasts"): "ent_sea_holdfast_way",
    ("The Holdfasts", "The Kelp Halls"): "ent_sea_holdfast_arch",
    ("The Holdfasts", "The Reef Wall"): "ent_sea_cliff_foot",
    ("The Reef Wall", "The Holdfasts"): "ent_sea_ledge_crack",
    ("The Reef Wall", "The Coral Gardens"): "ent_sea_coral_window",
    ("The Reef Wall", "The Brine Marches"): "ent_sea_brine_crevice",
    ("The Brine Marches", "The Reef Wall"): "ent_sea_brine_gate",
    ("The Coral Gardens", "The Reef Wall"): "ent_sea_pillar_corals",
    ("The Coral Gardens", "Tidelight"): "ent_sea_lantern_coral",
    ("The Coral Gardens", "The Glow Plains"): "ent_sea_dimming_gate",
    ("The Glow Plains", "The Coral Gardens"): "ent_sea_glow_ring",
    ("The Glow Plains", "Lastglow"): "ent_sea_vigil_marker",
    ("The Glow Plains", "The Lantern Trench"): "ent_sea_trench_edge",
    ("Lastglow", "The Glow Plains"): "ent_sea_lastglow_gate",
}
PAIRS = {
    # Thunvald: the skiff home off the end of the giants' pier, and the pass out of the grass (27 Dec 2026)
    ("Skarhavn", "Aurelion"): "ent_dock_pier",
    ("Vidmark", "Skarhavn"): "ent_gate_kharad",
    # the Aetherian skyship berth on the Undercity's zeppelin tower: a gangway, not Aurelion's ceremonial gate
    ("Undercity Zeppelin Tower", "Aurelion"): "ent_dock_ae_gangway",
    # Himmelhval (tools/handbuilt_himmelhval.py)
    ("Himmelhval", "Hjarteslag"): "ent_hv_ladder",
    ("Himmelhval", "Himmelhval: The Cutting Floor"): "ent_exit_ship_hatch",
    ("Himmelhval: The Cutting Floor", "Himmelhval"): "ent_exit_mine_adit",
    ("Himmelhval: The Cutting Floor", "Himmelhval: The Red Halls"): "ent_hv_wound",
    ("Himmelhval: The Red Halls", "Himmelhval: The Cutting Floor"): "ent_hv_wound",
    ("Himmelhval: The Red Halls", "Himmelhval: The Heart"): "ent_hv_pearl",
    ("Himmelhval: The Heart", "Himmelhval: The Red Halls"): "ent_hv_pearl",
    # the Eighteen Thrones (tools/handbuilt_eighteen_thrones.py)
    ("Kongsfall", "The Eighteen Thrones"): "ent_et_kings_doors",
    ("The Eighteen Thrones", "Kongsfall"): "ent_et_kings_doors",
    ("The Eighteen Thrones", "The Eighteen Thrones: The Low Thrones"): "ent_sea_lastglow_gate",
    ("The Eighteen Thrones: The Low Thrones", "The Eighteen Thrones"): "ent_sea_lastglow_gate",
    ("The Eighteen Thrones", "The Eighteen Thrones: The High Thrones"): "ent_gate_ae_marble_arch",
    ("The Eighteen Thrones: The High Thrones", "The Eighteen Thrones"): "ent_gate_ae_marble_arch",
    ("The Eighteen Thrones", "The Eighteen Thrones: The Lit Thrones"): "ent_town_ae_ceremonial_gate",
    ("The Eighteen Thrones: The Lit Thrones", "The Eighteen Thrones"): "ent_town_ae_ceremonial_gate",
    ("The Eighteen Thrones", "The Eighteen Thrones: The Last Throne"): "ent_gate_firmament",
    ("The Eighteen Thrones: The Last Throne", "The Eighteen Thrones"): "ent_gate_firmament",
    # Longfall (tools/handbuilt_longfall.py)
    ("The Lantern Trench", "Longfall"): "ent_lf_rope",
    ("Longfall", "The Lantern Trench"): "ent_lf_rope",
    ("Longfall", "Longfall: The Ship on Her Side"): "ent_exit_wreck_hull",
    ("Longfall: The Ship on Her Side", "Longfall"): "ent_exit_wreck_hull_b",
    # the Three Nights (tools/handbuilt_three_nights.py): it's a crack every time
    ("The Three Nights", "The Long Lodge"): "ent_tn_three_cracks",
    ("The Three Nights", "The Three Nights: No Lamps Lit"): "ent_cv_crack_violet",
    ("The Three Nights: No Lamps Lit", "The Three Nights"): "ent_cv_crack_gold",
    ("The Three Nights: No Lamps Lit", "The Three Nights: The Last of the Ground"): "ent_cv_crack_red",
    ("The Three Nights: The Last of the Ground", "The Three Nights: No Lamps Lit"): "ent_cv_crack_violet",
    # the Fallen Bluff (tools/handbuilt_fallen_bluff.py): rope bridges off the Landing, tauren totems at the stair
    ("The Fallen Bluff Approach", "The Fallen Bluff"): "ent_gate_mulgore_eclipse",
    ("The Fallen Bluff", "The Fallen Bluff Approach"): "ent_gate_kodo_tusks",
    ("The Fallen Bluff", "The Fallen Bluff: The Hunter Rise"): "ent_gate_rope_bridge",
    ("The Fallen Bluff", "The Fallen Bluff: The Spirit Rise"): "ent_gate_rope_bridge",
    ("The Fallen Bluff", "The Fallen Bluff: The Elder Rise"): "ent_gate_rope_bridge",
    ("The Fallen Bluff: The Hunter Rise", "The Fallen Bluff"): "ent_gate_rope_bridge",
    ("The Fallen Bluff: The Spirit Rise", "The Fallen Bluff"): "ent_gate_rope_bridge",
    ("The Fallen Bluff: The Elder Rise", "The Fallen Bluff"): "ent_gate_rope_bridge",
    ("The Fallen Bluff", "The Fallen Bluff: The High Rise"): "ent_town_tauren_totems",
    ("The Fallen Bluff: The High Rise", "The Fallen Bluff"): "ent_town_tauren_totems",
    ("The Fallen Bluff: The High Rise", "The Fallen Bluff: The Black Sun"): "ent_gate_mulgore_eclipse",
    ("The Fallen Bluff: The Black Sun", "The Fallen Bluff: The High Rise"): "ent_gate_kodo_tusks",
    # the Underforge (tools/handbuilt_underforge.py): Kharad stone on the way in and up to the Watch, the sky smiths'
    # foundry doors east, their vault door south, and the stair back up to the seal
    ("The Sunward Crown", "The Underforge of the First House"): "ent_door_kharad_vault",
    ("The Underforge of the First House", "The Sunward Crown"): "ent_exit_kharad_stair",
    ("The Underforge of the First House", "The Underforge: The Thanes' Watch"): "ent_gate_kharad",
    ("The Underforge: The Thanes' Watch", "The Underforge of the First House"): "ent_exit_kharad_stair",
    ("The Underforge of the First House", "The Underforge: The Foundry"): "ent_door_foundry",
    ("The Underforge: The Foundry", "The Underforge of the First House"): "ent_exit_foundry",
    ("The Underforge of the First House", "The Underforge: The Storm Heart"): "ent_dwarven_vault",
    ("The Underforge: The Storm Heart", "The Underforge of the First House"): "ent_exit_dwarven_vault",
    ("The Underforge: The Storm Heart", "The Sunward Crown"): "ent_exit_kharad_stair",
    # the Sunless Call (tools/handbuilt_sunless_call.py): a gangplank onto the boat and off it, naga stone on the
    # way down into their temple, coral on the way back up, and his dark rock round the Hush
    ("The Ashen Reach", "The Sunless Call"): "ent_exit_gangplank",
    ("The Sunless Call", "The Ashen Reach"): "ent_exit_gangplank",
    ("The Sunless Call", "The Sunless Call: The Rim"): "ent_exit_gangplank",
    ("The Sunless Call: The Rim", "The Sunless Call"): "ent_exit_gangplank",
    ("The Sunless Call: The Rim", "The Sunless Call: The Descent"): "ent_naga_temple_door",
    ("The Sunless Call: The Descent", "The Sunless Call: The Rim"): "ent_exit_coral_arch",
    ("The Sunless Call: The Descent", "The Sunless Call: The Floor"): "ent_naga_temple_door",
    ("The Sunless Call: The Floor", "The Sunless Call: The Descent"): "ent_exit_coral_arch_b",
    ("The Sunless Call: The Floor", "The Sunless Call: The Hush"): "ent_sea_cave",
    ("The Sunless Call: The Hush", "The Sunless Call: The Floor"): "ent_sea_cave",
    ("The Sunless Call: The Hush", "The Ashen Reach"): "ent_sea_cave",
}
PAIRS.update(SEA_PAIRS)


def choose(src, dest, src_cave, dest_cave, boat, src_town, dest_town, src_region, turn=0,
           going_up=False):
    """The sprite (no folder, no extension) for the link src -> dest.

    going_up: a link between two dungeon maps that leads back TOWARD the surface (hold to
    deck). It is a way out and is drawn as one, not as a door leading deeper.
    """
    if (src, dest) in PAIRS:
        return PAIRS[(src, dest)]
    if not (src_cave or dest_cave or boat) and any(re.search(LINE[0], z) for z in (src, dest)):
        return LINE[1]
    if src_cave and (not dest_cave or going_up):
        looks = _first(OUT_OF, src)
    elif dest_cave:
        looks = _first(INTO, dest)
    elif boat or "The Crossing" in (src, dest) or frozenset((src, dest)) in SKIFFS:
        looks = _first(DOCK, f"{src} {src_region}")
    elif dest_town and any(re.search(p, dest) for p, _l in TOWN):
        looks = _first(TOWN, dest)
    elif src_town and any(re.search(p, src) for p, _l in TOWN):
        looks = _first(TOWN, src)
    else:
        looks = _first(REGION, f"{src} {src_region}")
    return looks[turn % len(looks)]


def _rect_hits(ax, ay, w, h, lm):
    return not (ax + w <= lm["anchor_x"] or lm["anchor_x"] + lm["width_tiles"] <= ax
                or ay + h <= lm["anchor_y"] or lm["anchor_y"] + lm["height_tiles"] <= ay)


def _rooted_in(lm, ax, ay, w, h):
    """True if the prop's FOOT - the bottom-centre tile it grows or stands from - is inside the
    frame. A tree rooted three tiles away whose canopy reaches over is not in the way."""
    fx = lm["anchor_x"] + lm["width_tiles"] // 2
    fy = lm["anchor_y"] + lm["height_tiles"] - 1
    return ax <= fx < ax + w and ay <= fy < ay + h


def _gives_way(lm, ax, ay, w, h):
    """A prop the frame may replace: scatter of any kind, or a tree/rock of any size that is
    rooted where the gate goes. Never a building."""
    if "assets/buildings" in str(lm["sprite_key"]):
        return False
    if lm["width_tiles"] * lm["height_tiles"] <= SCATTER_AREA:
        return True
    return _rooted_in(lm, ax, ay, w, h) and "/props/" in str(lm["sprite_key"])


def _is_a_gate(sprite_key):
    """Entrance art, or anything a zone's own builder placed AS a gate. A hand-built town
    names its gate for what it is (br_kodo_tusk_gate, palisade_gatehouse, stv_liana_arch)
    rather than with the ent_ prefix, and this pass then stood a second gate on top of it -
    Camp Taurajo's north road had a tusk gate with a totem gate drawn through it."""
    name = os.path.basename(str(sprite_key)).lower()
    return is_entrance_art(sprite_key) or any(word in name for word in ("_gate", "gatehouse", "_arch"))


def _framed(tilemap, tiles):
    for lm in getattr(tilemap, "landmarks", []) or []:
        if not _is_a_gate(lm["sprite_key"]):
            continue
        for (x, y) in tiles:
            if (lm["anchor_x"] - 1 <= x <= lm["anchor_x"] + lm["width_tiles"]
                    and lm["anchor_y"] - 1 <= y <= lm["anchor_y"] + lm["height_tiles"]):
                return True
    return False


def _place(tilemap, tiles, others, sprite, sizes, partner=None):
    """Stand `sprite` over the middle tile of `tiles`. Returns the landmark dict or None.
    `partner`: the other post of the same pair, which this one may touch."""
    tiles = sorted(tiles)
    x, y = tiles[len(tiles) // 2]
    landmarks = tilemap.landmarks
    chosen = None
    for (w, h) in sizes:
        ax = min(max(0, x - w // 2), max(0, tilemap.width - w))
        ay = min(max(0, y - (h - 1)), max(0, tilemap.height - h))
        if any(ax <= ox < ax + w and ay <= oy < ay + h for (ox, oy) in others):
            continue                                   # would sit on somebody else's door
        probe = {"sprite_key": f"{ART}{sprite}.png", "anchor_x": ax, "anchor_y": ay,
                 "width_tiles": w, "height_tiles": h}
        if any(tilemap.interaction_layer[ty][tx] == "npc" and covered(probe, tx, ty) > 0.5
               for ty in range(max(0, ay), min(tilemap.height, ay + h))
               for tx in range(max(0, ax), min(tilemap.width, ax + w))):
            continue                                   # the art would be drawn over somebody
        hits = [lm for lm in landmarks if _rect_hits(ax, ay, w, h, lm) and lm is not partner]
        if any(is_entrance_art(lm["sprite_key"]) for lm in hits):
            continue                                   # would overlap another frame
        big = [lm for lm in hits if not _gives_way(lm, ax, ay, w, h)]
        rooted = [lm for lm in big if _rooted_in(lm, ax, ay, w, h)]
        if rooted and (w, h) != sizes[-1]:
            continue                                   # a building stands here: try smaller
        chosen = (ax, ay, w, h, [lm for lm in hits if lm not in big])
        break
    if chosen is None:
        return None
    ax, ay, w, h, scatter = chosen
    for lm in scatter:                                 # bushes and rocks give way
        landmarks.remove(lm)
        for ty in range(lm["anchor_y"], lm["anchor_y"] + lm["height_tiles"]):
            for tx in range(lm["anchor_x"], lm["anchor_x"] + lm["width_tiles"]):
                if not (0 <= tx < tilemap.width and 0 <= ty < tilemap.height):
                    continue
                if tilemap.collision_layer[ty][tx] == "landmark" and not any(
                        _rect_hits(tx, ty, 1, 1, k) for k in landmarks):
                    tilemap.collision_layer[ty][tx] = None
    tilemap.add_landmark(f"{ART}{sprite}.png", ax, ay, w, h, solid=False)
    landmarks[-1]["exit_frame"] = True
    # Inside a dungeon the art is a piece of the room - its timber should be the room's
    # timber. Out of doors a gate is its own object and keeps its own colours.
    landmarks[-1]["match_ground"] = bool(getattr(tilemap, "is_cave", False))
    return landmarks[-1]


ROAD_IDS = ("path", "road", "cobble", "bridge")


def _road_band(tilemap, x, top, bot):
    """The rows the road itself covers where it meets the door, so the posts stand at its edges
    rather than on it: the widest run of road tiles through the door's rows, in the door's column
    and the two either side. Falls back to the door's own rows."""
    def is_road(xx, yy):
        t = tilemap.base_layer[yy][xx] or ""
        return any(k in t for k in ROAD_IDS)
    best = (top, bot)
    for xx in range(max(0, x - 2), min(tilemap.width, x + 3)):
        if not any(is_road(xx, yy) for yy in range(top, bot + 1)):
            continue
        t, b = top, bot
        while t - 1 >= 0 and is_road(xx, t - 1) and top - t < 5:
            t -= 1
        while b + 1 < tilemap.height and is_road(xx, b + 1) and b - bot < 5:
            b += 1
        if b - t > best[1] - best[0]:
            best = (t, b)
    return best


def _place_posts(tilemap, tiles, others, posts, dest):
    """Post A just north of the road, post B just south, both standing at the road's column.
    Both or neither: half a gate reads as a stray pillar."""
    xs = sorted(x for x, _ in tiles)
    x = xs[len(xs) // 2]
    top, bot = _road_band(tilemap, x, min(y for _, y in tiles), max(y for _, y in tiles))
    if top - 1 < 0 or bot + 1 >= tilemap.height:
        return None
    a = _place(tilemap, [(x, top - 1)], others, posts[0], SIZES_POST)
    if a is None:
        return None
    b = _place(tilemap, [(x, bot + 1)], others, posts[1], SIZES_POST, partner=a)
    if b is None:
        tilemap.landmarks.remove(a)
        return None
    for lm, side in ((a, "a"), (b, "b")):
        lm["exit_post"] = side
        lm["exit_link"] = dest
    return a


def _clusters(tiles, gap=4):
    """Group door tiles that sit within `gap` of each other (a border strip is one exit, not forty)."""
    left, out = sorted(tiles), []
    while left:
        group = [left.pop(0)]
        grew = True
        while grew:
            grew = False
            for t in list(left):
                if any(abs(t[0] - g[0]) <= gap and abs(t[1] - g[1]) <= gap for g in group):
                    group.append(t)
                    left.remove(t)
                    grew = True
        out.append(group)
    return out


def frame_exits(zones, portal_manager, cave_names):
    """Frame every bare exit on every map. `zones` is {name: tilemap}. Returns
    {"placed": n, "skipped": [(src, dest, why), ...]}."""
    placed, skipped = 0, []
    by_src = {}
    from world.secrets import get_secrets
    secrets = get_secrets()
    from world import homebrew_zones, mythic
    dressed = set(mythic.doors()) | {(d[0], *d[1]) for z in homebrew_zones.ZONES.values() for d in z["doors"]}
    for (src, x, y), dest in portal_manager._lookup.items():
        if (src, x, y) in dressed:
            continue        # a mythic wing's door and a homebrew zone's bring their own picture (their install_doors), and that's put on last
        if secrets.is_door(src, x, y):
            continue        # a secret door is a room in the wall: no frame, nothing that says "way out"
        by_src.setdefault(src, {}).setdefault(dest[0], []).append((x, y))
    # Two doors far apart that lead to the same place are two exits, each with its own frame: a dungeon's way in
    # and its fast exit past the last boss both go back to the parent map, and framing them as one group stood a
    # single frame over whichever sorted to the middle, so every dungeon had one bare door (17 Dec 2026).
    # Only inside caves and dungeons, where every door is a way out.
    for src in by_src:
        if src not in cave_names:
            continue        # out of doors a second way to the same map may be meant to be found, so it stays bare
        split = {}
        for dest, tiles in by_src[src].items():
            for n, cl in enumerate(_clusters(tiles)):
                split[dest if n == 0 else (dest, n)] = cl
        by_src[src] = split

    # A dungeon map you can walk into from the open world is the dungeon's top level.
    surface = {(d[0] if isinstance(d, tuple) else d) for src, dests in by_src.items() if src not in cave_names
               for d in dests}

    for src in sorted(by_src):
        tilemap = zones.get(src)
        if tilemap is None or not hasattr(tilemap, "landmarks"):
            continue
        src_cave = src in cave_names
        src_region = getattr(tilemap, "region", "") or ""
        all_tiles = {t for tiles in by_src[src].values() for t in tiles}
        turn = {}
        for dest in sorted(by_src[src], key=str):
            tiles = by_src[src][dest]
            dest = dest[0] if isinstance(dest, tuple) else dest       # a second cluster is keyed (dest, n)
            if _framed(tilemap, tiles) or frozenset((src, dest)) in UNFRAMED:
                continue
            dest_map = zones.get(dest)
            boat = any(tilemap.get_interaction(x, y) == "boat" for (x, y) in tiles)
            sprite = None
            for attempt in range(3):
                look_key = (src_cave, dest in cave_names)
                # a hidden zone's way out looks like its parent's (world/hidden_zones.py)
                from world.hidden_zones import parent as _hp
                sprite = choose(_hp(src) or src, dest, src_cave, dest in cave_names, boat,
                                getattr(tilemap, "is_town", False),
                                getattr(dest_map, "is_town", False), src_region,
                                turn.get(look_key, 0),
                                going_up=(src_cave and dest in cave_names
                                          and dest in surface and src not in surface))
                turn[look_key] = turn.get(look_key, 0) + 1
                if os.path.exists(f"{ART}{sprite}.png"):
                    break
                sprite = None
            if sprite is None:
                skipped.append((src, dest, "no art on disk for any look"))
                continue
            sizes = SIZES_CAVE if src_cave else SIZES_OPEN
            got = None
            posts = None if (src_cave or dest in cave_names or boat or frozenset((src, dest)) in SKIFFS) \
                else side_posts(sprite)
            if posts and leaves_sideways(tilemap, tiles):
                got = _place_posts(tilemap, tiles, all_tiles - set(tiles), posts, dest)
            if got is None:
                got = _place(tilemap, tiles, all_tiles - set(tiles), sprite, sizes)
            if got is None and not src_cave and dest not in cave_names:
                # The piece that belongs here does not fit - usually a guard standing where a
                # gatepost would go. A plainer gate from the same country often does.
                for other in _first(REGION, f"{src} {src_region}"):
                    if other != sprite and os.path.exists(f"{ART}{other}.png"):
                        got = _place(tilemap, tiles, all_tiles - set(tiles), other, sizes)
                        if got is not None:
                            break
            if got is None:
                skipped.append((src, dest, "no room without covering another door, frame or NPC"))
            else:
                placed += 1
    return {"placed": placed, "skipped": skipped}
