#!/usr/bin/env python3
"""Pick a look for every gate, cave and way out that had one of the tired ones. Writes data/world/door_looks.json (world/door_looks.py puts them on).

    PYTHONPATH=.:tools python3 tools/build_door_looks.py [--write]

Run it again when a map, a door or a picture's added. The same maps always give the same answer.
"""
import collections
import contextlib
import hashlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "assets/tiles/cave_entrances"

#: which country an open map belongs to; first match wins
COUNTRY = [
    (r"Sunnavang|Haugland|Stenhald|Kvernfoss|Vidmark|Skarhavn|Barskog|Holmgang|Regndal|Stenmel|Tordenvik|Myrvann|Glodmark|Nordglim|Isbrodd|Dypnatt|Sotviken|Hjarteslag|Kongsfall", "giants"),
    (r"Winterspring|Everlook|Aspen|Winter Ground|Glass Vale|Giant's Hall|Kael's|Ten Thousand Smokes|Singing Ice|Hollow Fangs|Long Winter|Unfinished Hills", "snow"),
    (r"Tirisfal|Deathknell|Brill|Undercity|Bulwark|Pale Watch|Monastery|Silverpine|Sepulcher|Fenris|Plaguelands|Light's Hope|Ariden|Deadwind|Quiet Kingdom|Weeping Pines|Vespermere|Ashen Orchard|Lanternmere", "dead"),
    (r"Gorge Rim|Scorch|Cauldron|Thorium Point|Steppes|Flame Crest|Ashen Reach|Cinderwharf|Saltspur|Onyxhollow|Flaming Cliffs|Stonetalon East", "fire"),
    (r"Wetlands|Menethil|Drowned Road|Theramore|Wyrmbog|Brackenwall|Backwater|Headwaters|Rougarou|Shady Rest|Felwood|Emerald Sanctuary|Timbermaw", "fen"),
    (r"Tanaris|Abyssal|Black Strand|Steamwheedle|Fourth Peg|Shimmering|Saltwheel|Desolace|Shadowprey|Badlands|Kargath|Salt Road|Drowned Dunes|Hivelands|Cenarion Hold|Glittervein|Glasswaste|Buried Caravan|Ossara|Salt Mirror|Red Lagoon|Grand Stair|Old Sky", "desert"),
    (r"Mulgore|Narache|Bloodhoof|Taurajo|Quillboar|Fallen Bluff|Freewind", "plains"),
    (r"Durotar|Barrens|Valley of Trials|Razor Hill|Crossroads|Orgrimmar|Zeppelin Tower|Ratchet|Thousand Needles|Long Shadow|Old Herd|Sunken Kraal|Underbed|Arrebol", "dry"),
    (r"Stranglethorn|Grom'gol|Booty Bay|Echo Isles|Crossing|Anchorage|High Wilderness|Forgotten Coast|Twin Colossals|Mojache|Feathermoon|Lakkari|Terror Run|Fire Plume|Marshal|Understory|Boughs|Mossroof|Heartwatch|Highrest|Spearhold|Rootwater|"
     r"Great Settlement|Kapok|Raincatch|Tanglewood|Drowned Idols|Under the Wave|Standing Sea|Tempest Shallows", "jungle"),
    (r"Hillsbrad|Tarren|Southshore|Arathi|Hammerfall|Undelivered|Long Address|Stormcrag|Saltgrave|Turlough|Dawnhaven|Amberleaf|Dawnrest|Firstlight|Duskfall", "farm"),
    (r"Underdark|Tallows|Long Gutter|White Fold|Far Bells|Nadir|Low Sky|Dark Quarter|Underbough|Madderfell", "under"),
    (r"Ashenvale|Astranaar|Zoram|Splintertree|Bloodmoon|Darkshore|Auberdine|Moonglade|Azshara|Talrendis|Malachar|Wandering Wood|Wendway|Moonless|Hinterlands|Stonetalon|Sun Rock|Coal Forest|Erythra", "woods"),
    (r"Lodge|First Fire|Lanternwake|Grown-Over|Lantern Provinces|Last Open Shop|Long Burning|Moon Road|Quiet Azeroth|Red Court|Stopped Sea|Unnamed Shore|Under the Drag", "old"),
]
BY_BIOME = {"tropical": "sky", "savanna": "dry", "desert": "desert", "desert_oasis": "dry", "decayed_forest": "dead", "undead": "dead", "gothic": "dead", "mountain": "snow", "swamp": "fen", "crystal": "under", "coast": "woods", "coastal": "woods", "forest": "farm",
            "grassland": "farm", "mythical_forest": "woods", "orgrimmar": "dry", "nautical": "giants"}

WAY = {
    "dry": "way_red_cliffs way_rock_arch way_ribcage way_termites way_baobab way_orc_fort way_war_axe gate_kodo_tusks gate_tusk_banners",
    "plains": "way_tauren way_baobab way_termites gate_kodo_tusks gate_tusk_banners way_rock_arch",
    "desert": "way_jackals way_rock_arch way_ribcage way_red_cliffs way_termites gate_sand_pylons gate_sandstone way_crates",
    "jungle": "way_buttress way_serpents gate_bamboo way_oaks way_crates way_redwood",
    "woods": "way_elven_wings way_oaks way_redwood moonlit_arch elven_ruin_arch way_covered_bridge way_eagles",
    "farm": "way_farm_wall way_covered_bridge way_gatehouse gate_tollgate gate_wall_breach gate_standing_stones way_eagles way_oaks",
    "dead": "way_graveyard way_angels way_thorns way_barricade gate_lychgate way_burned gate_stone_pillars",
    "snow": "way_crags way_snowdrift way_icefall way_mammoth way_dwarven gate_snow_logs gate_snowpine gate_pass_cairns",
    "fen": "way_boardwalk way_covered_bridge way_thorns gate_tollgate gate_logs way_mushrooms",
    "fire": "way_burned way_obsidian gate_basalt_storm way_barricade way_war_axe",
    "sky": "way_floating_arch gate_ae_marble_arch gate_ae_crystal_pylons gate_ae_marble_arch_b way_eagles",
    "giants": "gate_standing_stones gate_kharad way_eagles way_longship way_crags way_mammoth",
    "under": "way_mushrooms gate_crystal_arch way_obsidian gate_pass_cairns way_thorns",
    "old": "way_gatehouse way_eagles gate_stone_pillars way_oaks way_covered_bridge way_jackals gate_wall_breach",
}
#: some of the giants' countries have something that nobody else has
GIANTS = {"Holmgang": "way_war_axe gate_kharad", "Stenmel": "way_angels way_jackals", "Glodmark": "way_obsidian way_burned", "Myrvann": "way_boardwalk way_covered_bridge", "Regndal": "way_buttress way_covered_bridge", "Nordglim": "way_snowdrift way_mammoth way_icefall",
          "Isbrodd": "way_icefall way_crags way_snowdrift", "Hjarteslag": "way_ribcage gate_kharad", "Sotviken": "way_longship way_crates", "Skarhavn": "way_longship way_crags", "Kongsfall": "way_eagles gate_kharad", "Sunnavang": "way_farm_wall gate_kharad",
          "Barskog": "way_redwood way_oaks", "Kvernfoss": "way_covered_bridge way_icefall", "Tordenvik": "way_crags way_obsidian", "Dypnatt": "way_thorns way_mushrooms"}
#: a road that leaves east or west: a post on each side of it, _a and _b of the same pair
SIDE = {
    "dry": "post_redrock post_orcish side_kodo_tusks", "plains": "side_totem side_kodo_tusks post_redrock", "desert": "post_sandstone side_sand_pylons side_red_stack", "jungle": "post_jungle side_idol side_bamboo", "woods": "post_branch side_moonlit",
    "farm": "post_drystone side_standing_stones side_tollgate side_wall_breach side_stone_pillars", "dead": "post_mourner side_lychgate side_iron_cross", "snow": "post_pine side_cairn", "fen": "post_heron side_logs", "fire": "post_glass side_charred",
    "sky": "post_marble side_ae_marble side_spire", "giants": "post_runes side_rune_stone side_figurehead", "under": "side_standing_stones post_runes post_glass", "old": "post_drystone side_stone_pillars side_rune_stone"}
INTO = {
    "dry": "in_red_crack in_tan_shelf in_burrow in_fossil savanna_cave redrock_crack", "plains": "in_burrow in_bear_den savanna_cave in_tan_shelf", "desert": "in_tan_shelf in_sand_temple in_fossil in_wasp_nest in_red_crack in_burrow",
    "jungle": "in_waterfall in_upturned_tree in_dead_trunk jungle_waterfall_cave root_cave in_stone_ring", "woods": "in_stone_ring in_upturned_tree in_dead_trunk in_bear_den druid_grove_cave in_plank_stair", "farm": "in_stone_ring in_bear_den in_chalk in_plank_stair in_doorframe",
    "dead": "in_doorframe in_wasp_nest in_bear_den in_upturned_tree in_stone_ring", "snow": "in_snow in_glacier in_frozen_stream in_plank_stair in_bear_den", "fen": "in_peat in_dead_trunk in_upturned_tree mangrove_cave", "fire": "in_lava_tube in_basalt volcanic_fissure",
    "sky": "in_chalk in_geode in_plank_stair in_stone_ring door_crystal_rift", "giants": "in_basalt in_plank_stair in_doorframe in_frozen_stream in_bear_den in_chalk", "under": "in_geode in_basalt in_doorframe in_chalk", "old": "in_doorframe in_stone_ring in_plank_stair in_well_steps"}
#: a cave whose name says what it is
NAMED = [(r"\bMine|Workings|Quarry|Lapidary|Adit|Shaft|Dig\b|Vein|Lode|\bPit\b", "in_mine"), (r"Crypt|Tomb|Barrow|Grave|Ossuary", "in_doorframe sunken_crypt_stairs"), (r"Hive|Wasp", "in_wasp_nest"), (r"Ice|Rime|Frost", "in_glacier in_snow")]
#: and one that isn't a cave at all keeps its stairs
BUILT = re.compile(r"Cellar|Hall|House|Vault|Barn|Mill|Store|Undercroft|Keep|Oubliette|Stacks|Athenaeum|Attic|Office|Board|Footings|Sallyports|Deep\b.*Wardens|Wardens|Fleet|Hold|Palace|Throne|Feast|Audience|Spire|Foundr|Forge|Works|Reactor|Zone|Drag|Library|Crown")
TIRED_WAY = {"gate_logs", "gate_stone_pillars", "gate_standing_stones", "gate_kodo_tusks", "gate_tusk_banners", "gate_lychgate", "gate_tollgate", "gate_wall_breach", "gate_sand_pylons", "gate_sandstone", "gate_snow_logs", "gate_snowpine", "gate_pass_cairns", "gate_bamboo",
             "moonlit_arch", "elven_ruin_arch", "gate_basalt_storm", "gate_crystal_arch", "gate_ae_marble_arch", "gate_ae_marble_arch_b", "gate_ae_crystal_pylons", "gate_kharad", "gate_rope_bridge"}
TIRED_IN = {"door_stairs_down", "door_stairs_down_b", "sinkhole_stairs", "collapsed_mine", "cave_entrance_plain", "cave_entrance_banners", "cave_entrance_torches", "entrance_dark_blue", "entrance_dark_mossy", "entrance_gray_glow", "entrance_mossy_wood", "entrance_purple_dead",
            "entrance_stone_clean", "entrance_tan_sand", "savanna_cave", "redrock_crack", "sea_cave", "root_cave", "jungle_waterfall_cave"}
#: the old ways out, and what does the same job without a sunny day painted in it
OUT = {"crystal": "out_crystal", "wellstone": "out_crystal", "mine_adit": "out_mine", "kobold_tunnel": "out_mine out_roots", "crypt_stairs": "out_crypt", "root_hollow": "out_roots out_hollow_tree", "bramble": "out_roots", "keep_gate": "out_breach out_steps", "ship_hatch": "out_ship",
       "wreck_hull": "out_ship", "lava_fissure": "out_lava", "spider_web": "out_webs", "slot_canyon": "out_sandstone out_crack", "fern_cavern": "out_moss", "ice_tunnel": "out_ice", "dwarven_vault": "out_dwarven", "sewer_grate": "out_sewer", "troll_temple": "out_serpent",
       "ogre_hall": "out_hides", "tower_door": "out_steps", "salt_shaft": "out_scramble", "foundry": "out_hatch", "engine_hatch": "out_hatch", "forge_flue": "out_scramble out_lava", "flooded_stairs": "out_wet out_steps", "ae_stair_up": "out_marble",
       "kharad_stair": "out_scramble out_steps", "stone_stairs": "out_steps out_breach", "bell_window": "out_steps"}
ROOM_OUT = {"ice": "out_ice", "wet": "out_wet out_moss", "moss": "out_moss out_roots out_hollow_tree", "lava": "out_lava", "sand": "out_sandstone out_crack out_canyon out_tomb", "violet": "out_crystal out_mushrooms", "gray": "out_gray out_scramble out_crack out_limestone out_smashed",
            "brown": "out_roots out_scramble out_gray out_mine out_hides out_canyon out_limestone", "built": "out_steps out_breach out_dwarven out_crypt out_smashed out_hall"}
ROOM_DOWN = {"ice": "in_glacier down_ice", "wet": "in_sea in_well_steps down_flooded", "moss": "in_stone_ring down_roots down_face", "lava": "in_lava_tube down_furnace", "sand": "in_sand_temple down_lions", "violet": "in_geode door_crystal_rift", "gray": "in_doorframe in_basalt down_spiral door_stairs_down",
             "brown": "in_burrow down_dug down_lift in_doorframe",
             "built": "down_spiral down_portcullis down_vault down_curtain down_lions door_stairs_down door_stairs_down_b"}
#: a way out, and a way down, that say what sort of place it is; first match wins
KEEPS = [(r"Library|Stacks|Athenaeum|Records|Letter|Office|Palimpsest|Study", "out_library"), (r"Cathedral|Chapel|Evensong|Vigil|Confessional|Sanctuary", "out_chapel"), (r"Prison|Cells?\b|Lock-Up|Oubliette|Cages|Pens|Slave|Captive", "out_prison"), (r"Kitchen|Larder|House That|Lamplit House|Dipping House", "out_kitchen"),
         (r"Cellar|Store|Barn|Rafters|Ballast", "out_cellar"), (r"Vorgrun|Long Feast|Long Audience|Drumhold|Sleeping Tomb|Golem Vault|Storm-Well|Losers' Hall|Night Hall|Hollow Reeve|Behind the Face", "out_giants out_hall"), (r"Bone|Marrow|Kraal|Ribs?\b|Whale", "out_bones"), (r"Tomb|Uldaman|Tin Tamat|Sorting", "out_tomb")]
DOWNS = [(r"Ice|Frozen|Rime|Winter|Snapped", "down_ice"), (r"Root|Bole|Thorn", "down_roots"), (r"Flood|Drown|Low Water|Cistern|Low-Tide|Deep Moorings", "down_flooded"), (r"Forge|Foundry|Kiln|Casting|Furnace|Slag|Cinder", "down_furnace"), (r"Vault|Bonded|Relic", "down_vault"), (r"Cells?\b|Lock-Up|Oubliette|Pens|Cages|Keep|Gate", "down_portcullis"),
         (r"Shaft|Workings|\bDig|Mine|Adit", "down_lift down_dug"), (r"Temple|Masks|Gurbashi|Shrine|Jintha", "down_face"), (r"Tomb|Crypt|Barrow|Grave", "down_lions in_doorframe"), (r"Stacks|Library|Wing|Dressing|Cloakroom|Orangery|Gallery|Gift", "down_curtain")]
DOCK = {"dry": "dock_orc dock_pier dock_long_pier", "desert": "dock_crane dock_goblin dock_long_pier", "jungle": "dock_bamboo dock_troll dock_pirate dock_crane", "woods": "dock_elven_leaf dock_nightelf dock_rock_steps", "farm": "dock_long_pier dock_slipway dock_pier dock_ruin",
        "dead": "dock_forsaken dock_broken dock_ruin", "snow": "dock_snow", "fen": "dock_marsh dock_broken", "fire": "dock_whalebone dock_orc dock_slipway", "giants": "dock_snow dock_whalebone", "old": "dock_ruin dock_rock_steps"}
TIRED_DOCK = {"dock_pier", "dock_troll", "dock_goblin", "dock_forsaken", "dock_nightelf", "dock_slipway"}


def country(name, region):
    for text in (name, region):
        for pat, c in COUNTRY:
            if re.search(pat, text or ""):
                return c
    from world.tile_textures import get_biome_for_zone
    return BY_BIOME.get(get_biome_for_zone(name, False), "farm")


ROOMS, MISSING = {}, []


def room(name, art):
    """What a cave's made of, by the color of its painted map."""
    if BUILT.search(name):
        return "built"
    import colorsys
    import numpy as np
    from PIL import Image
    f = art.get(name)
    p = ROOT / "assets/ui/zone_maps" / str(f) if f else None
    if p is None or not p.exists():
        MISSING.append(name)
        return "gray"
    a = np.asarray(Image.open(p).convert("RGB")).reshape(-1, 3).astype(float)
    lum = a.sum(1)
    lit = a[lum > np.percentile(lum, 55)]
    r, g, b = lit.mean(0) / 255
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    h *= 360
    if s < .16:
        return "ice" if v > .62 else "gray"
    if 185 <= h < 250:
        return "ice" if v > .55 else "wet"
    if 250 <= h < 335:
        return "violet"
    if 75 <= h < 185:
        return "moss" if h < 160 else "wet"
    if h < 17 or h >= 335:
        return "lava" if s > .38 else "brown"
    return "sand" if v > .5 and s < .62 else "brown"


#: things on a shore that were everywhere: what else could stand there, on the water or on the land
BOATS, WRECKS, BELLS, LAMPS = {"stv_rowboat", "wt_rowboat", "dh_rowboat"}, {"stv_boat_wreck", "rowboat_wreck", "dh_wrecked_skiff"}, {"stv_ships_bell"}, {"stv_dock_lantern"}
SP, CP = "stranglethorn/props/", "coastal_props/"
AFLOAT = {"jungle": "sh_boat_outrigger sh_boat_black", "fen": "sh_boat_punt sh_boat_black", "giants": "sh_boat_smack sh_boat_black", "woods": "sh_boat_smack sh_boat_black", "farm": "sh_boat_smack sh_boat_black", "dead": "sh_boat_punt sh_boat_black"}
ASHORE = "sh_boat_trestles sh_boat_sunk sh_boat_black"


def shore(zm, caves, safe):
    """{map: {"x,y": [old, new, x, wide, tall]}} for boats, bells and wrecks. Nothing under the sea, nothing aboard a ship and nothing near a secret."""
    from PIL import Image
    used, out = collections.Counter(), {}
    olds = {"stv_rowboat": SP, "wt_rowboat": "worldtree/props/", "dh_rowboat": "dawnhaven/props/", "stv_boat_wreck": SP, "rowboat_wreck": CP, "dh_wrecked_skiff": "dawnhaven/props/", "stv_ships_bell": SP, "stv_dock_lantern": SP, "dock_lantern_post": CP}
    for name in sorted(zm.zones):
        tm = zm.zones[name]["tilemap"]
        if name in caves or "Eastern Sea" in (getattr(tm, "region", "") or ""):
            continue
        land, on_map = country(name, getattr(tm, "region", "")), collections.Counter()
        for lm in sorted(tm.landmarks, key=lambda m: (m["anchor_y"], m["anchor_x"])):
            old = Path(str(lm["sprite_key"])).stem
            if old not in BOATS | WRECKS | BELLS | LAMPS or lm.get("solid") or lm.get("rotation") or not safe(name, lm):
                continue
            w, foot = lm["width_tiles"], lm["anchor_y"] + lm["height_tiles"]
            fx, fy = min(tm.width - 1, max(0, lm["anchor_x"] + w // 2)), min(tm.height - 1, max(0, foot - 1))
            wet = "water" in (tm.base_layer[fy][fx] or "")
            if old in BOATS:
                pool = f"{old} stv_rowboat " + (AFLOAT.get(land, "sh_boat_black") if wet else ASHORE)
            elif old in WRECKS:
                pool = f"{old} stv_boat_wreck rowboat_wreck " + ("sh_wreck_stern" if w >= 5 else "") + ("" if wet or w > 7 else " sh_boat_sunk")
            elif old in BELLS:
                pool = f"{old} sh_bell" if not wet else old
            else:
                pool = f"{old} dock_lantern_post" + (" sh_fire_basket" if land in ("dry", "jungle", "giants", "fire") else " sh_channel_marker")
            pick = min(dict.fromkeys(pool.split()), key=lambda p: (on_map[p], used[p], p))
            used[pick] += 1
            on_map[pick] += 1
            if pick == old:
                continue
            path = f"shore/props/{pick}" if pick.startswith("sh_") else olds[pick] + pick
            iw, ih = Image.open(ROOT / "assets/tiles" / f"{path}.png").size
            wide = w if old in BOATS | WRECKS else max(1, round(lm["height_tiles"] * iw / ih))
            if pick == "sh_wreck_stern":
                wide = min(w, 6)
            tall = max(1, round(wide * ih / iw)) if old in BOATS | WRECKS else lm["height_tiles"]
            if foot - tall < 0:
                continue
            out.setdefault(name, {})[f"{lm['anchor_x']},{lm['anchor_y']}"] = [old, path, lm["anchor_x"] + (w - wide) // 2, wide, tall]
    print("shore:", used.most_common())
    return out


def work_out():
    with contextlib.redirect_stdout(io.StringIO()):
        from world import door_looks
        real, door_looks.dress = door_looks.dress, lambda zones: 0             # from what the maps had, not from the last answer
        try:
            from world.zone_manager import ZoneManager
            zm = ZoneManager()
        finally:
            door_looks.dress = real
    from world import exit_frames as EF, homebrew_zones, mythic
    from world.atlas import _links
    from world.hidden_zones import is_hidden
    from world.npc_clearance import covered
    from world.secrets import get_secrets
    S, caves = get_secrets(), zm.cave_names
    slug = lambda n: re.sub(r"[^a-z0-9]", "_", n.lower())
    art = {n: f"{slug(n)}.webp" for n in zm.zones}
    wings, ours = set(mythic.doors()), {(d[0], *d[1]) for z in homebrew_zones.ZONES.values() for d in z["doors"]}
    used, out, was = collections.Counter(), {}, collections.Counter()
    for name in sorted(_links()):
        if name not in zm.zones:
            continue
        tm = zm.zones[name]["tilemap"]
        doors = _links()[name]
        here, on_map = name in caves, collections.Counter()
        if here:
            ROOMS[name] = room(name, art)
        land = ROOMS[name] if here else country(name, getattr(tm, "region", ""))
        posts = {}
        for lm in sorted(tm.landmarks, key=lambda m: (m["anchor_y"], m["anchor_x"])):
            key = str(lm["sprite_key"])
            if not key.startswith("assets/tiles/cave_entrances/") or lm.get("mythic"):
                continue
            old = Path(key).stem
            style = old[4:] if old.startswith("ent_") else old
            mine = [(k, t[0]) for k, t in doors.items() if lm["anchor_x"] - 1 <= k[0] <= lm["anchor_x"] + lm["width_tiles"] and lm["anchor_y"] - 1 <= k[1] <= lm["anchor_y"] + lm["height_tiles"] + (2 if lm.get("exit_post") else 0)]
            to = lm.get("exit_link") or (mine[0][1] if mine else None)
            if to is None or is_hidden(to) or any(S.is_door(name, *k) or (name, *k) in wings for k, _t in mine):
                continue
            if any((name, *k) in ours for k, _t in mine):
                was[old] += 1
                used[style] += 1                                       # it brings its own picture (world/homebrew_zones.py), and that counts
                on_map[style] += 1
                continue
            was[old] += 1
            pool = None
            special = (name, to) in EF.PAIRS or any(re.search(EF.LINE[0], z) for z in (name, to))
            base = re.sub(r"_b$", "", style[5:]) if style.startswith("exit_") else None
            if special and not base:
                pass
            elif here and to not in caves or here and base:
                said = next((p for pat, p in KEEPS if re.search(pat, name)), None)
                if base == "cave_daylight":
                    pool = said or ROOM_OUT[land]
                elif base in ("stone_stairs", "keep_gate", "tower_door", "kharad_stair"):
                    pool = said or OUT[base]
                elif base in OUT:
                    pool = OUT[base]
            elif here:
                if style in ("door_stairs_down", "door_stairs_down_b"):
                    pool = next((p for pat, p in DOWNS if re.search(pat, to)), None) or ROOM_DOWN[land]
            elif to in caves:
                if (style in TIRED_IN or base and base != "wishing_well" and base != "gangplank") and not (style.startswith("door_stairs") and BUILT.search(to)):
                    pool = next((p for pat, p in NAMED if re.search(pat, to)), None) or INTO[land]
                elif style.startswith("door_stairs"):
                    pool = next((p for pat, p in DOWNS if re.search(pat, to)), None) or "down_spiral in_well_steps door_stairs_down door_stairs_down_b"
            elif style.startswith("side_"):
                pool = SIDE[land]
            elif style.startswith("dock_"):
                if style in TIRED_DOCK and land in DOCK:
                    pool = DOCK[land]
            elif style in TIRED_WAY and not (style == "gate_rope_bridge" and land in ("sky", "jungle", "plains")):
                pool = GIANTS.get(name, WAY["giants"]) if land == "giants" else WAY[land]
            if not pool:
                used[style] += 1
                on_map[style] += 1
                continue
            has = lambda p: (ART / f"ent_{p}.png").exists()                          # noqa: E731
            if style.startswith("side_"):
                near = lm.get("exit_post") or ("b" if to in posts else "a")                  # the far post is the pair's other half
                looks = [p for p in pool.split() if has(p) or has(p + "_a")]
                pick = posts.get(to) or min(looks, key=lambda p: (on_map[p], used[p], p))
                if to not in posts:
                    used[pick] += 1
                    on_map[pick] += 1
                posts[to] = pick
                pick = next(p for p in (f"{pick}_{near}", f"{pick}_a", pick) if has(p))
                if pick != style:
                    out.setdefault(name, {})[f"{lm['anchor_x']},{lm['anchor_y']}"] = f"ent_{pick}"
                continue
            looks = [p for p in pool.split() if has(p)]
            folk = [(x, y) for y in range(max(0, lm["anchor_y"]), min(tm.height, lm["anchor_y"] + lm["height_tiles"])) for x in range(max(0, lm["anchor_x"]), min(tm.width, lm["anchor_x"] + lm["width_tiles"])) if tm.interaction_layer[y][x] == "npc"]
            if folk:                                                   # somebody's standing by it: nothing that'd be drawn over them
                looks = [p for p in looks if not any(covered({**lm, "sprite_key": f"assets/tiles/cave_entrances/ent_{p}.png"}, x, y) > .3 for x, y in folk)] or [style]
            pick = min(looks, key=lambda p: (on_map[p], used[p], hashlib.md5(f"{name}{lm['anchor_x']},{lm['anchor_y']}{p}".encode()).hexdigest()))
            used[pick] += 1
            on_map[pick] += 1
            if pick != style:
                out.setdefault(name, {})[f"{lm['anchor_x']},{lm['anchor_y']}"] = f"ent_{pick}"
    spots = collections.defaultdict(list)
    for sec in json.loads((ROOT / "data/world/secrets.json").read_text(encoding="utf-8"))["secrets"]:
        text = json.dumps(sec)
        spots[sec.get("zone")] += [(int(a), int(b)) for a, b in re.findall(r"\[(\d+), (\d+)\]", text)] + [(int(a), int(b)) for a, b in re.findall(r'"x": (\d+), "y": (\d+)', text)]
    out["shore"] = shore(zm, caves, lambda name, lm: not any(lm["anchor_x"] - 3 <= x <= lm["anchor_x"] + lm["width_tiles"] + 3 and lm["anchor_y"] - 3 <= y <= lm["anchor_y"] + lm["height_tiles"] + 3 for x, y in spots[name]))
    return out, used, was


def main():
    out, used, was = work_out()
    print("before:", was.most_common(6))
    print("after: ", used.most_common(14))
    from collections import Counter
    print("rooms:", Counter(ROOMS.values()), "| no map to go by:", MISSING)
    print(sum(len(v) for v in out.values()), "doors on", len(out), "maps get a new look;", len(used), "pictures in use, up from", len(was))
    if "--write" in sys.argv:
        (ROOT / "data/world/door_looks.json").write_text(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
