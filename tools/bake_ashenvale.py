"""
Bake the Ashenvale West painting (forest floor + rivers/lakes/moon water + cliffs + dense-woods canopy + corruption
patches) from seamless materials in assets/tiles/ashenvale/materials/ (the Ashenvale tile sheet, see
claude/ashenvale_tile_prompts.md - the file names are the AV_SHEET stems below).

    python3 tools/bake_ashenvale.py [west|east|felwood_south|felwood_north|stonetalon_east] [--preview out.png] [--scale 4]

Landforms come from tools/handbuilt_ashenvale_west.SPEC.fields() - the SAME analytic functions the tile grid is built
from - plus the tiles that seal_unreachable() turned into canopy / deep water, so painting and collision agree.
Writes assets/tiles/ashenvale/baked_west/ground_<cx>_<cy>.jpg (20x20-tile chunks).

PROVISIONAL TEXTURES: any av_* material that has not been generated yet is synthesised from the old Ashenvale /
corruption / Valley-of-Trials textures (cropped seamless + recoloured).  Drop the real tiles into
assets/tiles/ashenvale/materials/ and re-run: real files always win.
"""
import colorsys
import os
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.terrain_painter import Painter, smoothstep, TILE_PX, TEX  # noqa: E402

REAL_DIR = ROOT / "assets/tiles/ashenvale/materials"
T = ROOT / "assets/tiles"
AV, AC, HF, VOT = T / "ashenvale", T / "ashenvale_corruption", T / "haunted_forest", T / "vot_cluster"
SIZE = 256

# stem -> (source file, vertical crop offset, (hue, sat, val) or None, speckle or None)
# speckle = ((r,g,b), density, size) scatters flower / pebble dots over the texture.
AV_SHEET = {
    # living forest
    "av_forest_floor":   (AV / "forest_floor_dense.png", 0.5, None, None),
    "av_forest_grass":   (AV / "forest_floor_light.png", 0.5, (92, 0.75, 1.05), None),
    "av_fern_floor":     (AV / "forest_floor_light.png", 0.2, (112, 0.80, 0.78), None),
    "av_root_earth":     (AV / "forest_floor_roots.png", 0.5, (40, 0.50, 0.70), None),
    "av_needle_mulch":   (AV / "forest_floor_roots.png", 0.15, (14, 0.40, 0.78), None),
    "av_bluebell":       (AV / "forest_floor_light.png", 0.8, (100, 0.70, 0.92), ((120, 120, 235), 0.012, 3)),
    "av_road_centre":    (VOT / "vot_road_ruts_a.png", 0.5, (30, 0.42, 0.80), None),
    "av_road_edge":      (VOT / "vot_road_ruts_b.png", 0.5, (40, 0.36, 0.72), None),
    "av_elven_paving":   (VOT / "vot_limestone.png", 0.5, (205, 0.10, 0.92), None),
    "av_mossy_cobble":   (VOT / "vot_limestone.png", 0.2, (95, 0.28, 0.62), None),
    "av_rocky_ground":   (AV / "rocky_forest_ground.png", 0.5, None, None),
    "av_stream_bed":     (VOT / "vot_gravel.png", 0.5, (85, 0.14, 0.70), None),
    "av_lake_mud":       (AV / "forest_floor_roots.png", 0.85, (36, 0.45, 0.58), None),
    "av_lake_shallow":   (AV / "lake_water.png", 0.5, (178, 0.62, 1.55), None),
    "av_lake_deep":      (AV / "lake_water.png", 0.2, (190, 0.80, 0.80), None),
    "av_moon_water":     (AV / "moonwell_water.png", 0.5, (205, 0.52, 1.18), None),
    "av_moon_deep":      (REAL_DIR / "av_moon_water.png", 0.2, (222, 0.70, 0.66), None),
    # water / cliff / coast
    "av_moon_rim":       (AV / "moonwell_rim.png", 0.5, (200, 0.10, 1.35), None),
    "av_cliff_a":        (VOT / "vot_cliff_a.png", 0.5, (262, 0.14, 0.95), None),
    "av_cliff_b":        (VOT / "vot_cliff_b.png", 0.5, (268, 0.16, 0.82), None),
    "av_canopy":         (REAL_DIR / "av_fern_floor.png", 0.35, (112, 0.80, 1.10), "canopy"),
    "av_beach":          (AV / "coastal_sand.png", 0.5, None, None),
    "av_wet_sand":       (AV / "coastal_sand.png", 0.2, (34, 0.55, 0.66), None),
    "av_sea_shallow":    (AV / "shallow_coastal_water.png", 0.5, None, None),
    "av_sea_deep":       (AV / "shallow_coastal_water.png", 0.15, (205, 0.75, 0.50), None),
    # corruption / burned lands
    "av_scorched":       (AC / "scorched_floor.png", 0.5, (30, 0.18, 0.95), None),
    "av_burned_forest":  (HF / "burned_village_ground.png", 0.5, (28, 0.20, 1.75), None),
    "av_fel_earth":      (AV / "corrupted_ground.png", 0.5, None, None),
    "av_corrupt_ground": (AV / "corrupted_ground.png", 0.2, (285, 0.28, 1.15), None),
    "av_satyr_earth":    (AC / "satyr_camp_floor.png", 0.5, None, None),
    "av_plaza_stone":    (VOT / "vot_limestone.png", 0.8, (215, 0.12, 0.98), None),
}

#: North Felwood (Kyle, 14 Nov: "the north is demon wastes"). The living-forest stems are swapped for
#: blighted ones, so the same scores paint dead ground: dark fel-flecked earth for the floor, purple-brown
#: rot for the "grass", bone-strewn scorch where ferns would be, the Twisting Nether showing through
#: where Ashenvale has bluebells, fel water in every lake and river, Hyjal's black rock for cliffs and
#: twisted root-wall for the dead woods.
NORTH_SHEET = {
    "av_forest_floor":   (AC / "fel_pool_bank.png", 0.5, None, None),
    "av_forest_grass":   (AV / "corrupted_ground.png", 0.5, None, None),
    "av_fern_floor":     (AC / "scorched_floor.png", 0.5, (80, 0.10, 0.85), None),
    "av_root_earth":     (AC / "satyr_camp_floor.png", 0.3, (25, 0.30, 0.62), None),
    "av_needle_mulch":   (AC / "scorched_floor.png", 0.2, (30, 0.14, 0.72), None),
    "av_bluebell":       (AC / "void_floor.png", 0.5, None, None),
    "av_road_centre":    (VOT / "vot_road_ruts_a.png", 0.5, (28, 0.30, 0.58), None),
    "av_road_edge":      (VOT / "vot_road_ruts_b.png", 0.5, (32, 0.26, 0.52), None),
    "av_lake_mud":       (AC / "fel_pool_bank.png", 0.2, None, None),
    "av_lake_shallow":   (AC / "fel_pool_water.png", 0.5, None, None),
    "av_lake_deep":      (AC / "fel_pool_water.png", 0.2, (138, 0.80, 0.95), None),
    "av_stream_bed":     (AC / "fel_pool_bank.png", 0.8, (95, 0.35, 0.70), None),
    "av_cliff_a":        (AC / "demon_wastes_wall.png", 0.5, None, None),
    "av_cliff_b":        (AC / "demon_wastes_wall.png", 0.2, (20, 0.20, 0.70), None),
    "av_canopy":         (AC / "corrupted_root_wall.png", 0.5, None, None),
    "av_corrupt_ground": (AV / "corrupted_ground.png", 0.2, (285, 0.30, 0.95), None),
}


#: STONETALON (docs/stonetalon_brief.md). Kyle's Stonetalon tile sheet (docs/archive/stonetalon_art_prompts.md sheet 1,
#: sliced to assets/tiles/stonetalon/materials by tools/slice_tile_sheet.py stonetalon, 15 Nov 2026). Three palettes
#: on the one painter: the East (the blast: grey ash, fireweed through it, splintered wood, pumice; the Rim's dead
#: grass and black ground; the Grimtotem's trampled earth), the West (redwood duff, sorrel, ferns and moss in the
#: vale, the volcano's scoria and steaming ground on the cone, the crater lake), and Sun Rock (red sandstone and
#: the painted tauren plaza).


_STM = T / "stonetalon" / "materials"


def _st(name, off=0.5, rec=None, extra=None):
    return (_STM / f"{name}.png", off, rec, extra)


STONETALON_SHEET = {
    "av_forest_floor":   _st("st_dry_duff"),
    "av_forest_grass":   _st("st_meadow_grass"),
    "av_fern_floor":     _st("st_sword_ferns"),
    "av_root_earth":     _st("st_mossy_roots"),
    "av_needle_mulch":   _st("st_needle_cones"),
    "av_bluebell":       _st("st_ash_fireweed"),
    "av_road_centre":    _st("st_trail"),
    "av_road_edge":      _st("st_trail_edge"),
    "av_elven_paving":   _st("st_camp_earth"),
    "av_mossy_cobble":   _st("st_camp_earth"),
    "av_rocky_ground":   _st("st_pumice_gravel"),
    "av_stream_bed":     _st("st_creek_gravel"),
    "av_lake_mud":       _st("st_mudflow"),
    "av_lake_shallow":   _st("st_crater_shallow", rec=(185, 0.30, 0.85)),
    "av_lake_deep":      _st("st_crater_deep", rec=(200, 0.35, 0.65)),
    "av_cliff_a":        _st("st_granite_cliff"),
    "av_cliff_b":        _st("st_basalt_cliff"),
    "av_canopy":         _st("st_canopy_floor"),
    "av_scorched":       _st("st_ash_splinters"),
    "av_burned_forest":  _st("st_ash_plain"),
    "av_fel_earth":      _st("st_void_ground"),
    "av_corrupt_ground": _st("st_dead_grass"),
    "av_satyr_earth":    _st("st_grimtotem_earth"),
    "av_plaza_stone":    _st("st_tauren_plaza"),
}
STONETALON_WEST_SHEET = dict(STONETALON_SHEET)
STONETALON_WEST_SHEET.update({
    "av_forest_floor":   _st("st_redwood_duff"),
    "av_forest_grass":   _st("st_wet_moss"),
    "av_fern_floor":     _st("st_sword_ferns"),
    "av_root_earth":     _st("st_mossy_roots"),
    "av_needle_mulch":   _st("st_sequoia_litter"),
    "av_bluebell":       _st("st_redwood_sorrel"),
    "av_rocky_ground":   _st("st_granite_lichen"),
    "av_lake_mud":       _st("st_fog_duff"),
    "av_lake_shallow":   _st("st_crater_shallow"),
    "av_lake_deep":      _st("st_crater_deep"),
    "av_scorched":       _st("st_steaming_ground"),
    "av_burned_forest":  _st("st_scoria"),
})
SUN_ROCK_SHEET = dict(STONETALON_SHEET)
SUN_ROCK_SHEET.update({
    "av_forest_floor":   _st("st_meadow_grass"),
    "av_forest_grass":   _st("st_dry_duff"),
    "av_cliff_a":        _st("st_sandstone_cliff"),
    "av_cliff_b":        _st("st_sandstone"),
    "av_elven_paving":   _st("st_camp_earth"),
    "av_rocky_ground":   _st("st_sandstone"),
})
#: THE PLAGUELANDS (docs/plaguelands_design.md). PROVISIONAL: painted from the undead farmland and haunted
#: forest textures already in the library until Kyle's Plaguelands ground sheet (docs/archive/plaguelands_art_prompts.md,
#: sheet 1) is sliced into assets/tiles/plaguelands/ground/, at which point these entries point there instead.
#: Sick olive grass and dead crop rows for the fields, grave dirt and black mud for the blight, burned ground for
#: Andorhal, grey crypt stone for the hubs, and cold grey-blue water for Darrowmere.
UFM, HFM = T / "undead_farmland", T / "haunted_forest"
#: The Plaguelands, painted from Kyle's ground sheet (tools/tile_sheets/plaguelands_ground.png, 16 Nov 2026).
#: West is the golden, sick farmland; East is greyer and wetter, with the Plaguewood's dark floor under its woods.
#: The cliffs stay the Valley of Trials' rock, tinted grey, because the sheet has no cliff face.
PLG = ROOT / "assets/tiles/plaguelands/ground"


def _plague_sheet(east):
    G = PLG
    return {
        # "root" wins about two fifths of the open ground (it rings every wood), so it carries the base grass
        "av_forest_floor":   (G / ("pl_grey_moss.png" if east else "pl_wpl_grass.png"), 0.5, None, None),
        "av_forest_grass":   (G / ("pl_grass_ash.png" if east else "pl_dead_clover.png"), 0.5, None, None),
        "av_fern_floor":     (G / ("pl_seep_cracks.png" if east else "pl_grass_violet.png"), 0.5, None, None),
        "av_root_earth":     (G / ("pl_epl_grass.png" if east else "pl_wpl_grass_trod.png"), 0.5, None, None),
        "av_needle_mulch":   (G / ("pl_bone_dirt.png" if east else "pl_farm_earth.png"), 0.5, None, None),
        "av_bluebell":       (G / ("pl_terrordale_dust.png" if east else "pl_wheat_stubble.png"), 0.5, None, None),
        "av_road_centre":    (G / "pl_dirt_road.png", 0.5, None, None),
        "av_road_edge":      (G / "pl_cart_ruts.png", 0.5, None, None),
        "av_elven_paving":   (G / ("pl_mossy_flag.png" if east else "pl_andorhal_paving.png"), 0.5, None, None),
        "av_mossy_cobble":   (G / "pl_cobble_weeds.png", 0.5, None, None),
        "av_plaza_stone":    (G / ("pl_lightshope_stone.png" if east else "pl_cobble_road.png"), 0.5, None, None),
        "av_rocky_ground":   (G / "pl_sorrow_gravel.png", 0.5, None, None),
        "av_stream_bed":     (G / "pl_pebble_beach.png", 0.5, None, None),
        "av_lake_mud":       (G / ("pl_grey_shore.png" if east else "pl_reed_marsh.png"), 0.5, None, None),
        "av_lake_shallow":   (G / "pl_lake_shallow.png", 0.5, None, None),
        "av_lake_deep":      (G / "pl_lake_water.png", 0.5, None, None),
        "av_cliff_a":        (VOT / "vot_cliff_a.png", 0.5, (36, 0.16, 1.30), None),
        "av_cliff_b":        (VOT / "vot_cliff_b.png", 0.5, (36, 0.18, 1.15), None),
        "av_canopy":         (G / ("pl_plaguewood_floor.png" if east else "pl_grass_ash.png"), 0.5, None, "canopy"),
        "av_corrupt_ground": (G / ("pl_plague_slime.png" if east else "pl_green_puddles.png"), 0.5, None, None),
        "av_burned_forest":  (G / "pl_scorched_stone.png" if east else G / "pl_ash_soil.png", 0.5, None, None),
    }


#: AZSHARA (docs/azshara_brief.md). Kyle's Azshara ground sheet (docs/archive/azshara_art_prompts.md sheet 1, sliced to
#: assets/tiles/azshara/ground by tools/slice_tile_sheet.py azshara, 17 Nov 2026): red and gold leaf floor, gold
#: grass, crimson undergrowth under the woods, Highborne paving for the ruins, shell beach and teal sea on the coast.
#: The sheet has no cliff face, so the cliffs stay Ashenvale's.
_AZ = T / "azshara" / "ground"


def _az(name, off=0.5, rec=None, extra=None):
    return (_AZ / f"{name}.png", off, rec, extra)


AZSHARA_SHEET = {
    "av_forest_floor":   _az("az_leaf_floor"),
    "av_forest_grass":   _az("az_grass_gold"),
    "av_fern_floor":     _az("az_crimson_brush"),
    "av_root_earth":     _az("az_leaf_gold"),
    "av_needle_mulch":   _az("az_needle_leaf"),
    "av_bluebell":       _az("az_moss_shroom"),
    "av_road_centre":    _az("az_trail"),
    "av_road_edge":      _az("az_grass_trod"),
    "av_elven_paving":   _az("az_highborne_paving"),
    "av_mossy_cobble":   _az("az_paving_leaves"),
    "av_plaza_stone":    _az("az_mossy_flag"),       # the white slabs read as a hole in the ground
    "av_rocky_ground":   _az("az_rock_hill"),
    "av_stream_bed":     _az("az_scree"),
    "av_lake_mud":       _az("az_loam"),
    "av_lake_shallow":   _az("az_sea_shallow"),
    "av_lake_deep":      _az("az_lake_water"),
    "av_canopy":         _az("az_crimson_brush", extra="canopy"),
    "av_beach":          _az("az_shell_beach"),
    "av_wet_sand":       _az("az_wet_sand"),
    "av_sea_shallow":    _az("az_drowned_shallows"),
    "av_sea_deep":       _az("az_sea_deep"),
    "av_scorched":       _az("az_scorched"),
    "av_burned_forest":  _az("az_scorched"),
    "av_fel_earth":      _az("az_felrot_soil"),
    "av_corrupt_ground": _az("az_cursed_soil"),
    "av_satyr_earth":    _az("az_cursed_soil"),
}
#: CENTRAL AZSHARA (tools/handbuilt_azshara_central.py): West's autumn floor, plus the leyline grass round the Mennar
#: Font (the bluebell layer), dig earth in the Talrendis crews' trenches at Eldarath (the plaza layer) and arcane water
#: in the Font itself (the moon-pool layers).
AZSHARA_CENTRAL_SHEET = dict(AZSHARA_SHEET)
AZSHARA_CENTRAL_SHEET.update({
    "av_bluebell":       _az("az_leyline_grass"),
    "av_plaza_stone":    _az("az_dig_earth"),
    "av_moon_water":     _az("az_arcane_water"),
    "av_moon_deep":      _az("az_arcane_water", 0.2),
    "av_moon_rim":       _az("az_crystal_glass"),
})
#: EAST AZSHARA (tools/handbuilt_azshara_east.py): the drowned coast. The forest floor stays autumn in the west; the
#: paving is wet and barnacled marble, the plaza layer the drowned mosaic, the bluebell layer coral stone, rocky ground
#: tide-pool rock, and the satyr layer is SHELL SILT washing up from the shore (the module's satyr_field).
AZSHARA_EAST_SHEET = dict(AZSHARA_SHEET)
AZSHARA_EAST_SHEET.update({
    "av_bluebell":       _az("az_coral_stone"),
    "av_elven_paving":   _az("az_wet_marble"),
    "av_mossy_cobble":   _az("az_barnacle_marble"),
    "av_plaza_stone":    _az("az_drowned_mosaic"),
    "av_rocky_ground":   _az("az_tidepool_rock"),
    "av_satyr_earth":    _az("az_shell_silt"),
    "av_lake_mud":       _az("az_wet_sand"),
})
#: TIMBERMAW HOLD (tools/handbuilt_timbermaw_hold.py): the caldera floor. Gold mountain grass and leaf-strewn earth on
#: the terraces, the Timbermaw's trodden paths and honey clay in the middle, lichen-grey rock for the walls and crags.
TIMBERMAW_HOLD_SHEET = dict(AZSHARA_SHEET)
TIMBERMAW_HOLD_SHEET.update({
    "av_forest_floor":   _az("az_leaf_gold"),
    "av_forest_grass":   _az("az_mountain_grass"),
    "av_fern_floor":     _az("az_moss_shroom"),
    "av_root_earth":     _az("az_grass_trod"),
    "av_road_centre":    _az("az_furbolg_path"),
    "av_road_edge":      _az("az_trail"),
    "av_plaza_stone":    _az("az_honey_clay"),
    "av_elven_paving":   _az("az_mossy_flag"),
    "av_rocky_ground":   _az("az_scree"),
    "av_cliff_a":        _az("az_lichen_stone"),
    "av_cliff_b":        _az("az_scree"),           # the deep mountain: grey scree (rock_hill's orange grass read as mush)
    "av_corrupt_ground": _az("az_felrot_soil"),
})
#: DEADWIND PASS (docs/deadwind_brief.md). Kyle's Deadwind ground sheet (docs/archive/deadwind_art_prompts.md sheet 1, sliced to
#: assets/tiles/deadwind/ground, 18 Nov 2026). West is the dead forest: leaf rot and dead grass, grave flags at Morgan's
#: Plot, the seep (the corrupt layer) glowing through cracks along the stream and in the tunnel. East is where time
#: broke: the bluebell layer is shattered time, the moon pools are stopped water, the corrupt layer is slag and the
#: fel layer black glass round the rupture. The cliffs are the sheet's own black rock and rock wall.
_DW = T / "deadwind" / "ground"


def _dw(name, off=0.5, rec=None, extra=None):
    return (_DW / f"{name}.png", off, rec, extra)


DEADWIND_SHEET = {
    "av_forest_floor":   _dw("dw_dead_floor"),
    "av_forest_grass":   _dw("dw_dead_grass"),
    "av_fern_floor":     _dw("dw_mould_litter"),
    "av_root_earth":     _dw("dw_root_soil"),
    "av_needle_mulch":   _dw("dw_dead_needles"),
    "av_bluebell":       _dw("dw_glow_roots"),
    "av_road_centre":    _dw("dw_broken_cobble"),      # the old pass road, cobbled, the dead grass coming up through it
    "av_road_edge":      _dw("dw_cart_ruts"),
    "av_elven_paving":   _dw("dw_grave_flags"),
    "av_mossy_cobble":   _dw("dw_grave_flags"),
    "av_plaza_stone":    _dw("dw_grave_earth"),
    "av_rocky_ground":   _dw("dw_scree"),
    "av_stream_bed":     _dw("dw_dead_streambed"),
    "av_lake_mud":       _dw("dw_ooze_mud"),
    "av_lake_shallow":   _dw("dw_toxic_water"),
    "av_lake_deep":      _dw("dw_black_pond"),
    "av_moon_water":     _dw("dw_stopped_water"),
    "av_moon_deep":      _dw("dw_stopped_water", 0.2),
    "av_moon_rim":       _dw("dw_shattered_time"),
    "av_cliff_a":        _dw("dw_rock_wall"),
    "av_cliff_b":        _dw("dw_black_rock"),
    "av_canopy":         _dw("dw_black_veins"),
    "av_beach":          _dw("dw_cracked_earth"),
    "av_wet_sand":       _dw("dw_brackish"),
    "av_sea_shallow":    _dw("dw_rust_water"),
    "av_sea_deep":       _dw("dw_black_pond"),
    "av_scorched":       _dw("dw_ash_floor"),
    "av_burned_forest":  _dw("dw_glow_ash"),
    "av_fel_earth":      _dw("dw_seep_cracks"),
    "av_corrupt_ground": _dw("dw_pustule_ground"),
    "av_satyr_earth":    _dw("dw_camp_mud"),
}
DEADWIND_EAST_SHEET = dict(DEADWIND_SHEET)
DEADWIND_EAST_SHEET.update({
    "av_forest_floor":   _dw("dw_ash_floor"),
    "av_forest_grass":   _dw("dw_dead_grass"),
    "av_fern_floor":     _dw("dw_aged_dust"),
    "av_needle_mulch":   _dw("dw_echo_prints"),
    "av_bluebell":       _dw("dw_shattered_time"),
    "av_rocky_ground":   _dw("dw_gorge_floor"),
    "av_elven_paving":   _dw("dw_forsaken_path"),
    "av_plaza_stone":    _dw("dw_stain_rings"),
    "av_corrupt_ground": _dw("dw_slag_crust"),
    "av_fel_earth":      _dw("dw_black_glass"),
    "av_burned_forest":  _dw("dw_glow_ash"),
    "av_satyr_earth":    _dw("dw_rift_rock"),
    "av_cliff_b":        _dw("dw_rift_rock"),
})
#: Ariden's Watch (tools/handbuilt_ariden_watch.py): the camp's trodden mud and Forsaken flagstone inside the wire.
ARIDEN_SHEET = dict(DEADWIND_SHEET)
ARIDEN_SHEET.update({
    "av_road_centre":    _dw("dw_forsaken_path"),
    "av_road_edge":      _dw("dw_camp_mud"),
    "av_elven_paving":   _dw("dw_forsaken_path"),
    "av_plaza_stone":    _dw("dw_camp_mud"),
    "av_forest_grass":   _dw("dw_dead_grass"),
})
#: MOONGLADE (tools/handbuilt_moonglade.py, docs/moonglade_brief.md). Kyle's Moonglade ground sheet
#: (docs/archive/moonglade_art_prompts.md sheet 1, sliced to assets/tiles/moonglade/ground, 18 Nov 2026): lush moonlit grass, moss
#: and star-flowers, moonstone flags for Nighthaven's streets, the lake's clear shallows over sand going down to luminous
#: blue, the Dream's grass round the arch (the fel layer), bramble earth at the barrow door (the corrupt layer), the
#: barrow hill's old earth (the satyr layer), the Wakened's garden beds (the scorch layer), fallen petals (burned).
_MG = T / "moonglade" / "ground"


def _mg(name, off=0.5, rec=None, extra=None):
    return (_MG / f"{name}.png", off, rec, extra)


MOONGLADE_SHEET = {
    "av_forest_floor":   _mg("mg_grass"),
    "av_forest_grass":   _mg("mg_grass_long"),
    "av_fern_floor":     _mg("mg_moss"),
    "av_root_earth":     _mg("mg_forest_floor"),
    "av_needle_mulch":   _mg("mg_clover"),
    "av_bluebell":       _mg("mg_star_flowers"),
    "av_road_centre":    _mg("mg_moon_flags"),
    "av_road_edge":      _mg("mg_river_stones"),
    "av_elven_paving":   _mg("mg_pale_stone"),
    "av_mossy_cobble":   _mg("mg_moon_flags"),
    "av_plaza_stone":    _mg("mg_pale_stone"),
    "av_rocky_ground":   _mg("mg_scree"),
    "av_stream_bed":     _mg("mg_pebbles"),
    "av_lake_mud":       _mg("mg_wet_sand"),
    "av_lake_shallow":   _mg("mg_shallows_stone"),
    "av_lake_deep":      _mg("mg_lake_mid"),
    "av_moon_water":     _mg("mg_moonwell_water"),
    "av_moon_deep":      _mg("mg_lake_moonstone"),
    "av_moon_rim":       _mg("mg_pale_stone"),
    "av_cliff_a":        _mg("mg_cliff_wall"),
    "av_cliff_b":        _mg("mg_mountain_rock"),
    "av_canopy":         _mg("mg_fern_floor", extra="canopy"),
    "av_beach":          _mg("mg_sand"),
    "av_wet_sand":       _mg("mg_wet_sand"),
    "av_sea_shallow":    _mg("mg_shallows_stone"),
    "av_sea_deep":       _mg("mg_lake_deep"),
    "av_scorched":       _mg("mg_garden_loam"),
    "av_burned_forest":  _mg("mg_petal_carpet"),
    "av_fel_earth":      _mg("mg_dream_grass"),
    "av_corrupt_ground": _mg("mg_bramble_earth"),
    "av_satyr_earth":    _mg("mg_barrow_earth"),
}
#: FERALAS (docs/feralas_brief.md). Kyle's Feralas ground sheet (docs/archive/feralas_art_prompts.md sheet 1, sliced to
#: assets/tiles/feralas/ground, 19 Nov 2026; until then the maps stood on Ashenvale's and Stonetalon's ground): the giant
#: forest's moss, loam and ferns, the rivers and the Lower Wilds' marsh, granite and the highland meadow (the bluebell
#: layer, its blue and yellow flowers), the Highborne marble at Dire Maul's gate, the Hive Fields' churned earth (the
#: corrupt layer) and the camps' trampled dirt (the satyr layer).
_FE = T / "feralas" / "ground"


def _fe(name, off=0.5, rec=None, extra=None):
    return (_FE / f"{name}.png", off, rec, extra)


FERALAS_SHEET = {
    "av_forest_floor":   _fe("fe_forest_floor"),
    "av_forest_grass":   _fe("fe_lush_grass"),
    "av_fern_floor":     _fe("fe_fern_floor"),
    "av_root_earth":     _fe("fe_loam_roots"),
    "av_needle_mulch":   _fe("fe_leaf_litter"),
    "av_bluebell":       _fe("fe_highland_meadow"),
    "av_road_centre":    _fe("fe_mud_trail"),
    "av_road_edge":      _fe("fe_loam_roots"),
    "av_elven_paving":   _fe("fe_elven_paving"),
    "av_mossy_cobble":   _fe("fe_marble_moss"),
    "av_plaza_stone":    _fe("fe_marble_moss"),
    "av_rocky_ground":   _fe("fe_granite"),
    "av_stream_bed":     _fe("fe_river_gravel"),
    "av_lake_mud":       _fe("fe_river_mud"),
    "av_lake_shallow":   _fe("fe_river_shallow"),
    "av_lake_deep":      _fe("fe_river_deep"),
    "av_moon_water":     _fe("fe_stream"),
    "av_moon_deep":      _fe("fe_river_deep"),
    "av_moon_rim":       _fe("fe_moss_stones"),
    "av_cliff_a":        _fe("fe_granite_cliff"),
    "av_cliff_b":        _fe("fe_granite_cliff", off=0.2),
    "av_canopy":         _fe("fe_fern_floor", extra="canopy"),
    "av_beach":          _fe("fe_river_gravel"),      # inland, a river's shore is gravel and mud, not sand
    "av_wet_sand":       _fe("fe_river_mud"),
    "av_sea_shallow":    _fe("fe_sea_shallow"),
    "av_sea_deep":       _fe("fe_sea_deep"),
    "av_scorched":       _fe("fe_ogre_dirt"),
    "av_burned_forest":  _fe("fe_blight_grass"),
    "av_fel_earth":      _fe("fe_dream_grass"),
    "av_corrupt_ground": _fe("fe_dug_earth"),
    "av_satyr_earth":    _fe("fe_gnoll_dirt"),
}
#: The Forgotten Coast: the same forest, and the Fog Groves (the graft from our world) are the "corrupt" patches: coast
#: redwood duff, with redwood sorrel and moss as the "bluebell" stem there; the trail is a needle path, and the cliffs
#: over the sea are sea cliff.
FERALAS_COAST_SHEET = dict(FERALAS_SHEET)
FERALAS_COAST_SHEET.update({
    "av_beach":          _fe("fe_beach_sand"),
    "av_wet_sand":       _fe("fe_wet_sand"),
    "av_corrupt_ground": _fe("fe_redwood_duff"),
    "av_bluebell":       _fe("fe_sorrel_moss"),
    "av_road_centre":    _fe("fe_needle_path"),
    "av_cliff_b":        _fe("fe_sea_cliff"),
    "av_rocky_ground":   _fe("fe_tide_rock"),
})
#: Camp Mojache's trodden camp earth, and Feathermoon's silver night elf paving (their own maps, tools/bake_ashenvale_towns.py).
FERALAS_MOJACHE_SHEET = dict(FERALAS_SHEET)
FERALAS_MOJACHE_SHEET.update({
    "av_road_centre":    _fe("fe_camp_earth"),
    "av_plaza_stone":    _fe("fe_camp_earth"),
    "av_satyr_earth":    _fe("fe_camp_earth"),
})
FERALAS_FEATHERMOON_SHEET = dict(FERALAS_COAST_SHEET)
FERALAS_FEATHERMOON_SHEET.update({
    "av_road_centre":    _fe("fe_elven_paving"),
    "av_road_edge":      _fe("fe_moss_stones"),
    "av_plaza_stone":    _fe("fe_elven_paving"),
})
#: The Twin Colossals: higher and colder ground under the giants.
FERALAS_NORTH_SHEET = dict(FERALAS_SHEET)
FERALAS_NORTH_SHEET.update({
    "av_needle_mulch":   _fe("fe_moss_stones"),
    "av_forest_grass":   _fe("fe_highland_meadow"),
})
#: THE WORLD TREE (docs/worldtree_brief.md). Kyle's sheet W1 (docs/worldtree_art_prompts.md, sliced to
#: assets/tiles/worldtree/ground, 19 Nov 2026). Rootwater Isle: jungle by the shore, root bark near the trunk (the
#: "corrupt" layer), the rot in the north-east (the "burned" layer), the lagoons, and the trunk itself as the cliff.
_WT = T / "worldtree" / "ground"


def _wt(name, off=0.5, rec=None, extra=None):
    return (_WT / f"{name}.png", off, rec, extra)


ROOTWATER_SHEET = {
    "av_forest_floor":   _wt("wt_jungle_floor"),
    "av_forest_grass":   _wt("wt_jungle_grass"),
    "av_fern_floor":     _wt("wt_root_moss"),
    "av_root_earth":     _wt("wt_root_mud"),
    "av_needle_mulch":   _wt("wt_bark_leaves"),
    "av_bluebell":       _wt("wt_bark_ferns"),
    "av_road_centre":    _wt("wt_root_bark"),
    "av_road_edge":      _wt("wt_root_moss"),
    "av_elven_paving":   _wt("wt_lashed_planks"),
    "av_mossy_cobble":   _wt("wt_lashed_planks"),
    "av_plaza_stone":    _wt("wt_lashed_planks"),
    "av_rocky_ground":   _wt("wt_root_mat"),
    "av_stream_bed":     _wt("wt_root_sand"),
    "av_lake_mud":       _wt("wt_root_sand"),
    "av_lake_shallow":   _wt("wt_lagoon_shallow"),
    "av_lake_deep":      _wt("wt_lagoon_deep"),
    "av_moon_water":     _wt("wt_lagoon_shallow"),
    "av_moon_deep":      _wt("wt_lagoon_deep"),
    "av_moon_rim":       _wt("wt_root_mat"),
    "av_cliff_a":        _wt("wt_trunk_wall"),
    "av_cliff_b":        _wt("wt_trunk_moss_wall"),
    "av_canopy":         _wt("wt_jungle_floor", extra="canopy"),
    "av_beach":          _wt("wt_reef_sand"),
    "av_wet_sand":       _wt("wt_root_sand"),
    "av_sea_shallow":    _wt("wt_lagoon_shallow"),
    "av_sea_deep":       _wt("wt_sea"),
    "av_scorched":       _wt("wt_root_mud"),
    "av_burned_forest":  _wt("wt_rot_bark"),
    "av_fel_earth":      _wt("wt_sap_seep"),
    "av_corrupt_ground": _wt("wt_root_bark"),
    "av_satyr_earth":    _wt("wt_root_mud"),
}
#: Pearlwatch (9 Dec 2026, before its own sheet): Rootwater Isle's tropical set. Reef sand underfoot with jungle grass
#: where the palms hold the soil, sand paths, lashed planks for the boardwalks and the platform, the turquoise lagoon
#: and the open sea round the atoll.
PEARLWATCH_SHEET = dict(ROOTWATER_SHEET)
PEARLWATCH_SHEET.update({
    "av_forest_floor":   (T / "sea" / "ground" / "pw_coral_sand.png", 0.5, None, None),
    "av_forest_grass":   (T / "sea" / "ground" / "pw_coral_sand.png", 0.5, None, None),
    "av_fern_floor":     (T / "sea" / "ground" / "pw_beach_grass.png", 0.5, None, None),
    "av_root_earth":     (T / "sea" / "ground" / "pw_coral_sand.png", 0.5, None, None),
    "av_needle_mulch":   (T / "sea" / "ground" / "pw_coral_sand.png", 0.5, None, None),
    "av_road_centre":    (T / "sea" / "ground" / "pw_coral_sand.png", 0.5, None, None),
    "av_road_edge":      (T / "sea" / "ground" / "pw_beach_grass.png", 0.5, None, None),
    "av_rocky_ground":   (T / "sea" / "ground" / "pw_coral_sand.png", 0.5, None, None),
    "av_beach":          (T / "sea" / "ground" / "pw_coral_sand.png", 0.5, None, None),
    "av_plaza_stone":    (T / "sea" / "ground" / "pw_boardwalk.png", 0.5, None, None),
    "av_lake_shallow":   _wt("wt_lagoon_shallow"),
    "av_sea_shallow":    _wt("wt_lagoon_shallow"),
})
#: The Shallows (9 Dec 2026, before the sea's own sheets; claude/underwater_zone_brief.md): the lagoon floor and the
#: outer reef, from the game's own seabed textures. Pale reef sand underfoot, sunlit sand with caustics on it, seagrass
#: meadows ("bluebell"), coral rubble on the reef tops ("rocky"), sand trails, and coral stone for the reef walls and
#: the rock that hangs under the shelf's edge into the blue (sky_cut).
_SEA_G = {"reef_sand": T / "worldtree" / "ground" / "wt_reef_sand.png", "pale_sand": T / "echo_isles" / "materials" / "echo_sand.png",
          "coral_stone": T / "azshara" / "ground" / "az_coral_stone.png"}
#: Kyle's ST1 (claude/underwater_art_prompts.md, 9 Dec 2026; tools/slice_sea_sheets.py)
for _n in ("sea_lagoon_sand", "sea_lit_sand", "sea_seagrass", "sea_coral_rubble", "sea_reef_rock", "sea_kelp_bed",
           "pw_coral_sand", "pw_beach_grass", "pw_boardwalk",
           # Kyle's KT1, the Kelp Forest (claude/underwater_kelp_art_prompts.md)
           "kf_canopy_fronds", "kf_canopy_bladders", "kf_canopy_sunpool", "kf_hall_litter", "kf_kelp_wall",
           "kf_hall_lightfall", "kf_silt", "kf_holdfast_roots", "kf_dark_rock",
           # Kyle's CT1, the Deep Coral (claude/underwater_coral_art_prompts.md)
           "dc_ledge_rock", "dc_coral_rubble", "dc_living_coral", "dc_reef_sand", "dc_garden_bed", "dc_garden_sand",
           "dc_glow_meadow", "dc_old_paving", "dc_black_coral", "dc_court_silt", "dc_causeway", "dc_bleached_coral",
           # Kyle's AT1, the Darklight Abyss (claude/underwater_abyss_art_prompts.md)
           "ab_glow_silt", "ab_glow_meadow", "ab_glow_coral_rock", "ab_bacterial_mat", "ab_vent_basalt",
           "ab_mineral_crust", "ab_vent_ash", "ab_tube_worm_bed", "ab_trench_rock", "ab_whisper_silt",
           "ab_oaren_paving", "ab_bone_ooze"):
    _SEA_G[_n] = T / "sea" / "ground" / f"{_n}.png"


def _sg(name, off=0.5, rec=None, extra=None):
    return (_SEA_G[name], off, rec, extra)


SHALLOWS_SHEET = dict(ROOTWATER_SHEET)
SHALLOWS_SHEET.update({
    "av_forest_floor":   _sg("sea_lagoon_sand"),
    "av_forest_grass":   _sg("sea_lit_sand"),
    "av_fern_floor":     _sg("sea_lagoon_sand"),
    "av_root_earth":     _sg("sea_lagoon_sand"),
    "av_needle_mulch":   _sg("sea_lagoon_sand"),
    "av_bluebell":       _sg("sea_seagrass"),
    "av_road_centre":    _sg("sea_lagoon_sand"),
    "av_road_edge":      _sg("sea_lagoon_sand"),
    "av_elven_paving":   _sg("sea_reef_rock"),
    "av_mossy_cobble":   _sg("sea_reef_rock"),
    "av_plaza_stone":    _sg("sea_reef_rock"),
    "av_rocky_ground":   _sg("sea_reef_rock"),
    "av_stream_bed":     _sg("sea_lit_sand"),
    "av_lake_mud":       _sg("sea_lagoon_sand"),
    "av_cliff_a":        _sg("sea_reef_rock"),
    "av_cliff_b":        _sg("sea_reef_rock", 0.2),
    "av_canopy":         _sg("sea_kelp_bed", extra="canopy"),
    "av_beach":          _sg("sea_lagoon_sand"),
    "av_wet_sand":       _sg("sea_lit_sand"),
    "av_scorched":       _sg("sea_coral_rubble"),
    "av_burned_forest":  _sg("sea_coral_rubble"),
    "av_corrupt_ground": _sg("sea_kelp_bed"),
    "av_satyr_earth":    _sg("sea_lit_sand"),
})
#: The Kelp Forest (9 Dec 2026, from Kyle's ST1 until the kelp's own tiles): the canopy's mats are seagrass fronds with
#: kelp beds mottled through, sunlit pools on them ("lawn"), knots of kelp ("corrupt"), and kelp hanging off the mats'
#: edges into the green where the Shallows had reef rock (sky_cut's underside).
KELP_SHEET = dict(SHALLOWS_SHEET)
KELP_SHEET.update({
    # the canopy on Kyle's KT1: frond mats underfoot, bladder mats through them, sunpools as the speckle
    "av_forest_floor":   _sg("kf_canopy_fronds"),
    "av_forest_grass":   _sg("kf_canopy_bladders"),
    "av_fern_floor":     _sg("kf_canopy_fronds", 0.3),
    "av_root_earth":     _sg("kf_canopy_bladders"),
    "av_needle_mulch":   _sg("kf_canopy_fronds"),
    "av_bluebell":       _sg("kf_canopy_sunpool"),
    "av_road_centre":    _sg("kf_canopy_bladders"),
    "av_beach":          _sg("kf_canopy_fronds"),
    "av_wet_sand":       _sg("kf_canopy_fronds"),
    "av_road_edge":      _sg("kf_canopy_fronds"),
    "av_cliff_a":        _sg("kf_kelp_wall"),
    "av_cliff_b":        _sg("kf_kelp_wall", 0.2),
    "av_rocky_ground":   _sg("kf_kelp_wall"),
    "av_corrupt_ground": _sg("kf_canopy_bladders"),
})
#: Bellmoor, the Kelp's town (10 Dec 2026): Kyle, "Bellmoor feels hard to see the people with that much green". The
#: canopy's frond mats are too busy to stand people on, so the town is woven kelp litter, darker and quieter, with pale
#: sand for its paths and plazas (lawns), and the fronds only at the mats' edges.
BELLMOOR_SHEET = dict(KELP_SHEET)
BELLMOOR_SHEET.update({
    "av_forest_floor":   _sg("kf_hall_litter"),
    "av_forest_grass":   _sg("dc_garden_sand"),
    "av_fern_floor":     _sg("kf_hall_litter", 0.3),
    "av_root_earth":     _sg("kf_hall_litter"),
    "av_needle_mulch":   _sg("kf_hall_litter"),
    "av_bluebell":       _sg("kf_hall_litter"),
    "av_road_centre":    _sg("dc_garden_sand"),
    "av_road_edge":      _sg("kf_hall_litter"),
    "av_beach":          _sg("kf_canopy_fronds"),
    "av_wet_sand":       _sg("kf_canopy_fronds"),
    "av_corrupt_ground": _sg("kf_canopy_fronds"),
})
#: The Kelp Halls: litter-and-sand floors, threads of light through them, and the kelp walls on Kyle's KT1
HALLS_SHEET = dict(KELP_SHEET)
HALLS_SHEET.update({
    "av_forest_floor":   _sg("kf_hall_litter"),
    "av_forest_grass":   _sg("kf_hall_lightfall"),
    "av_fern_floor":     _sg("kf_hall_litter", 0.3),
    "av_root_earth":     _sg("kf_hall_litter"),
    "av_needle_mulch":   _sg("kf_hall_litter"),
    "av_bluebell":       _sg("kf_hall_lightfall"),
    "av_road_centre":    _sg("kf_hall_litter"),
    "av_beach":          _sg("kf_hall_litter"),
    "av_wet_sand":       _sg("kf_hall_litter"),
    "av_road_edge":      _sg("kf_hall_litter"),
    "av_corrupt_ground": _sg("kf_hall_lightfall"),
})
#: The Deep Coral on Kyle's CT1 (10 Dec 2026), one sheet a map. The Reef Wall: ledge rock and coral rubble underfoot,
#: living coral crusting the ledges ("burned"), reef sand on the lawns and the trails.
CORAL_SHEET = dict(SHALLOWS_SHEET)
CORAL_SHEET.update({
    "av_forest_floor":   _sg("dc_ledge_rock"),
    "av_forest_grass":   _sg("dc_reef_sand"),
    "av_fern_floor":     _sg("dc_coral_rubble", 0.3),
    "av_root_earth":     _sg("dc_coral_rubble"),
    "av_needle_mulch":   _sg("dc_coral_rubble"),
    "av_bluebell":       _sg("dc_living_coral"),
    "av_road_centre":    _sg("dc_reef_sand"),
    "av_road_edge":      _sg("dc_coral_rubble"),
    "av_beach":          _sg("dc_reef_sand"),
    "av_wet_sand":       _sg("dc_reef_sand"),
    "av_cliff_a":        _sg("dc_ledge_rock"),
    "av_cliff_b":        _sg("dc_ledge_rock", 0.2),
    "av_rocky_ground":   _sg("dc_ledge_rock"),
    "av_corrupt_ground": _sg("dc_reef_sand"),
    "av_burned_forest":  _sg("dc_living_coral"),
    "av_scorched":       _sg("dc_living_coral"),
})
#: The Coral Gardens: the glowing meadow underfoot, garden sand on the lawns and paths, the planted beds ("burned"),
#: and the Oaren's old paving for the trails' edges
GARDENS_SHEET = dict(CORAL_SHEET)
GARDENS_SHEET.update({
    "av_forest_floor":   _sg("dc_glow_meadow"),
    "av_forest_grass":   _sg("dc_garden_sand"),
    "av_fern_floor":     _sg("dc_glow_meadow", 0.3),
    "av_root_earth":     _sg("dc_garden_sand"),
    "av_needle_mulch":   _sg("dc_glow_meadow"),
    "av_bluebell":       _sg("dc_garden_bed"),
    "av_road_centre":    _sg("dc_old_paving"),
    "av_road_edge":      _sg("dc_garden_sand"),
    "av_beach":          _sg("dc_garden_sand"),
    "av_wet_sand":       _sg("dc_garden_sand"),
    "av_corrupt_ground": _sg("dc_garden_sand"),
    "av_burned_forest":  _sg("dc_garden_bed"),
    "av_scorched":       _sg("dc_garden_bed"),
})
#: The Brine Marches: the Court's trampled silt, black coral crusting the plain ("burned"), the causeways for the roads
#: and bleached coral where the plain's dying
MARCHES_SHEET = dict(CORAL_SHEET)
MARCHES_SHEET.update({
    "av_forest_floor":   _sg("dc_court_silt"),
    "av_forest_grass":   _sg("dc_court_silt"),
    "av_fern_floor":     _sg("dc_court_silt", 0.3),
    "av_root_earth":     _sg("dc_court_silt"),
    "av_needle_mulch":   _sg("dc_court_silt"),
    "av_bluebell":       _sg("dc_bleached_coral"),
    "av_road_centre":    _sg("dc_causeway"),
    "av_road_edge":      _sg("dc_court_silt"),
    "av_beach":          _sg("dc_court_silt"),
    "av_wet_sand":       _sg("dc_court_silt"),
    "av_cliff_a":        _sg("dc_black_coral"),
    "av_cliff_b":        _sg("dc_black_coral", 0.2),
    "av_rocky_ground":   _sg("dc_black_coral"),
    "av_corrupt_ground": _sg("dc_bleached_coral"),
    "av_burned_forest":  _sg("dc_black_coral"),
    "av_scorched":       _sg("dc_black_coral"),
})
#: Tidelight, the Oaren's city (10 Dec 2026): calm garden sand underfoot so the people stand out, the Oaren's old pale
#: paving for the streets and the squares (lawns), planted beds round the terraces ("burned")
TIDELIGHT_SHEET = dict(GARDENS_SHEET)
TIDELIGHT_SHEET.update({
    "av_forest_floor":   _sg("dc_garden_sand"),
    "av_forest_grass":   _sg("dc_old_paving"),
    "av_fern_floor":     _sg("dc_garden_sand", 0.3),
    "av_root_earth":     _sg("dc_garden_sand"),
    "av_needle_mulch":   _sg("dc_garden_sand"),
    "av_bluebell":       _sg("dc_garden_sand"),
    "av_road_centre":    _sg("dc_old_paving"),
    "av_road_edge":      _sg("dc_garden_sand"),
    "av_beach":          _sg("dc_reef_sand"),
    "av_wet_sand":       _sg("dc_reef_sand"),
    "av_corrupt_ground": _sg("dc_garden_sand"),
})
#: The Darklight Abyss on Kyle's AT1 (10 Dec 2026). The Glow Plains: glowing silt underfoot, the glow meadow on the
#: lawns, bacterial mats through it, glowing coral rock where the glow's thickest ("burned"), vent ash and tube worms
#: round the vents ("corrupt" and "scorched"), vent basalt for the cliffs and mineral crust for the rocky ground.
ABYSS_SHEET = dict(CORAL_SHEET)
ABYSS_SHEET.update({
    "av_forest_floor":   _sg("ab_glow_silt"),
    "av_forest_grass":   _sg("ab_glow_meadow"),
    "av_fern_floor":     _sg("ab_bacterial_mat", 0.3),
    "av_root_earth":     _sg("ab_bacterial_mat"),
    "av_needle_mulch":   _sg("ab_glow_silt"),
    "av_bluebell":       _sg("ab_glow_meadow"),
    "av_road_centre":    _sg("ab_bacterial_mat"),
    "av_road_edge":      _sg("ab_glow_silt"),
    "av_beach":          _sg("ab_glow_silt"),
    "av_wet_sand":       _sg("ab_glow_silt"),
    "av_cliff_a":        _sg("ab_vent_basalt"),
    "av_cliff_b":        _sg("ab_vent_basalt", 0.2),
    "av_rocky_ground":   _sg("ab_mineral_crust"),
    "av_corrupt_ground": _sg("ab_vent_ash"),
    "av_burned_forest":  _sg("ab_glow_coral_rock"),
    "av_scorched":       _sg("ab_tube_worm_bed"),
})
#: The Lantern Trench: cold pale trench rock, whisper silt on the trails and drifts, the last glow on the upper ledges
#: ("burned"), bones in the ooze ("scorched"), and the Oaren's old paving on the Lantern Floor (the speckle patch)
TRENCH_SHEET = dict(ABYSS_SHEET)
TRENCH_SHEET.update({
    "av_forest_floor":   _sg("ab_trench_rock"),
    "av_forest_grass":   _sg("ab_whisper_silt"),
    "av_fern_floor":     _sg("ab_trench_rock", 0.3),
    "av_root_earth":     _sg("ab_whisper_silt"),
    "av_needle_mulch":   _sg("ab_trench_rock"),
    "av_bluebell":       _sg("ab_oaren_paving"),
    "av_road_centre":    _sg("ab_whisper_silt"),
    "av_road_edge":      _sg("ab_trench_rock"),
    "av_beach":          _sg("ab_trench_rock"),
    "av_wet_sand":       _sg("ab_trench_rock"),
    "av_cliff_a":        _sg("ab_trench_rock"),
    "av_cliff_b":        _sg("ab_trench_rock", 0.2),
    "av_rocky_ground":   _sg("ab_trench_rock"),
    "av_corrupt_ground": _sg("ab_whisper_silt"),
    "av_burned_forest":  _sg("ab_glow_coral_rock"),
    "av_scorched":       _sg("ab_bone_ooze"),
})
#: Lastglow, the Oaren's vigil (10 Dec 2026): calm trench rock underfoot so the people stand out, the Oaren's old pale
#: paving for the Watchfire's ring and the squares (lawns), the last glow at the ring's edges ("burned")
LASTGLOW_SHEET = dict(TRENCH_SHEET)
LASTGLOW_SHEET.update({
    "av_forest_floor":   _sg("ab_trench_rock"),
    "av_forest_grass":   _sg("ab_oaren_paving"),
    "av_fern_floor":     _sg("ab_trench_rock", 0.3),
    "av_root_earth":     _sg("ab_trench_rock"),
    "av_needle_mulch":   _sg("ab_trench_rock"),
    "av_bluebell":       _sg("ab_trench_rock"),
    "av_road_centre":    _sg("ab_oaren_paving"),
    "av_road_edge":      _sg("ab_trench_rock"),
    "av_burned_forest":  _sg("ab_glow_coral_rock"),
})
#: The Holdfasts, the kelp's floor (9 Dec 2026): dark kelp-rock underfoot with silt through it, silt fields
#: ("corrupt"), the outposts' trampled rubble ("burned"), reef rock for the holdfasts themselves, and the module's TINT
#: takes the light away.
HOLDFAST_SHEET = dict(KELP_SHEET)
HOLDFAST_SHEET.update({
    "av_forest_floor":   _sg("kf_dark_rock"),
    "av_forest_grass":   _sg("kf_silt"),
    "av_fern_floor":     _sg("kf_dark_rock", 0.3),
    "av_root_earth":     _sg("kf_silt"),
    "av_road_centre":    _sg("kf_silt"),
    "av_road_edge":      _sg("kf_dark_rock"),
    "av_cliff_a":        _sg("kf_holdfast_roots"),
    "av_cliff_b":        _sg("kf_holdfast_roots", 0.2),
    "av_rocky_ground":   _sg("kf_dark_rock"),
    "av_corrupt_ground": _sg("kf_silt"),
    "av_burned_forest":  _sg("kf_holdfast_roots"),
    "av_scorched":       _sg("kf_silt"),
    "av_bluebell":       _sg("kf_silt"),
    "av_needle_mulch":   _sg("kf_dark_rock"),
    "av_beach":          _sg("kf_silt"),
    "av_wet_sand":       _sg("kf_silt"),
})
#: The Lower Boughs (Kyle's sheet W1): bark underfoot, the river and rain pools on the Great Bough, the trunk as the north
#: wall, and the drop (the module's sea field) painted as the jungle canopy far below with haze toward the edges.
LOWER_BOUGHS_SHEET = {
    "av_forest_floor":   _wt("wt_bark_moss"),
    "av_forest_grass":   _wt("wt_bark_leaves"),
    "av_fern_floor":     _wt("wt_bark_ferns"),
    "av_root_earth":     _wt("wt_shade_bark"),
    "av_needle_mulch":   _wt("wt_bark_leaves"),
    "av_bluebell":       _wt("wt_bark_ferns"),
    "av_road_centre":    _wt("wt_branch_bark"),
    "av_road_edge":      _wt("wt_dappled_bark"),
    "av_elven_paving":   _wt("wt_lashed_planks"),
    "av_mossy_cobble":   _wt("wt_lashed_planks"),
    "av_plaza_stone":    _wt("wt_lashed_planks"),
    "av_rocky_ground":   _wt("wt_leaf_mat"),
    "av_stream_bed":     _wt("wt_dappled_bark"),
    "av_lake_mud":       _wt("wt_shade_bark"),
    "av_lake_shallow":   _wt("wt_branch_river"),
    "av_lake_deep":      _wt("wt_rain_pool"),
    "av_moon_water":     _wt("wt_rain_pool"),
    "av_moon_deep":      _wt("wt_rain_pool"),
    "av_moon_rim":       _wt("wt_shade_bark"),
    "av_cliff_a":        _wt("wt_trunk_wall"),
    "av_cliff_b":        _wt("wt_trunk_moss_wall"),
    "av_canopy":         _wt("wt_bark_moss", extra="canopy"),
    "av_beach":          _wt("wt_bark_leaves"),
    "av_wet_sand":       _wt("wt_shade_bark"),
    "av_sea_shallow":    _wt("wt_drop_canopy"),
    "av_sea_deep":       _wt("wt_drop_canopy"),
    "av_scorched":       _wt("wt_shade_bark"),
    "av_burned_forest":  _wt("wt_shade_bark"),
    "av_fel_earth":      _wt("wt_sap_seep"),
    "av_corrupt_ground": _wt("wt_dappled_bark"),
    "av_satyr_earth":    _wt("wt_shade_bark"),
}
#: Mossroof (sheet W1): the Lower Boughs' village as its own map, the tier's own bark, planks and canopy drop.
MOSSROOF_SHEET = dict(LOWER_BOUGHS_SHEET)
#: The Middle Boughs (Kyle's sheet W1): lichen bark and moss on the boughs, the rot as the "corrupt" patches with its
#: mushrooms as the "fel" speckle, sap blight as the "burned" ones, harpy litter as the "bluebell" ones, the first
#: climbers' stone as paving, lashed planks on the bridges (the "plaza" layer), the trunk as the west wall, and the drop
#: as mist, the canopy gone below it.
MIDDLE_BOUGHS_SHEET = {
    "av_forest_floor":   _wt("wt_lichen_bark"),
    "av_forest_grass":   _wt("wt_bark_moss"),
    "av_fern_floor":     _wt("wt_lichen_bark"),
    "av_root_earth":     _wt("wt_shade_bark"),
    "av_needle_mulch":   _wt("wt_bark_leaves"),
    "av_bluebell":       _wt("wt_nest_litter"),
    "av_road_centre":    _wt("wt_branch_bark"),
    "av_road_edge":      _wt("wt_carved_bark"),
    "av_elven_paving":   _wt("wt_city_stone"),
    "av_mossy_cobble":   _wt("wt_city_stone"),
    "av_plaza_stone":    _wt("wt_lashed_planks"),
    "av_rocky_ground":   _wt("wt_shade_bark"),
    "av_stream_bed":     _wt("wt_shade_bark"),
    "av_lake_mud":       _wt("wt_shade_bark"),
    "av_lake_shallow":   _wt("wt_rain_pool"),
    "av_lake_deep":      _wt("wt_rain_pool"),
    "av_moon_water":     _wt("wt_rain_pool"),
    "av_moon_deep":      _wt("wt_rain_pool"),
    "av_moon_rim":       _wt("wt_shade_bark"),
    "av_cliff_a":        _wt("wt_trunk_wall"),
    "av_cliff_b":        _wt("wt_trunk_moss_wall"),
    "av_canopy":         _wt("wt_bark_moss", extra="canopy"),
    "av_beach":          _wt("wt_lichen_bark"),
    "av_wet_sand":       _wt("wt_shade_bark"),
    "av_sea_shallow":    _wt("wt_drop_mist"),
    "av_sea_deep":       _wt("wt_drop_mist"),
    "av_scorched":       _wt("wt_sap_seep"),
    "av_burned_forest":  _wt("wt_sap_seep"),
    "av_fel_earth":      _wt("wt_rot_mushrooms"),
    "av_corrupt_ground": _wt("wt_rot_bark"),
    "av_satyr_earth":    _wt("wt_shade_bark"),
}
#: Heartwatch (sheet W1): the Middle Boughs' hold as its own map, the tier's own lichen bark, climbers' stone and mist.
HEARTWATCH_SHEET = dict(MIDDLE_BOUGHS_SHEET)
#: The Upper Boughs (Kyle's sheets W1 and SK): pale wind-scoured bark, lichen, storm-black bark where the lightning
#: struck ("burned"), the wind-stripped tips ("corrupt"), gold where the light first comes down from above ("bluebell"),
#: lashed planks on the skiff's deck and the rope walk ("plaza"), the trunk as the column in the middle, and the drop as
#: the tops of the clouds, close below.
def _cs(name, off=0.5, rec=None, extra=None):
    return (_WT.parent.parent / "caelora/ground" / f"{name}.png", off, rec, extra)


def _sk(name, off=0.5, rec=None, extra=None):
    return (_WT.parent.parent / "sky/ground" / f"{name}.png", off, rec, extra)


def any_tile(rel, off=0.5, rec=None, extra=None):
    """Any tile in assets/tiles by its path there (no extension): for the maps that borrow from other zones' sets."""
    return (_WT.parent.parent / f"{rel}.png", off, rec, extra)


def _ud(name, off=0.5, rec=None, extra=None):
    return (_WT.parent.parent / "underdark/materials" / f"{name}.png", off, rec, extra)


UPPER_BOUGHS_SHEET = {
    "av_forest_floor":   _wt("wt_wind_bark"),
    "av_forest_grass":   _wt("wt_lichen_bark"),
    "av_fern_floor":     _wt("wt_wind_bark"),
    "av_root_earth":     _wt("wt_wind_bark"),
    "av_needle_mulch":   _wt("wt_lichen_bark"),
    "av_bluebell":       _sk("sk_gold_leaves"),
    "av_road_centre":    _wt("wt_branch_bark"),
    "av_road_edge":      _wt("wt_carved_bark"),
    "av_elven_paving":   _wt("wt_lashed_planks"),
    "av_mossy_cobble":   _wt("wt_lashed_planks"),
    "av_plaza_stone":    _wt("wt_lashed_planks"),
    "av_rocky_ground":   _wt("wt_lichen_bark"),
    "av_stream_bed":     _wt("wt_wind_bark"),
    "av_lake_mud":       _wt("wt_wind_bark"),
    "av_lake_shallow":   _wt("wt_rain_pool"),
    "av_lake_deep":      _wt("wt_rain_pool"),
    "av_moon_water":     _wt("wt_rain_pool"),
    "av_moon_deep":      _wt("wt_rain_pool"),
    "av_moon_rim":       _wt("wt_wind_bark"),
    "av_cliff_a":        _wt("wt_high_trunk_wall"),
    "av_cliff_b":        _wt("wt_high_trunk_wall"),
    "av_canopy":         _wt("wt_wind_bark", extra="canopy"),
    "av_beach":          _wt("wt_wind_bark"),
    "av_wet_sand":       _wt("wt_lichen_bark"),
    "av_sea_shallow":    _sk("sk_cloud_sun"),
    "av_sea_deep":       _sk("sk_cloud_solid"),
    "av_scorched":       _wt("wt_scorched_bark"),
    "av_burned_forest":  _wt("wt_storm_bark"),
    "av_fel_earth":      _sk("sk_gold_tips"),
    "av_corrupt_ground": _wt("wt_wind_bark"),
    "av_satyr_earth":    _wt("wt_wind_bark"),
}
#: Highrest (sheets W1 and SK): the Upper Boughs' camp as its own map, the tier's own wind-scoured bark, planks and cloud.
HIGHREST_SHEET = dict(UPPER_BOUGHS_SHEET)
#: The Cloudbreak (sheets W1 and SK): wind-scoured bark on the last branches, hung with fog low down ("corrupt") and lit
#: gold near the top ("bluebell"), the rope ladders' rungs ("plaza"), the chamber's heartwood floor ("paved"), the old
#: stone wall the mural is painted on (the cliff), and cloud all round, thick enough that the drop doesn't show.
CLOUDBREAK_SHEET = dict(UPPER_BOUGHS_SHEET)
CLOUDBREAK_SHEET.update({
    "av_corrupt_ground": _sk("sk_cloud_moss"),
    "av_fel_earth":      _sk("sk_cloud_moss"),
    "av_bluebell":       _sk("sk_crown_bark"),
    "av_elven_paving":   _wt("wt_heartwood_floor"),
    "av_mossy_cobble":   _wt("wt_heartwood_floor"),
    "av_cliff_a":        _sk("sk_ancient_wall"),
    "av_cliff_b":        _sk("sk_ancient_wall_vines"),
    "av_sea_shallow":    _sk("sk_cloud_solid"),
    "av_sea_deep":       _sk("sk_cloud_solid"),
})
#: The Great Settlement (Kyle's sheet W1, the city row): heartwood floors and market planks on the platforms, the Rise's
#: stone, the Trades' red clay yards, carved bark between the Lantern Ward's homes, the trunk as the north wall, and the
#: hollow inside the tree (the module's sea field) painted as lantern-lit depths with the lower tiers far below.
GREAT_SETTLEMENT_SHEET = {
    "av_forest_floor":   _wt("wt_market_planks"),
    "av_forest_grass":   _wt("wt_heartwood_floor"),
    "av_fern_floor":     _wt("wt_heartwood_floor"),
    "av_root_earth":     _wt("wt_carved_bark"),
    "av_needle_mulch":   _wt("wt_market_planks"),
    "av_bluebell":       _wt("wt_garden_soil"),
    "av_road_centre":    _wt("wt_city_stone"),
    "av_road_edge":      _wt("wt_market_planks"),
    "av_elven_paving":   _wt("wt_city_plaza"),
    "av_mossy_cobble":   _wt("wt_city_stone"),
    "av_plaza_stone":    _wt("wt_city_plaza"),
    "av_rocky_ground":   _wt("wt_lashed_planks"),
    "av_stream_bed":     _wt("wt_city_stone"),
    "av_lake_mud":       _wt("wt_city_stone"),
    "av_lake_shallow":   _wt("wt_city_pool"),
    "av_lake_deep":      _wt("wt_city_pool"),
    "av_moon_water":     _wt("wt_city_pool"),
    "av_moon_deep":      _wt("wt_city_pool"),
    "av_moon_rim":       _wt("wt_city_stone"),
    "av_cliff_a":        _wt("wt_trunk_wall"),
    "av_cliff_b":        _wt("wt_trunk_moss_wall"),
    "av_canopy":         _wt("wt_heartwood_floor", extra="canopy"),
    "av_beach":          _wt("wt_lashed_planks"),
    "av_wet_sand":       _wt("wt_carved_bark"),
    "av_sea_shallow":    _wt("wt_drop_lanterns"),
    "av_sea_deep":       _wt("wt_drop_lanterns"),
    "av_scorched":       _wt("wt_red_clay"),
    "av_burned_forest":  _wt("wt_red_clay"),
    "av_fel_earth":      _wt("wt_sap_seep"),
    "av_corrupt_ground": _wt("wt_carved_bark"),
    "av_satyr_earth":    _wt("wt_carved_bark"),
}
#: The Sunward Crown (Kyle's sheets SK1-SK19): the first sky map. Gold grass and gold moss on the crown's canopy, gold
#: roots and fallen gold leaves, gold flowers ("bluebell"), white stone and old slabs on the stones, the seal and the
#: Ascendancy's decks ("paved"), deck planks on the chains ("plaza"), dew pools; the walkable cloud of the shelf
#: ("satyr", from the module's satyr_field) and the Stormbank's dark cloud ("burned"); and the islands' undersides for
#: the rock under every edge that isn't cloud (tools/bake_ashenvale.sky_cut: the drop itself is cut out).
CROWN_SHEET = {
    "av_forest_floor":   _sk("sk_gold_grass"),
    "av_forest_grass":   _sk("sk_gold_grass"),
    "av_fern_floor":     _sk("sk_gold_moss"),
    "av_root_earth":     _sk("sk_gold_roots"),
    "av_needle_mulch":   _sk("sk_gold_leaves"),
    "av_bluebell":       _sk("sk_gold_flowers"),
    "av_road_centre":    _sk("sk_pale_path"),
    "av_road_edge":      _sk("sk_crown_bark"),
    "av_elven_paving":   _sk("sk_white_stone"),
    "av_mossy_cobble":   _sk("sk_ancient_slabs"),
    "av_plaza_stone":    _sk("sk_deck_planks"),
    "av_rocky_ground":   _sk("sk_gold_roots"),
    "av_stream_bed":     _sk("sk_falls_rocks"),
    "av_lake_mud":       _sk("sk_lake_sand"),
    "av_lake_shallow":   _sk("sk_sky_pool"),
    "av_lake_deep":      _sk("sk_lake_deep"),
    "av_moon_water":     _sk("sk_sky_pool"),
    "av_moon_deep":      _sk("sk_lake_deep"),
    "av_moon_rim":       _sk("sk_lake_sand"),
    "av_cliff_a":        _sk("sk_island_underside"),
    "av_cliff_b":        _sk("sk_island_cliff"),
    "av_canopy":         _sk("sk_gold_leaves", extra="canopy"),
    "av_beach":          _sk("sk_gold_leaves"),
    "av_wet_sand":       _sk("sk_gold_roots"),
    "av_sea_shallow":    _sk("sk_cloud_sun"),
    "av_sea_deep":       _sk("sk_cloud_sun"),
    "av_scorched":       _sk("sk_cloud_storm"),
    "av_burned_forest":  _sk("sk_cloud_storm"),
    "av_fel_earth":      _sk("sk_gold_tips"),
    "av_corrupt_ground": _sk("sk_crown_bark"),
    "av_satyr_earth":    _sk("sk_cloud_solid"),
}
#: Spearhold (sheets SK and WT): the trolls' war camp at the back of the crown, the Crown's own gold canopy (CROWN_SHEET)
#: with the tree's deck planks on the way in ("plaza").
SPEARHOLD_SHEET = dict(CROWN_SHEET)
#: Lenswatch (sheets SK): the survey's anchored island. Bare island rock with gold grass where it's caught soil, white
#: stone where the camp is paved ("paved"), pale deck on the gangways and the ship ("plaza"), the court's pools, and
#: the rock underside hanging below (sky_cut).
LENSWATCH_SHEET = dict(CROWN_SHEET)
LENSWATCH_SHEET.update({
    "av_forest_floor":   _sk("sk_island_rock"),
    "av_root_earth":     _sk("sk_island_rock"),
    "av_rocky_ground":   _sk("sk_island_rock"),
    "av_needle_mulch":   _sk("sk_gold_moss"),
    "av_beach":          _sk("sk_island_rock"),
    "av_wet_sand":       _sk("sk_island_rock"),
    "av_road_centre":    _sk("sk_white_stone"),
    "av_road_edge":      _sk("sk_island_rock"),
    "av_plaza_stone":    _sk("sk_deck_pale"),
})
#: The Celestial Expanse (sheets SK): the open day sky. Spring and dew grass on the islands with wind-grass, clover and
#: sky-flower meadows ("bluebell"), island rock at the rims where the soil runs out ("beach"), ruin moss on the
#: Orbiting Ruins ("corrupt"), rubble at the Silent Forge and the Golem Fields ("burned"), cobbled trails, the river and
#: its pools, old stone spans ("plaza"), and walkable cloud on the Whale Shallows ("satyr").
EXPANSE_SHEET = dict(CROWN_SHEET)
EXPANSE_SHEET.update({
    "av_forest_floor":   _sk("sk_spring_grass"),
    "av_forest_grass":   _sk("sk_dew_grass"),
    "av_fern_floor":     _sk("sk_wind_grass"),
    "av_root_earth":     _sk("sk_dew_grass"),
    "av_needle_mulch":   _sk("sk_clover"),
    "av_bluebell":       _sk("sk_skyflower_meadow"),
    "av_road_centre":    _sk("sk_cobble_path"),
    "av_road_edge":      _sk("sk_turf_stones"),
    "av_elven_paving":   _sk("sk_ancient_slabs"),
    "av_mossy_cobble":   _sk("sk_ruin_moss"),
    "av_plaza_stone":    _sk("sk_ancient_slabs"),
    "av_rocky_ground":   _sk("sk_wind_grass"),
    "av_stream_bed":     _sk("sk_falls_rocks"),
    "av_lake_mud":       _sk("sk_clover"),
    "av_lake_shallow":   _sk("sk_river_shallows"),
    "av_lake_deep":      _sk("sk_river"),
    "av_moon_rim":       _sk("sk_island_rock"),
    "av_canopy":         _sk("sk_spring_grass", extra="canopy"),
    "av_beach":          _sk("sk_island_rock"),
    "av_wet_sand":       _sk("sk_island_rock"),
    "av_scorched":       _sk("sk_ruin_rubble"),
    "av_burned_forest":  _sk("sk_ruin_rubble"),
    "av_corrupt_ground": _sk("sk_ruin_moss"),
    "av_fel_earth":      _sk("sk_crystal_sand"),
})
#: Halcyon Rest (sheets SK): the Expanse's town. The Expanse's spring grass and sky-flowers in the garden beds, white
#: stone where the Rest is paved (the road and "paved"), pale deck on the gangway, the planks and the light bridge
#: ("plaza"), and the pools.
#: The White Expanse (claude/white_expanse_brief.md, sheets SK and AE until the CS sheets land): pale gold meadows and
#: white stone. Gold grass and spring grass on the islands, gold flowers and blossom grass on the meadows ("bluebell"),
#: clover in the grass ("needle"), crystal grass on the Glasswater Terraces and round the Stillworks
#: ("corrupt"), rubble at the Fallen Arches ("burned"), white stone on the paths and terraces, old slabs on the bridges
#: ("plaza"), the shallow stream and its pools.
WHITE_EXPANSE_SHEET = dict(EXPANSE_SHEET)
WHITE_EXPANSE_SHEET.update({
    "av_forest_floor":   _sk("sk_orchard_grass"),
    "av_forest_grass":   _cs("cs_gold_grassland"),
    "av_fern_floor":     _sk("sk_wind_grass"),
    "av_root_earth":     _sk("sk_dew_grass"),
    "av_needle_mulch":   _sk("sk_clover"),
    "av_bluebell":       _cs("cs_flower_meadow"),
    "av_road_centre":    _sk("sk_cobble_path"),
    "av_road_edge":      _sk("sk_turf_stones"),
    "av_elven_paving":   _cs("cs_terrace_paving"),
    "av_plaza_stone":    _cs("cs_old_bridge_deck"),
    "av_mossy_cobble":   _cs("cs_mossy_courtyard"),
    "av_corrupt_ground": _cs("cs_crystal_grass"),
    "av_fel_earth":      _sk("sk_crystal_veins"),
    "av_scorched":       _cs("cs_marble_rubble"),
    "av_burned_forest":  _cs("cs_marble_rubble"),
    "av_lake_mud":       _sk("sk_lake_sand"),
    "av_lake_shallow":   _cs("cs_pebble_stream"),
    "av_lake_deep":      _sk("sk_lake_deep"),
    "av_canopy":         _sk("sk_gold_grass", extra="canopy"),
})
#: Lumen Reach, the Expanse's town: white stone through the streets, pale deck on the bridges, gold grass between
LUMEN_REACH_SHEET = dict(WHITE_EXPANSE_SHEET)
LUMEN_REACH_SHEET.update({
    "av_forest_floor":   _sk("sk_dew_grass"),
    "av_forest_grass":   _sk("sk_spring_grass"),
    "av_fern_floor":     _sk("sk_clover"),
    "av_root_earth":     _sk("sk_orchard_grass"),
    "av_bluebell":       _cs("cs_flowerbed"),
    "av_road_centre":    _cs("cs_plaza_cobbles"),
    "av_elven_paving":   _cs("cs_market_flags"),
    "av_road_edge":      _cs("cs_stepping_stones"),
    "av_plaza_stone":    _sk("sk_deck_pale"),
})
#: The Shattered Reaches (docs/shattered_reaches_brief.md, CS1 rows 3 and the CS12 redos): storm-flattened grass and
#: rain-dark stone on the islands, lichen on the rocks ("needle"), the wet storm grass on the meadows ("bluebell"),
#: crystal grit round the pylons ("corrupt"), scorched stone on the Stormreach and rubble in Lowmere ("burned"), cracked
#: ivory paving on the paths and the old bridge deck on the spans ("plaza"), rain pools.
SHATTERED_REACHES_SHEET = dict(WHITE_EXPANSE_SHEET)
SHATTERED_REACHES_SHEET.update({
    "av_forest_floor":   _cs("cs_storm_grass"),
    "av_forest_grass":   _cs("cs_storm_wet_grass"),
    "av_fern_floor":     _sk("sk_wind_grass"),
    "av_root_earth":     _cs("cs_cracked_mud"),
    "av_needle_mulch":   _cs("cs_lichen_stone"),
    "av_bluebell":       _cs("cs_storm_wet_grass"),
    "av_road_centre":    _cs("cs_paving_cracked"),
    "av_road_edge":      _cs("cs_fissured_rock"),
    "av_elven_paving":   _cs("cs_abandoned_marble"),
    "av_plaza_stone":    _cs("cs_old_bridge_deck"),
    "av_mossy_cobble":   _cs("cs_overgrown_paving"),
    "av_corrupt_ground": _cs("cs_crystal_grass"),
    "av_fel_earth":      _sk("sk_crystal_veins"),
    "av_scorched":       _cs("cs_scorched_stone"),
    "av_burned_forest":  _cs("cs_marble_rubble"),
    "av_lake_mud":       _cs("cs_cracked_mud"),
    "av_lake_shallow":   _cs("cs_pebble_stream"),
    "av_canopy":         _cs("cs_storm_grass", extra="canopy"),
})
#: Anchorhold, the Reaches' refugee camp: trodden camp floor and straw between the longhouses, the fort's yard of packed
#: sand and stone on the lanes, cracked ivory paving in the fort's courts, the ramp's old deck
ANCHORHOLD_SHEET = dict(SHATTERED_REACHES_SHEET)
ANCHORHOLD_SHEET.update({
    "av_forest_floor":   _cs("cs_storm_grass"),
    "av_forest_grass":   _cs("cs_camp_straw"),
    "av_fern_floor":     _cs("cs_camp_floor"),
    "av_root_earth":     _cs("cs_cracked_mud"),
    "av_bluebell":       _cs("cs_storm_wet_grass"),
    "av_road_centre":    _cs("cs_garrison_yard"),
    "av_road_edge":      _cs("cs_camp_floor"),
    "av_elven_paving":   _cs("cs_paving_cracked"),
    "av_plaza_stone":    _cs("cs_old_bridge_deck"),
    "av_scorched":       _cs("cs_marble_rubble"),
    "av_burned_forest":  _cs("cs_marble_rubble"),
})
#: The Gilded Canopy (docs/gilded_canopy_brief.md, CS1 row 4): a forest floor of fallen gold leaves, emerald moss with gold
#: flowers under the trees ("needle"), golden petals on the meadows ("bluebell"), root tangle where the Rootward breaks the
#: surface ("corrupt"), the Felling Camp's churned amber litter ("burned"), pale planks on the paths and the branch
#: bridges' own bark ("plaza"), the turquoise pools
GILDED_CANOPY_SHEET = dict(WHITE_EXPANSE_SHEET)
GILDED_CANOPY_SHEET.update({
    "av_forest_floor":   _cs("cs_gold_leaf_floor"),
    "av_forest_grass":   _cs("cs_emerald_moss"),
    "av_fern_floor":     _cs("cs_fern_floor"),
    "av_root_earth":     _cs("cs_petal_earth"),
    "av_needle_mulch":   _cs("cs_gold_moss_flowers"),
    "av_bluebell":       _cs("cs_petal_earth"),
    "av_road_centre":    _cs("cs_plank_walk"),
    "av_road_edge":      _cs("cs_amber_litter"),
    "av_elven_paving":   _cs("cs_mossy_courtyard"),
    "av_plaza_stone":    _cs("cs_wall_gold_bark"),
    "av_mossy_cobble":   _cs("cs_mossy_courtyard"),
    "av_corrupt_ground": _cs("cs_root_tangle"),
    "av_scorched":       _cs("cs_amber_litter"),
    "av_burned_forest":  _cs("cs_amber_litter"),
    "av_lake_mud":       _cs("cs_emerald_moss"),
    "av_lake_shallow":   _cs("cs_turquoise_pool"),
    "av_canopy":         _cs("cs_gold_leaf_floor", extra="canopy"),
    # the islands' faces and undersides are the trees' own wood now the drop is forest, not cloud (Kyle, 28 Nov 2026:
    # "layers of trees"): White Expanse stone under a golden bough read as a pale rim floating over the crowns
    "av_cliff_a":        _cs("cs_wall_gold_bark"),
    "av_cliff_b":        _cs("cs_root_tangle"),
    # and the islands' rims: bark and roots where the Expanse had white island rock round every edge
    "av_beach":          _cs("cs_root_tangle"),
    "av_wet_sand":       _cs("cs_wall_gold_bark"),
    "av_moon_rim":       _cs("cs_root_tangle"),
})
#: The Lenswold (docs/lenswold_brief.md): clipped lawns on the terraces (no lattice turf: Kyle doesn't want a visible
#: repeating pattern in the ground), white-marble terrace paving
#: and white avenues on the climb, flower beds in the gardens ("bluebell"), Gnawer slime coming over the platforms'
#: edges ("corrupt"), lab rubble on the Specimen Steps ("burned"), crystal-glass light bridges ("plaza"), the terrace
#: walls and the island faces white marble
LENSWOLD_SHEET = dict(WHITE_EXPANSE_SHEET)
LENSWOLD_SHEET.update({
    "av_forest_floor":   _cs("cs_manicured_turf"),
    "av_forest_grass":   _sk("sk_spring_grass"),
    "av_fern_floor":     _sk("sk_dew_grass"),
    "av_root_earth":     _sk("sk_orchard_grass"),
    "av_needle_mulch":   _sk("sk_clover"),
    "av_bluebell":       _cs("cs_flowerbed"),
    "av_road_centre":    _cs("cs_white_avenue"),
    "av_road_edge":      _cs("cs_white_gravel"),
    "av_elven_paving":   _cs("cs_terrace_paving"),
    "av_plaza_stone":    _sk("sk_crystal_glass"),
    "av_mossy_cobble":   _cs("cs_terrace_paving"),
    "av_corrupt_ground": _cs("cs_gnawer_slime"),
    "av_fel_earth":      _cs("cs_chewed_crystal"),
    "av_scorched":       _cs("cs_marble_rubble"),
    "av_burned_forest":  _cs("cs_marble_rubble"),
    "av_lake_mud":       _cs("cs_pool_stone"),
    "av_lake_shallow":   _cs("cs_crystal_canal"),
    "av_canopy":         _cs("cs_manicured_turf", extra="canopy"),
    "av_cliff_a":        _cs("cs_wall_white_marble"),
    "av_cliff_b":        _cs("cs_wall_ruined_marble"),
})
#: The Crownlands (docs/crownlands_brief.md): the heartlands round Aurelion, WARM where the Lenswold is cool (Kyle, 29
#: Nov 2026: "crownlands looks to similar to lenswold"). No white marble, no clipped lawns: honey-gold grassland and
#: poppies, the Sun Road in warm sandstone with travertine at the plazas (no emblem tiles: Kyle doesn't want a repeating
#: motif in the ground), turquoise
#: canals, gold-leaf litter under the gold trees, the Bastide's trampled yard, gold palace stone on the island faces
CROWNLANDS_SHEET = dict(WHITE_EXPANSE_SHEET)
CROWNLANDS_SHEET.update({
    "av_forest_floor":   _cs("cs_gold_grassland"),
    "av_forest_grass":   _cs("cs_poppy_grassland"),
    "av_fern_floor":     _cs("cs_gold_moss_flowers"),
    "av_root_earth":     _cs("cs_gold_grassland"),
    "av_needle_mulch":   _cs("cs_gold_sand"),
    "av_bluebell":       _cs("cs_poppy_grassland"),
    "av_road_centre":    _cs("cs_sandstone_paving"),
    "av_road_edge":      _cs("cs_gold_sand"),
    "av_elven_paving":   _cs("cs_travertine"),
    "av_mossy_cobble":   _cs("cs_terrace_paving"),
    "av_plaza_stone":    _cs("cs_old_bridge_deck"),
    "av_corrupt_ground": _cs("cs_gold_leaf_floor"),
    "av_fel_earth":      _cs("cs_gold_leaf_floor"),
    "av_scorched":       _cs("cs_garrison_yard"),
    "av_burned_forest":  _cs("cs_garrison_yard"),
    "av_lake_mud":       _cs("cs_travertine"),
    "av_lake_shallow":   _cs("cs_turquoise_pool"),
    "av_canopy":         _cs("cs_gold_grassland", extra="canopy"),
    "av_cliff_a":        _cs("cs_wall_palace_gold"),
    "av_cliff_b":        _cs("cs_wall_plaster_gold"),
})
#: The Tilting Fields (project doc claude/caelora_24_48_brief.md): Aurelion's farmland, a green-and-gold patchwork
#: where the Crownlands are all honey and the White Expanse is pale. Green pasture under everything, wind grass and
#: clover, ploughed earth and sprouting rows in the plots ("burned"/"scorch" from the map's burned_field), standing
#: grain ("satyr" from its satyr_field), dirt cart roads, cobbles at the gates, and cracked earth down the slides
TILTING_FIELDS_SHEET = dict(WHITE_EXPANSE_SHEET)
TILTING_FIELDS_SHEET.update({
    "av_forest_floor":   _sk("sk_orchard_grass"),
    "av_forest_grass":   _cs("cs_gold_grassland"),
    "av_fern_floor":     _sk("sk_wind_grass"),
    "av_root_earth":     _sk("sk_dew_grass"),
    "av_needle_mulch":   _sk("sk_clover"),
    "av_bluebell":       _cs("cs_flower_meadow"),
    "av_road_centre":    _sk("sk_dirt_trail"),
    "av_road_edge":      _sk("sk_pale_path"),
    "av_elven_paving":   _sk("sk_cobble_path"),
    "av_mossy_cobble":   _cs("cs_terrace_paving"),
    "av_plaza_stone":    _cs("cs_old_bridge_deck"),
    "av_corrupt_ground": _cs("cs_fissure_earth"),
    "av_fel_earth":      _cs("cs_cracked_mud"),
    "av_burned_forest":  _sk("sk_farm_earth"),
    "av_scorched":       _cs("cs_sprout_furrows"),
    "av_satyr_earth":    _cs("cs_gold_grassland"),
    "av_lake_mud":       _sk("sk_lake_sand"),
    "av_lake_shallow":   _cs("cs_pebble_stream"),
    "av_canopy":         _sk("sk_orchard_grass", extra="canopy"),
})
#: The Rootdark (claude/caelora_24_48_brief.md): the underside and the inside of the islands. Woven root mats and root
#: tangle where you walk over the sky, glow moss where the under-folk let it grow ("bluebell"), lashed planks on the
#: paths and rope decking on the bridges ("plaza"), chewed mat round the burrows ("corrupt"), and the rock inside the
#: island dark (the cliffs). Each region's own ground is the map's (EXTRA_MATERIALS in handbuilt_caelora_rootdark).
ROOTDARK_SHEET = dict(WHITE_EXPANSE_SHEET)
ROOTDARK_SHEET.update({
    "av_forest_floor":   _cs("cs_woven_roots"),
    "av_forest_grass":   any_tile("worldtree/ground/wt_root_mat"),
    "av_fern_floor":     _cs("cs_root_tangle"),
    "av_root_earth":     _cs("cs_rootlet_loam"),
    "av_needle_mulch":   _cs("cs_glowspeck_earth"),
    "av_rocky_ground":   _cs("cs_rootlet_loam"),
    "av_bluebell":       _cs("cs_glow_moss"),
    "av_road_centre":    any_tile("worldtree/ground/wt_lashed_planks"),
    "av_road_edge":      _cs("cs_root_tangle"),
    "av_elven_paving":   _cs("cs_rope_decking"),
    "av_mossy_cobble":   any_tile("worldtree/ground/wt_root_moss"),
    "av_plaza_stone":    _cs("cs_rope_decking"),
    "av_corrupt_ground": _cs("cs_gnawer_slime"),
    "av_fel_earth":      _cs("cs_chitin_litter"),
    "av_scorched":       _cs("cs_rot_root"),
    "av_burned_forest":  _cs("cs_rot_root"),
    "av_lake_mud":       _ud("ud_glow_lichen"),
    "av_lake_shallow":   _ud("ud_lumen_shallow"),
    "av_lake_deep":      _ud("ud_lumen_deep"),
    "av_cliff_a":        _ud("ud_rock_wall"),
    "av_cliff_b":        _cs("cs_wet_blue_rock"),
    "av_canopy":         _cs("cs_woven_roots", extra="canopy"),
    "av_beach":          any_tile("worldtree/ground/wt_vine_net"),
    "av_wet_sand":       _cs("cs_root_tangle"),
    "av_moon_rim":       _cs("cs_root_tangle"),
})
#: The Stonefallen (claude/caelora_24_48_brief.md): the giants' islands frozen by the titan's breath. Wind snow and
#: packed snow everywhere, frosted lichen rock, Kharad frost stone on the roads and the giants' paving, iced slabs on
#: the spans ("plaza"), the Frozen Cloud as storm cloud tinted ice-white ("satyr"), the island sides frost-grey rock.
#: The Breath's glacier, the thaw ring and each region's own ground are the map's (EXTRA_MATERIALS).
STONEFALLEN_SHEET = dict(WHITE_EXPANSE_SHEET)
STONEFALLEN_SHEET.update({
    "av_forest_floor":   any_tile("cold_lands/ground/cl_snow_wind"),
    "av_forest_grass":   any_tile("aspen/materials/asp_snow_packed"),
    "av_fern_floor":     any_tile("cold_lands/ground/cl_snow_trampled"),
    "av_root_earth":     any_tile("underdark/materials/ud_snow_pack"),
    "av_needle_mulch":   any_tile("aspen/materials/asp_snow_packed"),
    "av_rocky_ground":   any_tile("cold_lands/ground/cl_scree_snow"),
    "av_bluebell":       _cs("cs_ice_heather"),
    "av_road_centre":    any_tile("sky/ground/kh_frost_stone_clean"),
    "av_road_edge":      any_tile("cold_lands/ground/cl_snow_trampled"),
    "av_elven_paving":   any_tile("sky/ground/kh_frost_stone_clean"),
    "av_mossy_cobble":   _cs("cs_frost_moss"),
    "av_plaza_stone":    any_tile("underdark/materials/ud_ice_floor"),
    "av_corrupt_ground": any_tile("cold_lands/ground/cl_glacier_ice"),
    "av_fel_earth":      any_tile("cold_lands/ground/cl_glacier_ice"),
    "av_scorched":       any_tile("cold_lands/ground/cl_mud_bank"),
    "av_burned_forest":  any_tile("cold_lands/ground/cl_mud_bank"),
    "av_lake_mud":       any_tile("cold_lands/ground/cl_river_ice"),
    "av_lake_shallow":   any_tile("cold_lands/ground/cl_river_ice"),
    "av_lake_deep":      any_tile("cold_lands/ground/cl_icehole_water"),
    "av_cliff_a":        any_tile("cold_lands/ground/cl_stone_frost"),
    "av_cliff_b":        any_tile("cold_lands/ground/cl_lichen_rock_snow"),
    "av_canopy":         any_tile("cold_lands/ground/cl_snow_wind", extra="canopy"),
    "av_beach":          any_tile("cold_lands/ground/cl_stone_frost"),
    "av_wet_sand":       any_tile("cold_lands/ground/cl_stone_frost"),
    "av_moon_rim":       any_tile("cold_lands/ground/cl_stone_frost"),
    "av_satyr_earth":    any_tile("sky/ground/sk_cloud_solid", rec=(200, 0.22, 1.05)),
})
#: The Stormbelt (claude/caelora_24_48_brief.md): islands inside a storm that never stops. Storm grass and rain-flattened
#: grass, wet blue rock and storm rock, puddled mud on the paths, the spans' planks soaked dark ("plaza"), the island
#: sides black with rain. The glass, the pools, the mines' spoil, the Eyewall and the Eye are the map's (EXTRA_MATERIALS).
STORMBELT_SHEET = dict(WHITE_EXPANSE_SHEET)
STORMBELT_SHEET.update({
    "av_forest_floor":   _cs("cs_storm_grass"),
    "av_forest_grass":   _cs("cs_storm_wet_grass"),
    "av_fern_floor":     _sk("sk_rain_grass"),
    "av_root_earth":     _cs("cs_wet_blue_rock"),
    "av_needle_mulch":   _cs("cs_storm_wet_grass"),
    "av_rocky_ground":   _sk("sk_storm_rock"),
    "av_bluebell":       _sk("sk_rain_grass"),
    "av_road_centre":    any_tile("tirisfal/materials/tf_mud_puddles"),
    "av_road_edge":      _cs("cs_wet_stone"),
    "av_elven_paving":   _cs("cs_wet_stone"),
    "av_mossy_cobble":   _cs("cs_wet_stone"),
    "av_plaza_stone":    _sk("sk_deck_planks", rec=(215, 0.15, 0.70)),
    "av_corrupt_ground": _sk("sk_lightning_rock"),
    "av_fel_earth":      _sk("sk_lightning_rock"),
    "av_scorched":       _sk("sk_lightning_rock"),
    "av_burned_forest":  _sk("sk_lightning_rock"),
    "av_lake_mud":       any_tile("tirisfal/materials/tf_mud_puddles"),
    "av_lake_shallow":   _sk("vy_rain_pool_clean"),
    "av_lake_deep":      any_tile("sky/ground/vy_rain_pool_clean", rec=(215, 0.30, 0.65)),
    "av_cliff_a":        _sk("sk_storm_rock"),
    "av_cliff_b":        _cs("cs_wet_blue_rock"),
    "av_canopy":         _cs("cs_storm_grass", extra="canopy"),
    "av_beach":          _sk("sk_storm_rock"),
    "av_wet_sand":       _sk("sk_storm_rock"),
    "av_moon_rim":       _sk("sk_storm_rock"),
})
#: The Veyrward March (claude/caelora_24_48_brief.md): a siege line. Behind the wall, wind-flattened grass and trodden
#: tracks; the rock is storm-grey; the wall-walks and spans are timber decks ("plaza"); the roads are rutted dirt from
#: the carts. The rampart, the trenches, the craters and the Veyr camps are the map's own (EXTRA_MATERIALS).
VEYRWARD_MARCH_SHEET = dict(STORMBELT_SHEET)
VEYRWARD_MARCH_SHEET.update({
    "av_forest_floor":   _sk("sk_rain_grass"),
    "av_forest_grass":   _sk("sk_rain_grass", rec=(70, 0.30, 0.86)),
    "av_fern_floor":     any_tile("plaguelands/ground/pl_grass_ash"),
    "av_root_earth":     any_tile("deadwind/ground/dw_camp_mud", rec=(32, 0.24, 1.28)),
    "av_needle_mulch":   any_tile("plaguelands/ground/pl_grass_ash"),
    "av_rocky_ground":   _sk("vy_storm_rock"),
    "av_bluebell":       _sk("sk_rain_grass"),
    "av_road_centre":    _sk("sk_dirt_trail"),
    "av_road_edge":      any_tile("deadwind/ground/dw_camp_mud", rec=(32, 0.24, 1.28)),
    "av_elven_paving":   any_tile("plaguelands/ground/pl_cobble_road"),
    "av_mossy_cobble":   any_tile("plaguelands/ground/pl_cobble_road"),
    "av_plaza_stone":    _sk("sk_deck_planks", rec=(30, 0.20, 0.80)),
    "av_corrupt_ground": any_tile("azshara/ground/az_scorched"),
    "av_fel_earth":      any_tile("azshara/ground/az_scorched"),
    "av_scorched":       any_tile("azshara/ground/az_scorched"),
    "av_burned_forest":  any_tile("azshara/ground/az_scorched"),
    "av_lake_mud":       any_tile("deadwind/ground/dw_camp_mud", rec=(32, 0.24, 1.28)),
    "av_cliff_a":        _sk("vy_storm_rock"),
    "av_cliff_b":        _sk("vy_spire_rock"),
    "av_canopy":         _sk("sk_rain_grass", extra="canopy"),
    "av_beach":          _sk("vy_storm_rock"),
    "av_wet_sand":       _sk("vy_storm_rock"),
    "av_moon_rim":       _sk("vy_storm_rock"),
})
#: Wardenrise, the March's town: the March's ground; the rampart, the streets, the muster ground and the yards are the
#: map's own (EXTRA_MATERIALS in handbuilt_caelora_wardenrise)
#: the Drydock Reach: working ground. Trodden grass where anything still grows, yard setts for the roads with sawdust
#: at their edges, plank decking on the gantry spans; the yards' own floors are the map's (EXTRA_MATERIALS in
#: handbuilt_caelora_drydock_reach)
DRYDOCK_REACH_SHEET = dict(TILTING_FIELDS_SHEET)
DRYDOCK_REACH_SHEET.update({
    "av_forest_floor":   _sk("sk_wind_grass"),
    "av_forest_grass":   _sk("sk_wind_grass", rec=(78, 0.34, 0.86)),
    "av_fern_floor":     _sk("sk_dew_grass"),
    "av_root_earth":     _sk("sk_farm_earth"),
    "av_needle_mulch":   _sk("sk_wind_grass"),
    "av_bluebell":       _sk("sk_wind_grass"),
    "av_road_centre":    any_tile("underforge/ground/uf_yard_setts"),
    "av_road_edge":      _cs("cs_garrison_yard", rec=(36, 0.42, 1.08)),
    "av_elven_paving":   any_tile("underforge/ground/uf_yard_setts"),
    "av_mossy_cobble":   any_tile("underforge/ground/uf_yard_setts"),
    "av_plaza_stone":    _sk("sk_deck_planks", rec=(30, 0.36, 0.78)),
})
WARDENRISE_SHEET = dict(VEYRWARD_MARCH_SHEET)
#: Rodhaven, the Stormbelt's town: the Stormbelt's wet ground, the canals' water rain-grey; the streets, the quays and
#: the Rodyard's slate are the map's own (EXTRA_MATERIALS in handbuilt_caelora_rodhaven)
RODHAVEN_SHEET = dict(STORMBELT_SHEET)
RODHAVEN_SHEET.update({
    "av_stream_bed":     _cs("cs_wet_stone"),
    "av_lake_shallow":   (AV / "lake_water.png", 0.5, (205, 0.40, 1.15), None),
    "av_lake_deep":      (AV / "lake_water.png", 0.5, (212, 0.50, 0.80), None),
})
#: Kindlewatch, the Stonefallen's town: the Stonefallen's snow, with the ice wall round the camp painted as glacier
#: rather than rock (the cliffs); the temperature rings are the map's own (EXTRA_MATERIALS in handbuilt_caelora_kindlewatch)
KINDLEWATCH_SHEET = dict(STONEFALLEN_SHEET)
KINDLEWATCH_SHEET.update({
    "av_cliff_a":        any_tile("cold_lands/ground/cl_glacier_wall", rec=(205, 0.30, 1.12)),
    "av_cliff_b":        any_tile("underdark/materials/ud_ice_wall", rec=(205, 0.30, 1.12)),
    "av_road_centre":    any_tile("cold_lands/ground/cl_causeway_stones"),
    "av_road_edge":      any_tile("cold_lands/ground/cl_snow_trampled"),
})
#: Lanternhang, the Rootdark's town: the Rootdark's mats, with the Mother Root through the middle painted as root bark
#: (the cliffs) rather than rock; each basket's floor is the map's own (EXTRA_MATERIALS in handbuilt_caelora_lanternhang)
LANTERNHANG_SHEET = dict(ROOTDARK_SHEET)
LANTERNHANG_SHEET.update({
    "av_cliff_a":        any_tile("worldtree/ground/wt_root_bark"),
    "av_cliff_b":        any_tile("worldtree/ground/wt_trunk_wall"),
})
#: Ardenhall, House Ardenne's estate: clipped turf in the parterre (it's a kept estate, unlike the wild Crownlands
#: outside), gold grass on the lawns, travertine in the forecourt and on the manor terrace, sandstone on the drives,
#: the meadow trodden bare round the tents ("burned")
ARDENHALL_SHEET = dict(CROWNLANDS_SHEET)
ARDENHALL_SHEET.update({
    "av_forest_floor":   _cs("cs_gold_grassland"),
    "av_forest_grass":   _cs("cs_manicured_turf"),
    "av_bluebell":       _cs("cs_flowerbed"),
    "av_scorched":       _cs("cs_camp_floor"),
    "av_burned_forest":  _cs("cs_camp_floor"),
})
#: the Coffer Ring: storm grass and heather on the open rock, island rock on the rough, the Ascendancy's parade flags
#: in the Yards and Farbeacon, cracked paving for the ring road, the old bridge deck on the bridges
COFFER_RING_SHEET = dict(SHATTERED_REACHES_SHEET)
COFFER_RING_SHEET.update({
    "av_forest_floor":   _cs("cs_storm_grass"),
    "av_forest_grass":   _sk("sk_heather"),
    "av_fern_floor":     _sk("sk_wind_grass"),
    "av_root_earth":     _sk("sk_island_rock"),
    "av_needle_mulch":   _cs("cs_lichen_stone"),
    "av_bluebell":       _sk("sk_heather"),
    "av_road_centre":    _cs("cs_white_gravel"),
    "av_road_edge":      _sk("sk_turf_stones"),
    "av_elven_paving":   _cs("cs_garrison_yard"),
    "av_mossy_cobble":   _cs("cs_market_flags"),
    "av_corrupt_ground": _cs("cs_gnawer_slime"),
    "av_fel_earth":      _cs("cs_chewed_crystal"),
    "av_plaza_stone":    _cs("cs_old_bridge_deck"),
    "av_canopy":         _cs("cs_storm_grass", extra="canopy"),
})
#: the North Shardcut (Kyle, 29 Nov 2026: "gorgeous blues, purples, basically a gemstone sky map"; his CS23 tiles):
#: sapphire and aquamarine. Sapphire grass and icy heather on the rims, sapphire dust and veins on the working ground,
#: aquamarine beds in the bright patches, blue flagstones for the haul roads, silver-inlaid paving round the post, the
#: Gnawer-eaten crystal where they've been, sapphire and cut-face cliffs
SHARDCUT_SHEET = dict(SHATTERED_REACHES_SHEET)
SHARDCUT_SHEET.update({
    "av_forest_floor":   _cs("cs_sapphire_grass"),
    "av_forest_grass":   _cs("cs_ice_heather"),
    "av_fern_floor":     _cs("cs_sapphire_dust"),
    "av_root_earth":     _cs("cs_sapphire_veins"),
    "av_needle_mulch":   _cs("cs_frost_moss"),
    "av_bluebell":       _cs("cs_aquamarine_bed"),
    "av_road_centre":    _cs("cs_blue_flagstones"),
    "av_road_edge":      _cs("cs_sapphire_gravel"),
    "av_elven_paving":   _cs("cs_blue_silver_paving"),
    "av_mossy_cobble":   _cs("cs_blue_silver_paving"),
    "av_corrupt_ground": _cs("cs_gnawed_crystal"),
    "av_fel_earth":      _cs("cs_gnawed_crystal"),
    "av_scorched":       _cs("cs_quarry_spoil"),
    "av_burned_forest":  _cs("cs_blue_rubble"),
    "av_rocky_ground":   _cs("cs_blue_rubble"),
    "av_stream_bed":     _cs("cs_wet_blue_rock"),
    "av_plaza_stone":    _cs("cs_crystal_decking"),
    "av_lake_mud":       _cs("cs_wet_blue_rock"),
    "av_lake_shallow":   _cs("cs_cyan_pool"),
    "av_moon_rim":       _cs("cs_sapphire_gravel"),
    "av_beach":          _cs("cs_blue_sand"),
    "av_wet_sand":       _cs("cs_wet_blue_rock"),
    "av_canopy":         _cs("cs_sapphire_grass", extra="canopy"),
    "av_cliff_a":        _cs("cs_wall_sapphire"),
    "av_cliff_b":        _cs("cs_wall_cut_face"),
})
#: the South Shardcut (Kyle, 29 Nov 2026: "there should be some difference between north an south, a hue shift, gemstone
#: difference"): the north is sapphire and aquamarine, the south amethyst and rose quartz, from CS23
SHARDCUT_SOUTH_SHEET = dict(SHARDCUT_SHEET)
SHARDCUT_SOUTH_SHEET.update({
    "av_forest_floor":   _cs("cs_lavender_heather"),
    "av_forest_grass":   _cs("cs_rose_pebble_grass"),
    "av_fern_floor":     _cs("cs_amethyst_dust"),
    "av_root_earth":     _cs("cs_amethyst_veins"),
    "av_needle_mulch":   _cs("cs_lilac_moss"),
    "av_bluebell":       _cs("cs_amethyst_bed"),
    "av_road_centre":    _cs("cs_violet_flagstones"),
    "av_road_edge":      _cs("cs_amethyst_gravel"),
    "av_elven_paving":   _cs("cs_violet_gold_paving"),
    "av_mossy_cobble":   _cs("cs_violet_gold_paving"),
    "av_burned_forest":  _cs("cs_violet_rubble"),
    "av_rocky_ground":   _cs("cs_violet_rubble"),
    "av_lake_shallow":   _cs("cs_violet_pool"),
    "av_moon_rim":       _cs("cs_amethyst_gravel"),
    "av_beach":          _cs("cs_rose_sand"),
    "av_wet_sand":       _cs("cs_violet_rubble"),
    "av_canopy":         _cs("cs_lavender_heather", extra="canopy"),
    "av_cliff_a":        _cs("cs_wall_amethyst"),
    "av_cliff_b":        _cs("cs_wall_cut_face"),
})
#: Low Hoist, where the seam turns: glittering trodden dirt, sawn crystal floors round the buildings, both colours of
#: rubble, the swirled geode floor at the pit's lip
LOW_HOIST_SHEET = dict(SHARDCUT_SHEET)
LOW_HOIST_SHEET.update({
    "av_forest_floor":   _cs("cs_glitter_path"),
    "av_forest_grass":   _cs("cs_glitter_path"),
    "av_fern_floor":     _cs("cs_quarry_spoil"),
    "av_root_earth":     _cs("cs_glitter_path"),
    "av_bluebell":       _cs("cs_mixed_geode_floor"),
    "av_road_centre":    _cs("cs_sawn_crystal_floor"),
    "av_road_edge":      _cs("cs_quarry_spoil"),
    "av_elven_paving":   _cs("cs_sawn_crystal_floor"),
    "av_mossy_cobble":   _cs("cs_sawn_crystal_floor"),
    "av_beach":          _cs("cs_mixed_geode_floor"),
    "av_moon_rim":       _cs("cs_mixed_geode_floor"),
    "av_canopy":         _cs("cs_glitter_path", extra="canopy"),
})
#: Lowstair, the Lenswold's college: white avenues and terrace paving through every court, silver marble in the halls'
#: forecourts, clipped lawn in the Quad's squares, flower beds in the physic garden
LOWSTAIR_SHEET = dict(LENSWOLD_SHEET)
LOWSTAIR_SHEET.update({
    "av_forest_floor":   _cs("cs_manicured_turf"),
    "av_elven_paving":   _cs("cs_terrace_paving"),
    "av_mossy_cobble":   _cs("cs_silver_marble"),
    "av_road_centre":    _cs("cs_white_avenue"),
    "av_road_edge":      _cs("cs_terrace_paving"),
})
#: Loftwood, the Canopy's hanging village: treehouse boards on the platforms, rope decking on the plank walks and the ring
#: ("plaza"), the inn's planks in the courts, moss and gold flowers in the Bloomwardens' gardens
LOFTWOOD_SHEET = dict(GILDED_CANOPY_SHEET)
LOFTWOOD_SHEET.update({
    "av_forest_floor":   _cs("cs_platform_planks"),
    "av_forest_grass":   _cs("cs_heartwood_boards"),
    "av_fern_floor":     _cs("cs_mossy_boards"),
    "av_root_earth":     _cs("cs_branch_lattice"),
    "av_needle_mulch":   _cs("cs_emerald_moss"),
    "av_bluebell":       _cs("cs_gold_moss_flowers"),
    "av_road_centre":    _cs("cs_rope_decking"),
    "av_road_edge":      _cs("cs_plank_walk"),
    "av_mossy_cobble":   _cs("cs_heartwood_boards"),    # no stone in a tree: the "paved" courts are polished boards
    "av_scorched":       _cs("cs_mossy_boards"),
    "av_beach":          _cs("cs_platform_planks"),     # the platforms' edges: their own boards to the lip
    "av_wet_sand":       _cs("cs_inn_planks"),
    "av_moon_rim":       _cs("cs_platform_planks"),
    "av_elven_paving":   _cs("cs_inn_planks"),
    "av_plaza_stone":    _cs("cs_rope_decking"),
})
HALCYON_SHEET = dict(EXPANSE_SHEET)
HALCYON_SHEET.update({
    "av_road_centre":    _sk("sk_white_stone"),
    "av_elven_paving":   _sk("sk_white_stone"),
    "av_road_edge":      _sk("sk_turf_stones"),
    "av_plaza_stone":    _sk("sk_deck_pale"),
})
#: The Anchorfields (sheets SK and AE): the engine country at dawn. Dew and wind grass on the shards, clover and
#: sky-flowers on the Estates' lawns ("bluebell"), marble cobbles where the estate and Keelstone are paved, cracked
#: engine paving round the Gearwork and the Seized Anchor ("burned"), crystal ash where the Slipping Anchor bleeds
#: ("corrupt"), island rock at the rims, old stone on the bridges ("plaza").
ANCHOR_SHEET = dict(EXPANSE_SHEET)
ANCHOR_SHEET.update({
    "av_forest_floor":   _sk("sk_dew_grass"),
    "av_forest_grass":   _sk("sk_wind_grass"),
    "av_fern_floor":     _sk("sk_spring_grass"),
    "av_elven_paving":   _sk("ae_marble_cobbles"),
    "av_scorched":       _sk("ae_cracked_paving"),
    "av_burned_forest":  _sk("ae_cracked_paving"),
    "av_corrupt_ground": _sk("ff_crystal_ash"),
    "av_mossy_cobble":   _sk("ae_engraved_stone"),
})
#: Keelstone (sheets SK and AE): the Anchorfields' town, paved nearly end to end in the wardens' marble cobbles, the
#: Anchorfields' dew grass where it isn't, pale deck on the gangway and the light bridge ("plaza").
KEELSTONE_SHEET = dict(ANCHOR_SHEET)
KEELSTONE_SHEET.update({
    "av_road_centre":    _sk("ae_marble_cobbles"),
    "av_road_edge":      _sk("ae_engraved_stone"),
    "av_plaza_stone":    _sk("sk_deck_pale"),
})
#: The Ascendant Bastions (sheets SK, AE, FF, VY): the Ascendancy's ground under a storm. Wind grass, slate gravel and
#: storm rock on the natural rocks; the fort, the quay, the piers and the gun platforms paved whole in dark slate cobbles
#: (the module's paving_field); pale marble cobbled roads with engraved-stone verges; scorched bronze round the guns
#: and the collectors ("burned"); the Ashwake's ash-grey slate ("corrupt"); riveted bronze plates on the chain bridges
#: ("plaza").
ASC_SHEET = dict(EXPANSE_SHEET)
ASC_SHEET.update({
    "av_forest_floor":   _sk("sk_wind_grass"),
    "av_forest_grass":   _sk("vy_slate_gravel_clean"),
    "av_fern_floor":     _sk("sk_storm_rock"),
    "av_root_earth":     _sk("vy_slate_gravel_clean"),
    "av_needle_mulch":   _sk("sk_wind_grass"),
    "av_rocky_ground":   _sk("sk_storm_rock"),
    "av_lake_mud":       _sk("vy_slate_gravel_clean"),
    "av_bluebell":       _sk("sk_wind_grass"),
    "av_canopy":         _sk("sk_wind_grass", extra="canopy"),
    "av_road_centre":    _sk("ae_marble_cobbles"),
    "av_road_edge":      _sk("ae_engraved_stone"),
    "av_elven_paving":   _sk("ff_ash_cobbles"),
    "av_mossy_cobble":   _sk("ff_ash_cobbles"),
    "av_plaza_stone":    _sk("ae_engine_plates"),
    "av_scorched":       _sk("ff_burnt_bronze"),
    "av_burned_forest":  _sk("ff_burnt_bronze"),
    "av_corrupt_ground": _sk("vy_slate_gravel_clean"),
    "av_moon_rim":       _sk("sk_storm_rock"),
})
#: Aurelion (sheet AE): a city of white and gold. Slabs with gold lines and white marble everywhere underfoot (the
#: ground layers that are grass elsewhere), the Grand Avenue and the ring roads in gold-striped avenue marble with
#: cobbled verges, veined palace marble on the plazas and before the palace ("paved"), the gardens' lawns ("bluebell"),
#: the Eighth's Rest's worn and cracked paving ("burned"), the glowing channel and the pools in teal tiled water,
#: white marble on the bridges ("plaza"), and the rim stone where the rings end.
AURELION_SHEET = dict(EXPANSE_SHEET)
AURELION_SHEET.update({
    "av_forest_floor":   _sk("ae_grand_paving"),
    "av_forest_grass":   _sk("ae_marble_bronze"),
    "av_fern_floor":     _sk("ae_grand_paving"),
    "av_root_earth":     _sk("ae_marble_bronze"),
    "av_needle_mulch":   _sk("ae_grand_paving"),
    "av_rocky_ground":   _sk("ae_marble_bronze"),
    "av_lake_mud":       _sk("ae_marble_bronze"),
    "av_canopy":         _sk("ae_terrace_lawn", extra="canopy"),
    "av_bluebell":       _sk("ae_terrace_lawn"),
    "av_road_centre":    _sk("ae_avenue_marble"),
    "av_road_edge":      _sk("ae_marble_cobbles"),
    "av_elven_paving":   _sk("ae_palace_marble"),
    "av_mossy_cobble":   _sk("ae_marble_bronze"),
    "av_plaza_stone":    _sk("ae_avenue_marble"),
    "av_scorched":       _sk("ae_cracked_paving"),
    "av_burned_forest":  _sk("ae_cracked_paving"),
    "av_lake_shallow":   _sk("ae_gold_pool"),
    "av_lake_deep":      _sk("ae_reflecting_pool"),
    "av_stream_bed":     _sk("ae_gold_pool"),
})
#: Dawnspear Wreck (sheets SK, AE, FF, VY): the Bastions' town, the Bastions' own ground (ASC_SHEET): wind grass and slate
#: on the islet, salvaged bronze deck plates under the sails ("paved" and the road), burnt bronze where the halves hit.
DAWNSPEAR_SHEET = dict(ASC_SHEET)
DAWNSPEAR_SHEET.update({
    "av_road_centre":    _sk("ae_engine_plates"),
    "av_elven_paving":   _sk("ae_engine_plates"),
})
#: The Fading Firmament (sheets SK and FF): the dying heart under a failing violet dusk. Dead grey grass over the
#: islands with grey crystal ash where it's worn through, the void's violet light coming up through cracks at the rims
#: ("beach"), violet crystal rubble where the ground's breaking ("corrupt") speckled with violet shards ("fel"), burnt
#: bronze round the forges and the guns ("burned"), ash cobbles on the roads with ash verges, the old plate's ruined
#: gold-trimmed marble where it was paved ("paved"), and the old slabs on the bridges ("plaza").
FIRMAMENT_SHEET = dict(EXPANSE_SHEET)
FIRMAMENT_SHEET.update({
    "av_forest_floor":   _sk("ff_dead_grass"),
    "av_forest_grass":   _sk("ff_dead_grass"),
    "av_fern_floor":     _sk("ff_dead_grass"),
    "av_root_earth":     _sk("ff_dead_grass"),
    "av_needle_mulch":   _sk("ff_crystal_ash"),
    "av_rocky_ground":   _sk("ff_crystal_ash"),
    "av_lake_mud":       _sk("ff_dead_grass"),
    "av_bluebell":       _sk("ff_dead_grass"),
    "av_canopy":         _sk("ff_dead_grass", extra="canopy"),
    "av_road_centre":    _sk("ff_ash_cobbles"),
    "av_road_edge":      _sk("ff_crystal_ash"),
    "av_elven_paving":   _sk("ff_island_rubble"),
    "av_mossy_cobble":   _sk("ff_island_rubble"),
    "av_plaza_stone":    _sk("sk_ancient_slabs"),
    "av_scorched":       _sk("ff_burnt_bronze"),
    "av_burned_forest":  _sk("ff_burnt_bronze"),
    "av_corrupt_ground": _sk("ff_crumbling_stone"),
    "av_beach":          _sk("ff_void_cracks"),
    "av_wet_sand":       _sk("ff_crystal_ash"),
    "av_moon_rim":       _sk("ff_void_crumbs"),
    "av_fel_earth":      _sk("ff_violet_shards"),
})
#: Lastlight (sheets SK, AE, FF): the Firmament's town, the Firmament's own dead ground (FIRMAMENT_SHEET), the old
#: marble round the shrine ("paved" and the road), crumbling stone where the town has already gone dark ("corrupt").
LASTLIGHT_SHEET = dict(FIRMAMENT_SHEET)
LASTLIGHT_SHEET.update({
    "av_road_centre":    _sk("sk_ancient_slabs"),
    "av_elven_paving":   _sk("sk_ancient_slabs"),
})
#: DAWNHAVEN (docs/dawnhaven_brief.md, 21 Nov 2026): the blood elves' isle off Azshara, painted from Kyle's Azshara
#: ground until its own sheet lands. Amberleaf Glade leans gold (gold leaf litter and gold grass under the trees);
#: Duskfall Woods leans red (crimson brush and red leaf litter under a lower sun).
#: DAWNHAVEN (docs/dawnhaven_art_prompts.md sheet DH1, Kyle 21 Nov 2026): the isle's own ground, over Azshara's for the
#: few layers DH1 doesn't draw (the trodden road edge, the stream bed, lake mud, scorch).
_DH = T / "dawnhaven" / "ground"


def _dh(name, off=0.5, rec=None, extra=None):
    return (_DH / f"{name}.png", off, rec, extra)


_DAWNHAVEN = dict(AZSHARA_SHEET)
_DAWNHAVEN.update({
    "av_elven_paving":   _dh("dh_elven_paving"),
    "av_mossy_cobble":   _dh("dh_paving_cracked"),
    "av_plaza_stone":    _dh("dh_mossy_flag"),
    "av_rocky_ground":   _dh("dh_red_cliff"),
    "av_lake_shallow":   _dh("dh_mere_water"),
    "av_beach":          _dh("dh_shell_beach"),
    "av_wet_sand":       _dh("dh_wet_sand"),
    "av_sea_shallow":    _dh("dh_sea_shallow"),
    "av_sea_deep":       _dh("dh_sea_deep"),
    "av_fel_earth":      _dh("dh_barrow_earth"),
    "av_corrupt_ground": _dh("dh_barrow_earth"),
    "av_satyr_earth":    _dh("dh_coral_sand"),
    "av_moon_water":     _dh("dh_light_water"),
    "av_moon_deep":      _dh("dh_light_water", 0.2),
})
#: Amberleaf Glade, the gold south
AMBERLEAF_SHEET = dict(_DAWNHAVEN)
AMBERLEAF_SHEET.update({
    "av_forest_floor":   _dh("dh_leaf_gold"),
    "av_forest_grass":   _dh("dh_gold_grass"),
    "av_fern_floor":     _dh("dh_crimson_brush"),
    "av_root_earth":     _dh("dh_leaf_red"),
    "av_needle_mulch":   _dh("dh_leaf_trail"),
    "av_bluebell":       _dh("dh_moss_shroom"),
    "av_road_centre":    _dh("dh_leaf_trail"),
    "av_canopy":         _dh("dh_crimson_brush", extra="canopy"),
})
#: Duskfall Woods, the red north under a lower sun; the bluebell layer is the Wildmana Thicket's ley grass
DUSKFALL_SHEET = dict(_DAWNHAVEN)
DUSKFALL_SHEET.update({
    "av_forest_floor":   _dh("dh_dusk_floor"),
    "av_forest_grass":   _dh("dh_crimson_brush"),
    "av_fern_floor":     _dh("dh_leaf_red"),
    "av_root_earth":     _dh("dh_leaf_gold"),
    "av_needle_mulch":   _dh("dh_moss_shroom"),
    "av_bluebell":       _dh("dh_ley_grass"),
    "av_road_centre":    _dh("dh_leaf_trail"),
    "av_plaza_stone":    _dh("dh_paving_cracked"),
    "av_mossy_cobble":   _dh("dh_mossy_flag"),
    "av_canopy":         _dh("dh_leaf_red", extra="canopy"),
})
#: Firstlight Spire, the town: white and gold paving, a gold road
FIRSTLIGHT_SHEET = dict(AMBERLEAF_SHEET)
FIRSTLIGHT_SHEET.update({
    "av_road_centre":    _dh("dh_gold_road"),
    "av_plaza_stone":    _dh("dh_elven_paving"),
    "av_mossy_cobble":   _dh("dh_elven_paving"),
    "av_forest_grass":   _dh("dh_gold_grass"),
})
#: MULGORE (docs/mulgore_brief.md, tools/handbuilt_mulgore_*.py): Kyle's ground sheets MG1 and MG2
#: (docs/mulgore_art_prompts.md, 30 Nov 2026, sliced to assets/tiles/mulgore/ground). The chasm is the sea (its lip the
#: wet sand, its cracked edge the beach, its torn wall the shallows, its depth the deep), the warp the bluebell layer,
#: the quillboar warrens the corrupt and satyr layers, Red Rocks' pyres the burned layer, its sacred path the paving.
_MU = T / "mulgore" / "ground"


def _mu(name, off=0.5, rec=None, extra=None):
    return (_MU / f"{name}.png", off, rec, extra)


MULGORE_SHEET = dict(DEADWIND_SHEET)
MULGORE_SHEET.update({
    "av_forest_floor":   _mu("mu_red_grass"),
    "av_forest_grass":   _mu("mu_rot_gold_grass"),
    "av_fern_floor":     _mu("mu_wine_grass"),
    "av_root_earth":     _mu("mu_veined_grass"),
    "av_needle_mulch":   _mu("mu_black_grass"),
    "av_bluebell":       _mu("mu_crimson_coral"),
    "av_road_centre":    _mu("mu_hoof_trail"),
    "av_road_edge":      _mu("mu_trail_edge"),
    "av_elven_paving":   _mu("mu_sacred_flags"),
    "av_mossy_cobble":   _mu("mu_sacred_flags"),
    "av_plaza_stone":    _mu("mu_village_flags"),
    "av_rocky_ground":   _mu("mu_red_sandstone"),
    "av_stream_bed":     _mu("mu_red_mud"),
    "av_lake_mud":       _mu("mu_red_mud"),
    "av_lake_shallow":   _mu("mu_stream"),
    "av_lake_deep":      _mu("mu_deep_water"),
    "av_cliff_a":        _mu("mu_red_sandstone"),       # not mu_red_cliff: its painted handprints are Red Rocks' alone
    "av_cliff_b":        _mu("mu_granite"),
    "av_canopy":         _mu("mu_black_rot"),
    "av_beach":          _mu("mu_chasm_cracks"),
    "av_wet_sand":       _mu("mu_chasm_lip"),
    "av_sea_shallow":    _mu("mu_chasm_wall"),
    "av_sea_deep":       _mu("mu_chasm_deep"),
    "av_scorched":       _mu("mu_pyre_ash"),
    "av_burned_forest":  _mu("mu_burial_torn"),
    "av_fel_earth":      _mu("mu_spore_stain"),
    "av_corrupt_ground": _mu("mu_den_mud"),
    "av_satyr_earth":    _mu("mu_thorn_mud"),
})
#: WINTERSPRING (docs/winterspring_brief.md, 4 Dec 2026): the Yukon on deep snow, painted from the winter art the game
#: already has (Kyle: "Use what we have before adding more art"): the Long Winter's cold_lands sheet for the snow,
#: glacier and frozen water, Aspen's materials for the spruce floor, creeks and rock, Caelora's frost moss.
_CL = T / "cold_lands" / "ground"
_ASP = T / "aspen" / "materials"


def _cl(name, off=0.5, rec=None, extra=None):
    return (_CL / f"{name}.png", off, rec, extra)


def _asp(name, off=0.5, rec=None, extra=None):
    return (_ASP / f"{name}.png", off, rec, extra)


WINTERSPRING_SHEET = dict(DEADWIND_SHEET)
WINTERSPRING_SHEET.update({
    "av_forest_floor":   _cl("cl_snow_wind"),
    "av_forest_grass":   _asp("asp_snow_packed"),
    "av_fern_floor":     _cl("cl_snow_steppe"),
    "av_root_earth":     _cl("cl_lichen_rock_snow"),
    "av_needle_mulch":   _asp("asp_needle_dark"),
    "av_bluebell":       (T / "caelora" / "ground" / "cs_frost_moss.png", 0.5, None, None),
    "av_road_centre":    _cl("cl_snow_trampled"),
    "av_road_edge":      _asp("asp_snow_patch"),
    "av_elven_paving":   _cl("cl_elven_paving"),
    "av_mossy_cobble":   _cl("cl_elven_paving_broken"),
    "av_plaza_stone":    _cl("cl_elven_paving"),
    "av_rocky_ground":   _cl("cl_scree_snow"),
    "av_stream_bed":     _asp("asp_creek_gravel"),
    "av_lake_mud":       _cl("cl_mud_bank"),
    "av_lake_shallow":   _cl("cl_river_ice"),
    "av_lake_deep":      _cl("cl_icehole_water"),
    "av_moon_water":     _mg("mg_moonwell_water"),
    "av_moon_deep":      _mg("mg_lake_moonstone"),
    "av_moon_rim":       _mg("mg_pale_stone"),
    "av_cliff_a":        _cl("cl_stone_frost"),
    "av_cliff_b":        (T / "azshara" / "ground" / "az_snow_rock.png", 0.5, None, None),
    "av_canopy":         _asp("asp_needle_dark", 0.35, None, "canopy"),
    "av_beach":          _cl("cl_moraine"),
    "av_wet_sand":       _cl("cl_wet_sand"),
    "av_sea_shallow":    _cl("cl_river_ice"),
    "av_sea_deep":       _cl("cl_icehole_water"),
    "av_scorched":       _asp("asp_ash_patch"),
    "av_burned_forest":  _asp("asp_char_ground"),
    "av_fel_earth":      (AV / "corrupted_ground.png", 0.5, None, None),
    "av_corrupt_ground": (AV / "corrupted_ground.png", 0.2, (285, 0.30, 0.95), None),
    "av_satyr_earth":    _cl("cl_snow_trampled"),
})
#: Everlook (tools/handbuilt_everlook.py): the same snow, with trodden streets, a stone square and goblin planking
EVERLOOK_SHEET = dict(WINTERSPRING_SHEET)
EVERLOOK_SHEET.update({
    "av_road_centre":    _cl("cl_causeway_stones"),
    "av_road_edge":      _cl("cl_snow_trampled"),
    "av_plaza_stone":    (T / "goblin_shared" / "scrap_metal_plaza.png", 0.5, None, None),
    "av_elven_paving":   _cl("cl_causeway_stones"),
    "av_mossy_cobble":   (T / "goblin_shared" / "oil_stained_dock.png", 0.5, None, None),
    "av_satyr_earth":    _cl("cl_snow_trampled"),
    "av_needle_mulch":   _asp("asp_snow_packed"),
    "av_root_earth":     _cl("cl_snow_trampled"),
    "av_fern_floor":     _asp("asp_snow_packed"),
})
#: THE WETLANDS (tools/handbuilt_wetlands_*.py, claude/wetlands_plan.md): the old marsh painted from the game's own
#: wet ground (Hillsbrad's marsh grass, Silverpine's peat and bog mud, Feralas's sawgrass and reed water, Tirisfal's
#: dark ponds), and the bayou graft (Stranglethorn's duckweed swamp and black bog) as the "corrupt" layers. Kyle, 8 Dec
#: 2026: "use old tiles / props that you can obviously".
_HB = T / "hillsbrad" / "materials"
_SP = T / "silverpine" / "materials"
_TF = T / "tirisfal" / "materials"
_SV = T / "stranglethorn" / "materials"
_HF = T / "haunted_forest"
WETLANDS_SHEET = {
    "av_forest_floor":   (_HB / "hb_marsh.png", 0.5, None, None),
    "av_forest_grass":   (_FE / "fe_moss.png", 0.5, None, None),
    "av_fern_floor":     (_TF / "tf_marsh_moss.png", 0.5, None, None),
    "av_root_earth":     (_SP / "sp_peat.png", 0.5, None, None),
    "av_needle_mulch":   (_FE / "fe_mist_moss.png", 0.5, None, None),
    "av_bluebell":       (_FE / "fe_marsh_grass.png", 0.5, None, None),
    "av_road_centre":    (_FE / "fe_mud_trail.png", 0.5, None, None),
    "av_road_edge":      (_TF / "tf_shore_mud.png", 0.5, None, None),
    "av_elven_paving":   (_HB / "hb_flagstone.png", 0.5, None, None),
    "av_mossy_cobble":   (_SP / "sp_old_cobble.png", 0.5, None, None),
    "av_plaza_stone":    (_HB / "hb_cobble.png", 0.5, None, None),
    "av_rocky_ground":   (_SP / "sp_moss_rock.png", 0.5, None, None),
    "av_stream_bed":     (_SV / "stv_mud.png", 0.5, None, None),
    "av_lake_mud":       (_HF / "bog_mud.png", 0.5, None, None),
    "av_lake_shallow":   (_SV / "stv_swamp.png", 0.5, None, None),
    "av_lake_deep":      (_TF / "tf_pond_deep.png", 0.5, None, None),
    "av_moon_water":     (_FE / "fe_reed_water.png", 0.5, None, None),
    "av_moon_deep":      (_TF / "tf_pond_deep.png", 0.3, None, None),
    "av_moon_rim":       (_SP / "sp_moss_rock.png", 0.5, None, None),
    "av_cliff_a":        (_SP / "sp_cliff_a.png", 0.5, None, None),
    "av_cliff_b":        (_SP / "sp_cliff_b.png", 0.5, None, None),
    "av_canopy":         (_HF / "forest_floor_mossy_dark.png", 0.35, None, "canopy"),
    "av_beach":          (_SP / "sp_wet_shingle.png", 0.5, None, None),
    "av_wet_sand":       (_TF / "tf_shore_mud.png", 0.5, None, None),
    "av_sea_shallow":    (_SP / "sp_sea_shallow.png", 0.5, None, None),
    "av_sea_deep":       (_SP / "sp_sea_deep.png", 0.5, None, None),
    "av_scorched":       (_TF / "tf_ash_ground.png", 0.5, None, None),
    "av_burned_forest":  (_SV / "stv_burnt.png", 0.5, None, None),
    "av_fel_earth":      (_SV / "stv_bog.png", 0.5, None, None),
    "av_corrupt_ground": (_SV / "stv_rot.png", 0.5, None, None),
    "av_satyr_earth":    (_FE / "fe_gnoll_dirt.png", 0.5, None, None),
}
#: WETLANDS SOUTH (tools/handbuilt_wetlands_south.py): the bayou proper. The same marsh, darker underfoot: marsh moss
#: as the floor, the black bog on the cypress hummocks' feet, sawgrass across the flats
WETLANDS_SOUTH_SHEET = dict(WETLANDS_SHEET)
WETLANDS_SOUTH_SHEET.update({
    "av_forest_floor":   (_TF / "tf_marsh_moss.png", 0.5, None, None),
    "av_root_earth":     (_SV / "stv_bog.png", 0.5, None, None),
    "av_lake_mud":       (_SV / "stv_mud.png", 0.5, None, None),
})
#: MENETHIL HARBOR (tools/handbuilt_menethil_harbor.py): the Wetlands' ground, with cobbled streets, the keep's
#: flagstones and a trodden mud yard at the Horde post
MENETHIL_SHEET = dict(WETLANDS_SHEET)
MENETHIL_SHEET.update({
    "av_road_centre":    (_HB / "hb_cobble.png", 0.5, None, None),
    "av_road_edge":      (_HB / "hb_road.png", 0.5, None, None),
    "av_plaza_stone":    (_HB / "hb_flagstone.png", 0.5, None, None),
    "av_elven_paving":   (_HB / "hb_flagstone.png", 0.5, None, None),
    "av_satyr_earth":    (_TF / "tf_mud_puddles.png", 0.5, None, None),
    "av_rocky_ground":   (_HB / "hb_gravel.png", 0.5, None, None),
})
#: THE BADLANDS (tools/handbuilt_badlands_*.py, claude/badlands_gorge_steppes_brief.md): red desert painted from the
#: Southern Needles' own ground (hardpan, cracked clay, scree, wash gravel, the pale slickrock and salt crust) with
#: Mulgore's red sandstone for the cliffs. Kyle, 8 Dec 2026: "use old tiles / props that you can obviously".
_SN = T / "southern_needles" / "materials"
BADLANDS_SHEET = {
    "av_forest_floor":   (_SN / "sn_hardpan.png", 0.5, None, None),
    "av_forest_grass":   (_SN / "sn_cracked_clay.png", 0.5, None, None),
    "av_fern_floor":     (_SN / "sn_dust_drift.png", 0.5, None, None),
    "av_root_earth":     (_SN / "sn_scree.png", 0.5, None, None),
    "av_needle_mulch":   (_SN / "sn_dust_pebbles.png", 0.5, None, None),
    "av_bluebell":       (_SN / "sn_sandstone_pale.png", 0.5, None, None),
    "av_road_centre":    (_SN / "sn_wash_gravel.png", 0.5, None, None),
    "av_road_edge":      (_SN / "sn_packed_path.png", 0.5, None, None),
    "av_elven_paving":   (_SN / "sn_stone_terrace.png", 0.5, None, None),
    "av_mossy_cobble":   (_SN / "sn_stone_cracks.png", 0.5, None, None),
    "av_plaza_stone":    (_SN / "sn_stone_terrace.png", 0.5, None, None),
    "av_rocky_ground":   (_SN / "sn_gravel_scatter.png", 0.5, None, None),
    "av_stream_bed":     (_SN / "sn_wet_sand.png", 0.5, None, None),
    "av_lake_mud":       (_SN / "sn_dry_mud.png", 0.5, None, None),
    "av_lake_shallow":   (_SN / "sn_pool_shallow.png", 0.5, None, None),
    "av_lake_deep":      (_SN / "sn_pool_deep.png", 0.5, None, None),
    "av_moon_water":     (_SN / "sn_pool_shallow.png", 0.5, None, None),
    "av_moon_deep":      (_SN / "sn_pool_deep.png", 0.3, None, None),
    "av_moon_rim":       (_SN / "sn_crumbling_rim.png", 0.5, None, None),
    "av_cliff_a":        _st("st_sandstone_cliff"),
    "av_cliff_b":        (_SN / "sn_layered_stone.png", 0.5, None, None),
    "av_canopy":         (_SN / "sn_shaded_red.png", 0.35, None, "canopy"),
    "av_beach":          (_SN / "sn_wet_sand.png", 0.5, None, None),
    "av_wet_sand":       (_SN / "sn_wet_sand.png", 0.5, None, None),
    "av_sea_shallow":    (_SN / "sn_pool_shallow.png", 0.5, None, None),
    "av_sea_deep":       (_SN / "sn_pool_deep.png", 0.5, None, None),
    "av_scorched":       (_SN / "sn_firepit_ash.png", 0.5, None, None),
    "av_burned_forest":  (_SN / "sn_camp_dirt.png", 0.5, None, None),
    "av_fel_earth":      (_SN / "sn_salt_rime.png", 0.5, None, None),
    "av_corrupt_ground": (_SN / "sn_salt_crust.png", 0.5, None, None),
    "av_satyr_earth":    (_SN / "sn_hoof_churned.png", 0.5, None, None),
}
#: DESOLACE (tools/handbuilt_desolace_*.py, claude/desolace_brief.md): the grey waste, painted from what the game already
#: has until Kyle's DS1 lands (Kyle, 20 Dec 2026: "use existing for what we can before going for new art too"):
#: Deadwind's grey ash, dust and scree, the cold lands' silver grass, grey sand and bone soil, the Southern Needles'
#: banded stone for the graft's badland, Feralas's grey sea, and Deadwind's fel-lit ash for the Burning Blade's ground.
#: _ds() takes a DS1 tile by name the moment it's filed, so the sheet upgrades with no change here.
_DWG = T / "deadwind" / "ground"
_CLG = T / "cold_lands" / "ground"
_DSG = T / "desolace" / "ground"


def _ds(name, fallback, off=0.5, extra=None):
    for ext in (".png", ".webp"):
        if (_DSG / f"{name}{ext}").exists():
            return (_DSG / f"{name}{ext}", off, None, extra)
    return (fallback, off, None, extra)


DESOLACE_SHEET = {
    "av_forest_floor":   _ds("ds_ash_dirt", _DWG / "dw_aged_dust.png"),
    "av_forest_grass":   _ds("ds_dead_grass", _CLG / "cl_silver_grass.png"),
    "av_fern_floor":     _ds("ds_ash_pale", _DWG / "dw_ash_floor.png"),
    "av_root_earth":     _ds("ds_ash_cracked", _DWG / "dw_cracked_earth.png"),
    "av_needle_mulch":   _ds("ds_grey_pebbles", _DWG / "dw_scree.png"),
    "av_bluebell":       _ds("ds_badland_gold", _SN / "sn_layered_stone.png"),
    "av_road_centre":    _ds("ds_hoof_trail", _DWG / "dw_cart_ruts.png"),
    "av_road_edge":      _ds("ds_ash_dirt", _DWG / "dw_aged_dust.png"),
    "av_elven_paving":   _ds("ds_old_flagstones", _DWG / "dw_broken_cobble.png"),
    "av_mossy_cobble":   _ds("ds_old_flagstones", _DWG / "dw_broken_cobble.png"),
    "av_plaza_stone":    _ds("ds_old_flagstones", _DWG / "dw_broken_cobble.png"),
    "av_rocky_ground":   _ds("ds_grey_pebbles", _DWG / "dw_scree.png"),
    "av_stream_bed":     _ds("ds_spring_mud", _CLG / "cl_wet_sand.png"),
    "av_lake_mud":       _ds("ds_spring_mud", _CLG / "cl_mud_bank.png"),
    "av_lake_shallow":   _ds("ds_spring_water", _SN / "sn_pool_shallow.png"),
    "av_lake_deep":      (_SN / "sn_pool_deep.png", 0.5, None, None),
    "av_moon_water":     _ds("ds_spring_water", _SN / "sn_pool_shallow.png"),
    "av_moon_deep":      (_SN / "sn_pool_deep.png", 0.3, None, None),
    "av_moon_rim":       _ds("ds_spring_reeds", _SN / "sn_crumbling_rim.png"),
    "av_cliff_a":        _ds("ds_grey_cliff", _DWG / "dw_rock_wall.png"),
    "av_cliff_b":        _ds("ds_ridge_stone", _DWG / "dw_rock_wall.png", off=0.2),
    "av_canopy":         _ds("ds_ash_dirt", _DWG / "dw_aged_dust.png", off=0.35, extra="canopy"),
    "av_beach":          _ds("ds_grey_beach", _CLG / "cl_wet_sand.png"),
    "av_wet_sand":       _ds("ds_grey_beach", _CLG / "cl_wet_sand.png"),
    "av_sea_shallow":    (T / "feralas" / "ground" / "fe_sea_shallow.png", 0.5, None, None),
    "av_sea_deep":       (T / "feralas" / "ground" / "fe_sea_deep.png", 0.5, None, None),
    "av_scorched":       _ds("ds_fel_basin", _DWG / "dw_glow_ash.png"),
    "av_burned_forest":  _ds("ds_fel_basin", _DWG / "dw_glow_ash.png"),
    "av_fel_earth":      _ds("ds_fel_basin", _DWG / "dw_glow_ash.png"),
    "av_corrupt_ground": _ds("ds_bone_dust", _CLG / "cl_bone_soil.png"),
    "av_satyr_earth":    _ds("ds_hoof_trampled", _DWG / "dw_cracked_earth.png"),
}
#: SHADOWPREY VILLAGE (tools/handbuilt_shadowprey_village.py; Kyle, 20 Dec 2026: "Make shadow prey nice. I love that
#: town"). Desolace's ground, warmed up where people live: sandy streets that read against the grey, a stony plaza round
#: the fire, yellow grass between the huts, and the walk-in camp's trodden earth.
SHADOWPREY_SHEET = dict(DESOLACE_SHEET)
SHADOWPREY_SHEET.update({
    "av_road_centre":    _ds("ds_seam_sand", _DWG / "dw_cart_ruts.png"),
    "av_road_edge":      _ds("ds_hoof_trail", _DWG / "dw_aged_dust.png"),
    "av_plaza_stone":    _ds("ds_desert_pavement", _DWG / "dw_broken_cobble.png"),
    "av_elven_paving":   _ds("ds_desert_pavement", _DWG / "dw_broken_cobble.png"),
    "av_mossy_cobble":   _ds("ds_desert_pavement", _DWG / "dw_broken_cobble.png"),
    "av_forest_grass":   _ds("ds_yellow_grass", _CLG / "cl_silver_grass.png"),
})
#: UN'GORO CRATER (tools/handbuilt_ungoro_*.py, docs/ungoro_brief.md; Kyle, 21 Dec 2026: "Use old art and props first"):
#: Stranglethorn's, Feralas's and the World Tree's jungle ground, mossed black rock for the rim, and tar in the pools
_STVM = T / "stranglethorn" / "materials"
_WTG = T / "worldtree" / "ground"
_UGG = T / "ungoro" / "ground"
_STM = T / "stonetalon" / "materials"


def _ug(path, off=0.5, extra=None):
    return (path, off, None, extra)


UNGORO_SHEET = dict(FERALAS_SHEET)
UNGORO_SHEET.update({
    "av_forest_floor":   _ug(_STVM / "stv_jungle_b.png"),
    "av_forest_grass":   _ug(_WTG / "wt_jungle_grass.png"),
    "av_fern_floor":     _ug(T / "feralas" / "ground" / "fe_fern_floor.png"),
    "av_root_earth":     _ug(_WTG / "wt_garden_soil.png"),
    "av_needle_mulch":   _ug(_WTG / "wt_leaf_mat.png"),
    "av_bluebell":       _ug(_STVM / "stv_flower_grass.png"),
    "av_road_centre":    _ug(_STVM / "stv_road.png"),
    "av_road_edge":      _ug(_STVM / "stv_trampled.png"),
    "av_elven_paving":   _ug(T / "tempest" / "materials" / "kv_flagstone.png"),
    "av_mossy_cobble":   _ug(T / "tempest" / "materials" / "kv_flagstone.png"),
    "av_plaza_stone":    _ug(T / "tempest" / "materials" / "kv_flagstone.png"),
    "av_rocky_ground":   _ug(T / "feralas" / "ground" / "fe_moss_stones.png"),
    "av_lake_shallow":   _ug(T / "feralas" / "ground" / "fe_reed_water.png"),
    "av_moon_water":     _ug(_UGG / "ug_tar_mud.png"),
    "av_moon_deep":      _ug(_UGG / "ug_tar.png"),
    "av_moon_rim":       _ug(_UGG / "ug_tar_mud.png"),
    "av_cliff_a":        _ug(_STVM / "stv_cliff_b.png"),
    "av_cliff_b":        _ug(_STVM / "stv_cliff_b.png", 0.2),
    "av_canopy":         _ug(_STVM / "stv_fern.png", 0.5, "canopy"),
    "av_satyr_earth":    _ug(_STVM / "stv_trampled.png"),
    "av_corrupt_ground": _ug(T / "feralas" / "ground" / "fe_dug_earth.png"),
    "av_scorched":       _ug(_STM / "st_ash_plain.png"),
    "av_burned_forest":  _ug(_STM / "st_ash_plain.png"),
})
#: Marshal's Refuge: the jungle cleared back to grass, with the Bone Yard's trodden earth
UNGORO_REFUGE_SHEET = dict(UNGORO_SHEET)
UNGORO_REFUGE_SHEET.update({
    "av_forest_grass":   _ug(T / "feralas" / "ground" / "fe_lush_grass.png"),
    "av_satyr_earth":    _ug(T / "feralas" / "ground" / "fe_camp_earth.png"),
    "av_plaza_stone":    _ug(T / "feralas" / "ground" / "fe_marble_moss.png"),
    "av_elven_paving":   _ug(T / "feralas" / "ground" / "fe_marble_moss.png"),
    "av_mossy_cobble":   _ug(T / "feralas" / "ground" / "fe_marble_moss.png"),
})
#: The Understory: mossed cavern floor with the World Tree's glow in it, dark rock, black water
_UDK = T / "underdark" / "materials"
_FEG = T / "feralas" / "ground"
UNGORO_UNDER_SHEET = dict(UNGORO_SHEET)
UNGORO_UNDER_SHEET.update({
    "av_forest_floor":   _ug(_FEG / "fe_deep_shade.png"),
    "av_forest_grass":   _ug(_FEG / "fe_moss.png"),
    "av_fern_floor":     _ug(_FEG / "fe_fern_floor.png"),
    "av_root_earth":     _ug(_FEG / "fe_cave_grit.png"),
    "av_needle_mulch":   _ug(_FEG / "fe_mist_moss.png"),
    "av_bluebell":       _ug(T / "sky" / "ground" / "wt_glow_moss.png"),
    "av_rocky_ground":   _ug(_UDK / "ud_cavern_floor.png"),
    "av_road_centre":    _ug(_FEG / "fe_cave_grit.png"),
    "av_road_edge":      _ug(_UDK / "ud_dim_ground.png"),
    "av_elven_paving":   _ug(T / "sky" / "ground" / "sk_ancient_slabs.png"),
    "av_mossy_cobble":   _ug(T / "sky" / "ground" / "sk_ancient_slabs.png"),
    "av_lake_shallow":   _ug(_UDK / "ud_pool_shallow.png"),
    "av_lake_deep":      _ug(_STM / "st_crater_deep.png"),
    "av_lake_mud":       _ug(_UDK / "ud_wet_rock.png"),
    "av_stream_bed":     _ug(_UDK / "ud_wet_rock.png"),
    "av_cliff_a":        _ug(_UDK / "ud_rock_wall.png"),
    "av_cliff_b":        _ug(_UDK / "ud_rock_wall.png", 0.2),
})
#: The Terror Run: the same jungle, with the Golakka hot springs in the pools and Montana's river silt on the banks
UNGORO_RUN_SHEET = dict(UNGORO_SHEET)
UNGORO_RUN_SHEET.update({
    "av_moon_water":     _ug(_STM / "st_crater_shallow.png"),
    "av_moon_deep":      _ug(_STM / "st_crater_deep.png"),
    "av_moon_rim":       _ug(T / "caelora" / "ground" / "cs_travertine.png"),
    "av_lake_shallow":   _ug(T / "feralas" / "ground" / "fe_river_shallow.png"),
})
#: Fire Plume Ridge: lava in the pools and streams, ash and scoria down the volcano's sides, resin where the hive's up
UNGORO_RIDGE_SHEET = dict(UNGORO_SHEET)
UNGORO_RIDGE_SHEET.update({
    "av_moon_water":     _ug(_STM / "st_obsidian.png"),
    "av_moon_deep":      _ug(T / "caves" / "seamless" / "rf_lava_floor_a.png"),
    "av_moon_rim":       _ug(_STM / "st_scoria.png"),
    "av_cliff_a":        _ug(_STM / "st_basalt_cliff.png"),
    "av_scorched":       _ug(_STM / "st_scoria.png"),
    "av_burned_forest":  _ug(_STM / "st_ash_plain.png"),
    "av_corrupt_ground": _ug(T / "feralas" / "ground" / "fe_dug_earth.png"),
    "av_fel_earth":      _ug(T / "feralas" / "ground" / "fe_resin_crust.png"),
})
#: THE SEARING GORGE (tools/handbuilt_gorge_rim.py, handbuilt_the_cauldron.py, claude/badlands_gorge_steppes_brief.md):
#: Iceland's rift painted from Stonetalon's blast zone (basalt, scoria, steaming ground, sulphur, wet moss, obsidian,
#: columnar basalt cliffs), Hillsbrad's moss over rock for the old lava, the Underdark's ice for the glacier tongue,
#: and Stonetalon's deep crater blue for the hot springs.
_STM = T / "stonetalon" / "materials"
_UDM = T / "underdark" / "materials"
GORGE_SHEET = {
    "av_forest_floor":   (T / "tempest" / "materials" / "tmp_basalt.png", 0.5, None, None),
    "av_forest_grass":   (_STM / "st_ash_plain.png", 0.5, None, None),
    "av_fern_floor":     (_HB / "hb_moss_rock.png", 0.5, None, None),
    "av_root_earth":     (_STM / "st_basalt.png", 0.5, None, None),
    "av_needle_mulch":   (_STM / "st_wet_moss.png", 0.5, None, None),
    "av_bluebell":       (_HB / "hb_moss_rock.png", 0.5, None, None),
    "av_road_centre":    (_STM / "st_ash_path.png", 0.5, None, None),
    "av_road_edge":      (_STM / "st_ash_gully.png", 0.5, None, None),
    "av_elven_paving":   (T / "tempest" / "materials" / "tmp_darkstone.png", 0.5, None, None),
    "av_mossy_cobble":   (T / "tempest" / "materials" / "tmp_darkstone.png", 0.5, None, None),
    "av_plaza_stone":    (T / "tempest" / "materials" / "kv_flagstone.png", 0.5, None, None),
    "av_rocky_ground":   (_STM / "st_basalt.png", 0.5, None, None),
    "av_stream_bed":     (_STM / "st_pumice_gravel.png", 0.5, None, None),
    "av_lake_mud":       (_STM / "st_wet_moss.png", 0.5, None, None),
    "av_lake_shallow":   (_STM / "st_crater_shallow.png", 0.5, None, None),
    "av_lake_deep":      (_STM / "st_crater_deep.png", 0.5, None, None),
    "av_moon_water":     (_STM / "st_crater_shallow.png", 0.5, None, None),
    "av_moon_deep":      (_STM / "st_crater_deep.png", 0.3, None, None),
    "av_moon_rim":       (_STM / "st_basalt.png", 0.5, None, None),
    "av_cliff_a":        (_STM / "st_basalt_cliff.png", 0.5, None, None),
    "av_cliff_b":        (_STM / "st_obsidian.png", 0.5, None, None),
    "av_canopy":         (_STM / "st_dark_seep.png", 0.35, None, "canopy"),
    "av_beach":          (_STM / "st_pumice_gravel.png", 0.5, None, None),
    "av_wet_sand":       (_STM / "st_wet_moss.png", 0.5, None, None),
    "av_sea_shallow":    (_STM / "st_crater_shallow.png", 0.5, None, None),
    "av_sea_deep":       (_STM / "st_crater_deep.png", 0.5, None, None),
    "av_scorched":       (_STM / "st_sulphur.png", 0.5, None, None),
    "av_burned_forest":  (T / "tempest" / "materials" / "tmp_ironslag.png", 0.5, None, None),
    "av_fel_earth":      (_STM / "st_sulphur.png", 0.5, None, None),
    "av_corrupt_ground": (_UDM / "ud_snow_pack.png", 0.5, None, None),
    "av_satyr_earth":    (_STM / "st_steaming_ground.png", 0.5, None, None),
}
#: THE CAULDRON (tools/handbuilt_the_cauldron.py): the Gorge's ground, with the Seam's lava (Ragefire's molten floor) as
#: the deep water and black obsidian crust as the shallow rim and the bridges, ash round the cinder rise
CAULDRON_SHEET = dict(GORGE_SHEET)
CAULDRON_SHEET.update({
    "av_lake_shallow":   (_STM / "st_obsidian.png", 0.5, None, None),
    "av_lake_deep":      (T / "caves" / "seamless" / "rf_lava_floor_a.png", 0.5, None, None),
    "av_moon_water":     (_STM / "st_obsidian.png", 0.5, None, None),
    "av_moon_deep":      (T / "caves" / "seamless" / "rf_lava_floor_a.png", 0.3, None, None),
    "av_stream_bed":     (_STM / "st_basalt.png", 0.5, None, None),
    "av_lake_mud":       (_STM / "st_scoria.png", 0.5, None, None),
    "av_wet_sand":       (_STM / "st_scoria.png", 0.5, None, None),
    "av_bluebell":       (_STM / "st_obsidian.png", 0.5, None, None),
    "av_corrupt_ground": (_STM / "st_ash_plain.png", 0.5, None, None),
    "av_fern_floor":     (_STM / "st_scoria.png", 0.5, None, None),
    "av_needle_mulch":   (_STM / "st_ash_plain.png", 0.5, None, None),
})
#: THE BURNING STEPPES (tools/handbuilt_east_steppes.py and the rest): the Aspen Wilderness's grass, dirt and ponds for a
#: golden steppe, its charred ground for the burn scars, its wildflowers in the patches, granite for the kopjes
_ASM = T / "aspen" / "materials"
STEPPES_SHEET = {k: v for k, v in GORGE_SHEET.items()}
STEPPES_SHEET.update({
    "av_forest_floor":   (_ASM / "asp_grass_dry.png", 0.5, None, None),
    "av_forest_grass":   (_ASM / "asp_grass_seed.png", 0.5, None, None),
    "av_fern_floor":     (_ASM / "asp_grass_matted.png", 0.5, None, None),
    "av_root_earth":     (_ASM / "asp_dry_dirt.png", 0.5, None, None),
    "av_needle_mulch":   (_ASM / "asp_turf_grazed.png", 0.5, None, None),
    "av_bluebell":       (_ASM / "asp_wildflower.png", 0.5, None, None),
    "av_road_centre":    (_ASM / "asp_dirt_path.png", 0.5, None, None),
    "av_road_edge":      (_ASM / "asp_gravel_shoulder.png", 0.5, None, None),
    "av_elven_paving":   (_ASM / "asp_bedrock.png", 0.5, None, None),
    "av_mossy_cobble":   (_ASM / "asp_bedrock.png", 0.5, None, None),
    "av_plaza_stone":    (_ASM / "asp_bedrock.png", 0.5, None, None),
    "av_rocky_ground":   (_ASM / "asp_granite_lichen.png", 0.5, None, None),
    "av_stream_bed":     (_ASM / "asp_creek_gravel.png", 0.5, None, None),
    "av_lake_mud":       (_ASM / "asp_mud_bank.png", 0.5, None, None),
    "av_lake_shallow":   (_ASM / "asp_pond_shallow.png", 0.5, None, None),
    "av_lake_deep":      (_ASM / "asp_pond_deep.png", 0.5, None, None),
    "av_moon_water":     (_ASM / "asp_pond_shallow.png", 0.5, None, None),
    "av_moon_deep":      (_ASM / "asp_pond_deep.png", 0.3, None, None),
    "av_moon_rim":       (_ASM / "asp_granite.png", 0.5, None, None),
    "av_cliff_a":        (_ASM / "asp_granite.png", 0.5, None, None),
    "av_cliff_b":        (_ASM / "asp_talus.png", 0.5, None, None),
    "av_canopy":         (_ASM / "asp_grass_matted.png", 0.35, None, "canopy"),
    "av_beach":          (_ASM / "asp_mud_bank.png", 0.5, None, None),
    "av_wet_sand":       (_ASM / "asp_mud_bank.png", 0.5, None, None),
    "av_sea_shallow":    (_ASM / "asp_pond_shallow.png", 0.5, None, None),
    "av_sea_deep":       (_ASM / "asp_pond_deep.png", 0.5, None, None),
    "av_scorched":       (_ASM / "asp_ash_patch.png", 0.5, None, None),
    "av_burned_forest":  (_ASM / "asp_char_ground.png", 0.5, None, None),
    "av_fel_earth":      (_ASM / "asp_char_ground.png", 0.5, None, None),
    "av_corrupt_ground": (_ASM / "asp_char_ground.png", 0.5, None, None),
    "av_satyr_earth":    (_ASM / "asp_dirt_grazed.png", 0.5, None, None),
})
#: THE SCORCH (tools/handbuilt_the_scorch.py): the Cauldron's lava and obsidian, on the Steppes' charred ground
SCORCH_SHEET = dict(CAULDRON_SHEET)
SCORCH_SHEET.update({
    "av_forest_floor":   (_ASM / "asp_char_ground.png", 0.5, None, None),
    "av_forest_grass":   (_STM / "st_obsidian.png", 0.5, None, None),
    "av_root_earth":     (_ASM / "asp_ash_patch.png", 0.5, None, None),
    "av_road_centre":    (_STM / "st_ash_path.png", 0.5, None, None),
    "av_burned_forest":  (_ASM / "asp_char_ground.png", 0.5, None, None),
    "av_corrupt_ground": (_STM / "st_obsidian.png", 0.5, None, None),
    "av_satyr_earth":    (_ASM / "asp_ash_patch.png", 0.5, None, None),
    "av_scorched":       (_ASM / "asp_ash_patch.png", 0.5, None, None),
    "av_fel_earth":      (_STM / "st_scoria.png", 0.5, None, None),
})
WPL_SHEET = _plague_sheet(east=False)
EPL_SHEET = _plague_sheet(east=True)
#: NARACHE (tools/handbuilt_mulgore_narache.py, Mulgore Act 3): Mulgore's own ground, with Kyle's MN1 tiles only where
#: the place is its own (Kyle, 5 Dec 2026: "we can use most of the tiles we have so dont go wild"). The camp is the plaza,
#: its practice ground the lawn, the pits the corrupt, fel and satyr layers (ash, membrane, the walls' cracked earth),
#: the Hook Orchard the burned and scorch layers, the Engine Ledge's planks the paving, the gorge's torn edge the beach.
MULGORE_NARACHE_SHEET = dict(MULGORE_SHEET)
MULGORE_NARACHE_SHEET.update({
    "av_forest_grass":   _mu("na_mesa_grass"),
    "av_rocky_ground":   _mu("na_mesa_clay"),
    "av_plaza_stone":    _mu("na_camp_earth"),
    "av_bluebell":       _mu("na_practice_sand"),
    "av_corrupt_ground": _mu("na_pit_ash"),
    "av_fel_earth":      _mu("na_pit_membrane"),
    "av_satyr_earth":    _mu("na_pit_cracks"),
    "av_burned_forest":  _mu("na_orchard_earth"),
    "av_scorched":       _mu("na_chain_furrow"),
    "av_elven_paving":   _mu("na_ledge_planks"),
    "av_mossy_cobble":   _mu("na_ledge_planks"),
    "av_beach":          _mu("na_gorge_plates"),
})

#: BLOODHOOF (tools/handbuilt_mulgore_bloodhoof.py, Mulgore Act 4): Narache's ground, and Stonebull Lake turned to blood
#: (Kyle, 5 Dec 2026: "which in this would have bloody water"): Mulgore's own stream and deep water pushed to crimson
#: (na_blood_shallow, na_blood_deep), red mud along the banks.
MULGORE_BLOODHOOF_SHEET = dict(MULGORE_NARACHE_SHEET)
MULGORE_BLOODHOOF_SHEET.update({
    "av_lake_shallow":   _mu("na_blood_shallow"),
    "av_lake_deep":      _mu("na_blood_deep"),
    "av_lake_mud":       _mu("mu_red_hoof_mud"),
    "av_stream_bed":     _mu("mu_red_hoof_mud"),
})

#: SILITHUS (tools/handbuilt_silithus_*.py, docs/silithus_brief.md): Tanaris's sand, the Flats' hive and resin
_SFM = T / "shimmering_flats" / "materials"
SILITHUS_SHEET = dict(DESOLACE_SHEET)
SILITHUS_SHEET.update({
    "av_forest_floor":   _ug(_SFM / "tan_sand_pebble.png"),
    "av_forest_grass":   _ug(_SFM / "tan_scrub_sand.png"),
    "av_fern_floor":     _ug(_SFM / "tan_sand_gold.png"),
    "av_root_earth":     _ug(_SFM / "tan_hardpan_orange.png"),
    "av_needle_mulch":   _ug(_SFM / "tan_sand_gold.png", 0.3),
    "av_bluebell":       _ug(_SFM / "tan_scrub_sand.png", 0.3),
    "av_road_centre":    _ug(_SFM / "tan_sandstone_floor.png"),
    "av_road_edge":      _ug(_SFM / "tan_sandstone_floor.png", 0.3),
    "av_elven_paving":   _ug(_SFM / "tan_flagstone_buried.png"),
    "av_mossy_cobble":   _ug(_SFM / "tan_flagstone_buried.png", 0.3),
    "av_plaza_stone":    _ug(_SFM / "tan_paving_carved.png"),
    "av_rocky_ground":   _ug(_SFM / "tan_rubble_sandstone.png"),
    "av_stream_bed":     _ug(_SFM / "tan_wadi_gravel.png"),
    "av_lake_mud":       _ug(_SFM / "tan_wadi_gravel.png", 0.3),
    "av_moon_water":     _ug(_SFM / "sf_resin_grit.png"),
    "av_moon_deep":      _ug(_SFM / "sf_resin_poured.png"),
    "av_moon_rim":       _ug(_SFM / "sf_hive_floor.png"),
    "av_cliff_a":        _ug(_SN / "sn_layered_stone.png"),
    "av_cliff_b":        _ug(_SN / "sn_layered_stone.png", 0.2),
    "av_canopy":         _ug(_SFM / "tan_rubble_sandstone.png", 0.3),
    "av_corrupt_ground": _ug(_SFM / "sf_tunnel_spoil.png"),
    "av_satyr_earth":    _ug(_SFM / "tan_sandstone_floor.png"),
    "av_scorched":       _ug(_SFM / "sf_salt_glazed.png"),
    "av_burned_forest":  _ug(_SFM / "sf_salt_glazed.png", 0.3),
})
#: the Drowned Dunes: gold sand over everything, and paler rock
SILITHUS_DUNE_SHEET = dict(SILITHUS_SHEET)
SILITHUS_DUNE_SHEET.update({
    "av_forest_floor":   _ug(_SFM / "tan_sand_gold.png"),
    "av_root_earth":     _ug(_SFM / "tan_sand_pebble.png"),
    "av_cliff_a":        _ug(_SN / "sn_sandstone_pale.png"),
    "av_cliff_b":        _ug(_SN / "sn_sandstone_pale.png", 0.2),
})
ZONE_SHEETS = {"cenarion_hold": SILITHUS_SHEET, "silithus_east": SILITHUS_SHEET, "silithus_south": SILITHUS_DUNE_SHEET, "silithus_west": SILITHUS_SHEET,
               "marshals_refuge": UNGORO_REFUGE_SHEET, "ungoro_basin": UNGORO_SHEET, "ungoro_run": UNGORO_RUN_SHEET, "ungoro_understory": UNGORO_UNDER_SHEET, "ungoro_ridge": UNGORO_RIDGE_SHEET, "desolace_north": DESOLACE_SHEET, "desolace_middle": DESOLACE_SHEET, "desolace_south": DESOLACE_SHEET, "shadowprey_village": SHADOWPREY_SHEET, "pearlwatch": PEARLWATCH_SHEET, "sea_pearl_lagoon": SHALLOWS_SHEET, "sea_outer_reef": SHALLOWS_SHEET, "sea_sunlit_canopy": KELP_SHEET, "sea_kelp_halls": HALLS_SHEET, "sea_holdfasts": HOLDFAST_SHEET, "sea_reef_wall": CORAL_SHEET, "sea_coral_gardens": GARDENS_SHEET, "sea_brine_marches": MARCHES_SHEET, "sea_glow_plains": ABYSS_SHEET, "sea_lantern_trench": TRENCH_SHEET, "sea_bellmoor": BELLMOOR_SHEET, "sea_tidelight": TIDELIGHT_SHEET, "sea_lastglow": LASTGLOW_SHEET, "sea_white_reef": SHALLOWS_SHEET, "sea_bakunawa_cradle": HALLS_SHEET, "sea_ryugu_ruin": GARDENS_SHEET, "sea_taniwha_deep": TRENCH_SHEET, "sea_challenger_deep": LASTGLOW_SHEET, "the_scorch": SCORCH_SHEET, "east_steppes": STEPPES_SHEET, "west_steppes": STEPPES_SHEET, "flame_crest": STEPPES_SHEET, "the_cauldron": CAULDRON_SHEET, "gorge_rim": GORGE_SHEET, "thorium_point": GORGE_SHEET, "badlands_north": BADLANDS_SHEET, "badlands_south": BADLANDS_SHEET, "kargath": BADLANDS_SHEET, "wetlands_north": WETLANDS_SHEET, "wetlands_south": WETLANDS_SOUTH_SHEET, "menethil_harbor": MENETHIL_SHEET, "mulgore_bloodhoof": MULGORE_BLOODHOOF_SHEET, "mulgore_west": MULGORE_NARACHE_SHEET, "mulgore_north": MULGORE_NARACHE_SHEET, "mulgore_narache": MULGORE_NARACHE_SHEET, "mulgore_quillboar_ground": MULGORE_SHEET, "wpl_south": WPL_SHEET, "wpl_north": WPL_SHEET, "epl_west": EPL_SHEET, "epl_east": EPL_SHEET, "felwood_north": NORTH_SHEET, "stonetalon_east": STONETALON_SHEET,
               "stonetalon_west": STONETALON_WEST_SHEET, "sun_rock": SUN_ROCK_SHEET,
               "azshara_west": AZSHARA_SHEET,
               "dawnhaven_amberleaf": AMBERLEAF_SHEET, "dawnhaven_duskfall": DUSKFALL_SHEET,
               "dawnhaven_dawnrest": DUSKFALL_SHEET,
               "firstlight_spire": FIRSTLIGHT_SHEET,
               "feralas_high_wilderness": FERALAS_SHEET, "feralas_twin_colossals": FERALAS_NORTH_SHEET,
               "feralas_forgotten_coast": FERALAS_COAST_SHEET, "feralas_mojache": FERALAS_MOJACHE_SHEET,
               "feralas_feathermoon": FERALAS_FEATHERMOON_SHEET, "timbermaw_hold": TIMBERMAW_HOLD_SHEET,
               "azshara_central": AZSHARA_CENTRAL_SHEET, "azshara_east": AZSHARA_EAST_SHEET,
               "deadwind_west": DEADWIND_SHEET, "deadwind_east": DEADWIND_EAST_SHEET, "ariden_watch": ARIDEN_SHEET,
               "winterspring_west": WINTERSPRING_SHEET, "everlook": EVERLOOK_SHEET, "winterspring_east": WINTERSPRING_SHEET,
               "winterspring_north": WINTERSPRING_SHEET, "winterspring_south": WINTERSPRING_SHEET,
               "moonglade": MOONGLADE_SHEET, "worldtree_rootwater_isle": ROOTWATER_SHEET,
               "worldtree_lower_boughs": LOWER_BOUGHS_SHEET,
               "worldtree_middle_boughs": MIDDLE_BOUGHS_SHEET,
               "worldtree_upper_boughs": UPPER_BOUGHS_SHEET,
               "worldtree_cloudbreak": CLOUDBREAK_SHEET,
               "worldtree_sunward_crown": CROWN_SHEET,
               "worldtree_lenswatch": LENSWATCH_SHEET,
               "worldtree_spearhold": SPEARHOLD_SHEET,
               "worldtree_mossroof": MOSSROOF_SHEET,
               "worldtree_heartwatch": HEARTWATCH_SHEET,
               "worldtree_highrest": HIGHREST_SHEET,
               "worldtree_celestial_expanse": EXPANSE_SHEET,
               "worldtree_halcyon_rest": HALCYON_SHEET,
               "caelora_white_expanse": WHITE_EXPANSE_SHEET,
               "caelora_lumen_reach": LUMEN_REACH_SHEET,
               "caelora_shattered_reaches": SHATTERED_REACHES_SHEET,
               "caelora_anchorhold": ANCHORHOLD_SHEET,
               "caelora_gilded_canopy": GILDED_CANOPY_SHEET,
               "caelora_loftwood": LOFTWOOD_SHEET,
               "caelora_lenswold": LENSWOLD_SHEET,
               "caelora_lowstair": LOWSTAIR_SHEET,
               "caelora_coffer_ring": COFFER_RING_SHEET,
               "caelora_shardcut_north": SHARDCUT_SHEET,
               "caelora_shardcut_south": SHARDCUT_SOUTH_SHEET,
               "caelora_low_hoist": LOW_HOIST_SHEET,
               "caelora_crownlands": CROWNLANDS_SHEET,
               "caelora_tilting_fields": TILTING_FIELDS_SHEET,
               "caelora_rootdark": ROOTDARK_SHEET,
               "caelora_stonefallen": STONEFALLEN_SHEET,
               "caelora_stormbelt": STORMBELT_SHEET,
               "caelora_veyrward_march": VEYRWARD_MARCH_SHEET,
               "caelora_drydock_reach": DRYDOCK_REACH_SHEET,
               "caelora_ribhold": DRYDOCK_REACH_SHEET,
               "caelora_wardenrise": WARDENRISE_SHEET,
               "caelora_rodhaven": RODHAVEN_SHEET,
               "caelora_kindlewatch": KINDLEWATCH_SHEET,
               "caelora_lanternhang": LANTERNHANG_SHEET,
               "caelora_bracewell": TILTING_FIELDS_SHEET,
               "caelora_ardenhall": ARDENHALL_SHEET,
               "worldtree_anchorfields": ANCHOR_SHEET,
               "worldtree_keelstone": KEELSTONE_SHEET,
               "worldtree_aurelion": AURELION_SHEET,
               "worldtree_ascendant_bastions": ASC_SHEET,
               "worldtree_dawnspear_wreck": DAWNSPEAR_SHEET,
               "worldtree_fading_firmament": FIRMAMENT_SHEET,
               "worldtree_lastlight": LASTLIGHT_SHEET,
               "worldtree_great_settlement": GREAT_SETTLEMENT_SHEET}

def _recolour(a, hue, sat, val):
    """a float 0..1 HxWx3 -> luminance-preserving tint."""
    lum = a.mean(2)
    v = np.clip(lum, 0, 1) * val
    r, g, b = colorsys.hsv_to_rgb(hue / 360.0, 1.0, 1.0)
    tint = v[..., None] * np.array([r, g, b], np.float32)[None, None, :]
    gray = np.repeat(v[..., None], 3, 2)
    return gray * (1 - sat) + tint * sat


def _seamless(a):
    n = a.shape[0]
    b = np.roll(a, (n // 2, n // 2), axis=(0, 1))
    t = (np.arange(n, dtype=np.float32) + 0.5) / n
    wx = 0.5 - 0.5 * np.cos(2 * np.pi * t)
    wgt = np.sqrt(np.outer(wx, wx))[..., None]
    return a * wgt + b * (1 - wgt)


def synth(stem, seed=3, sheet=None):
    path, off, rec, extra = (sheet or AV_SHEET)[stem]
    im = Image.open(path).convert("RGB")
    w, h = im.size
    s = min(w, h) - 6
    x0 = (w - s) // 2
    y0 = int((h - s) * off)
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((SIZE, SIZE), Image.LANCZOS)
    a = np.asarray(im, np.float32) / 255.0
    if rec is not None:
        a = _recolour(a, *rec)
    a = _seamless(a)
    rng = np.random.default_rng(seed + sum(map(ord, stem)))
    if extra == "canopy":
        # layered leaf crowns: bright lobes over a dark understory
        lobes = ndi.gaussian_filter(rng.random((SIZE, SIZE)).astype(np.float32), 5.0, mode="wrap")
        lobes = (lobes - lobes.min()) / (lobes.max() - lobes.min() + 1e-6)
        fine = ndi.gaussian_filter(rng.random((SIZE, SIZE)).astype(np.float32), 1.6, mode="wrap")
        fine = (fine - fine.min()) / (fine.max() - fine.min() + 1e-6)
        k = (0.62 + 0.75 * (lobes > 0.52) * (0.45 + 0.55 * fine))[..., None]
        a = a * k
    elif extra:
        col, dens, size = extra
        dots = rng.random((SIZE, SIZE)) < dens
        dots = ndi.binary_dilation(dots, iterations=size - 2) if size > 2 else dots
        c = np.array(col, np.float32) / 255.0
        a = np.where(dots[..., None], a * 0.25 + c * 0.75, a)
    return Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))


def build_material_dir(overrides=None):
    """overrides: {stem: AV_SHEET-style entry} a zone paints with instead (North Felwood's demon wastes)."""
    tmp = Path(tempfile.mkdtemp(prefix="av_mat_"))
    provisional = []
    overrides = overrides or {}
    # a map's own extra materials (EXTRA_MATERIALS on the zone module) are stems the base sheet doesn't have
    for stem in list(AV_SHEET) + [k for k in overrides if k not in AV_SHEET]:
        if stem in overrides:
            synth(stem, sheet={stem: overrides[stem]}).save(tmp / f"{stem}.png")
            continue
        real = REAL_DIR / f"{stem}.png"
        if real.exists():
            Image.open(real).convert("RGB").resize((SIZE, SIZE), Image.LANCZOS).save(tmp / f"{stem}.png")
            continue
        synth(stem).save(tmp / f"{stem}.png")
        provisional.append(stem)
    return tmp, provisional


MATERIALS = {
    "floor":   ("av_forest_floor", "av_fern_floor", 1.0),
    "grass":   ("av_forest_grass", None, 1.0),
    "fern":    ("av_fern_floor", None, 1.0),
    "root":    ("av_root_earth", None, 1.0),
    "mulch":   ("av_needle_mulch", None, 1.0),
    "bell":    ("av_bluebell", None, 1.0),
    "road":    ("av_road_centre", "av_road_edge", 1.0),
    "verge":   ("av_road_edge", None, 1.0),
    "paving":  ("av_elven_paving", "av_mossy_cobble", 1.0),
    "plaza":   ("av_plaza_stone", None, 1.0),
    "rocky":   ("av_rocky_ground", None, 1.0),
    "stream":  ("av_stream_bed", None, 1.0),
    "mud":     ("av_lake_mud", None, 1.0),
    "lake_s":  ("av_lake_shallow", None, 1.0),
    "lake_d":  ("av_lake_deep", None, 1.0),
    "moon_s":  ("av_moon_water", None, 1.0),
    "moon_d":  ("av_moon_deep", None, 1.0),
    "moonrim": ("av_moon_rim", None, 1.0),
    "sea_s":   ("av_sea_shallow", None, 1.0),
    "sea_d":   ("av_sea_deep", None, 1.0),
    "beach":   ("av_beach", None, 1.0),
    "wet":     ("av_wet_sand", None, 1.0),
    "cliff_a": ("av_cliff_a", "av_cliff_b", 1.0),
    "cliff_d": ("av_cliff_b", None, 1.0),
    "canopy":  ("av_canopy", None, 1.0),
    "scorch":  ("av_scorched", None, 1.0),
    "burned":  ("av_burned_forest", None, 1.0),
    "fel":     ("av_fel_earth", None, 1.0),
    "corrupt": ("av_corrupt_ground", None, 1.0),
    "satyr":   ("av_satyr_earth", None, 1.0),
}


def _tile_soft(P, tiles, key):
    """Smooth mask-grid field (about -1..1) from a list of (x, y) tile coords."""
    g = np.zeros((P.H, P.W), np.float32)
    for (x, y) in tiles:
        g[y, x] = 1.0
    return P.tile_mask(g, threshold=0.5, noise_amp=0.10, key=key, sigma=0.9, soft=True).astype(np.float32)


def build_scores(P, M):
    """M = the zone module (handbuilt_ashenvale_west or _east) providing SPEC and the plan data."""
    S = {}
    gx, gy = P.gx, P.gy
    spec = M.SPEC
    wp = P.warp("regions", amp_tiles=2.4, scale=13.0)
    n_big = P.noise(11.0, "big", octaves=3)
    n_big2 = P.noise(14.0, "big2", octaves=3)
    n_mid = P.noise(5.0, "mid", octaves=3)
    n_fine = P.noise(2.0, "fine", octaves=2)

    F = spec.fields(gx, gy)
    wob = (P.noise(3.0, "shorewob", octaves=3) - 0.5) * 0.9
    sh_ext, dp_ext = F["shallow"].astype(np.float32), F["deep"].astype(np.float32)
    cliff = F["cliff"].astype(np.float32)
    woods = F["woods"].astype(np.float32)

    # tiles sealed by seal_unreachable: collision-only cliffs that must LOOK like walls (canopy / deep water)
    sl = getattr(P, "sealed_land", None)
    sw_t = getattr(P, "sealed_water", None)
    if sl:
        woods = np.maximum(woods, 1.4 * _tile_soft(P, sl, "sealland") + 0.4)
        woods = np.where(_tile_soft(P, sl, "sealland") > 0.02, np.maximum(woods, 1.2), woods).astype(np.float32)
    if sw_t:
        dp_ext = np.maximum(dp_ext, 1.4 * _tile_soft(P, sw_t, "sealwater") + 0.2).astype(np.float32)

    cliff_f = np.clip(cliff * 0.5, -0.4, 0.6).astype(np.float32)
    woods_f = np.clip(woods * 0.5, -0.4, 0.6).astype(np.float32)
    sw = (sh_ext + wob).astype(np.float32)
    d_water_out = np.maximum(-sw, 0)
    d_water_in = np.maximum(sw, 0)
    d_cliff_out = ndi.gaussian_filter(np.maximum(-cliff, 0), 1.2)
    d_cliff_in = ndi.gaussian_filter(np.maximum(cliff, 0), 1.2)
    d_woods_out = ndi.gaussian_filter(np.maximum(-woods, 0), 1.2)
    d_woods_in = ndi.gaussian_filter(np.maximum(woods, 0), 1.2)
    P.fields = dict(cliff=cliff, d_wo=d_water_out, d_wi=d_water_in, d_co=d_cliff_out, d_ci=d_cliff_in,
                    cf=cliff_f, wf=woods_f, d_fo=d_woods_out, d_fi=d_woods_in)

    # -------- the forest floor: dark mossy base, lighter grass in clearings, ferns / roots / needle mulch patches
    clear = np.maximum.reduce([P.blob(cx, cy, rx * 1.05, ry * 1.05, 0.8, wp) for (cx, cy, rx, ry) in M.CLEARINGS])
    open_land = smoothstep(2.0, 12.0, d_woods_out)            # far from any massif -> sunlit
    S["floor"] = np.full_like(n_big, 0.62)
    S["grass"] = 0.15 + 0.85 * np.maximum(clear * (0.55 + 0.45 * smoothstep(0.3, 0.6, n_mid)),
                                          smoothstep(0.60, 0.78, n_big) * (0.35 + 0.65 * open_land))
    S["fern"] = 0.16 + 0.80 * smoothstep(0.62, 0.80, n_mid) * (0.45 + 0.55 * (1 - open_land))
    edge_w = 1 - smoothstep(0.2, 2.6, d_woods_out)            # at the foot of the massifs: gnarled roots
    S["root"] = 0.14 + 0.80 * np.maximum(edge_w * (0.55 + 0.45 * smoothstep(0.35, 0.6, n_fine)),
                                         smoothstep(0.72, 0.86, n_big2) * 0.6)
    S["mulch"] = 0.12 + 0.80 * smoothstep(0.64, 0.80, n_big2) * (0.4 + 0.6 * (1 - open_land))
    bells = [P.blob(*b, 0.75, wp) for b in getattr(M, "BLUEBELL_PATCHES", [])]
    S["bell"] = 0.05 + 0.95 * (np.maximum.reduce(bells) if bells else 0) * smoothstep(0.30, 0.55, n_fine)
    lawns = [P.blob(*b, 0.3, wp) for b in getattr(M, "LAWN_PATCHES", [])]   # whole lawns, not flower speckle
    if lawns:
        S["bell"] = np.maximum(S["bell"], 0.05 + 1.1 * np.maximum.reduce(lawns))
    rocky_skirt = (1 - smoothstep(0.6, 5.0, d_cliff_out)) * (0.4 + 0.6 * smoothstep(0.3, 0.6, n_mid))
    S["rocky"] = 0.08 + 0.9 * np.maximum(rocky_skirt, smoothstep(0.80, 0.92, n_big2) * 0.7)

    # -------- corruption / burned ground around the furbolg dens and satyr lairs
    cor = [P.blob(*b, 0.8, wp) for b in getattr(M, "CORRUPT_PATCHES", [])]
    burn = [P.blob(*b, 0.8, wp) for b in getattr(M, "BURNED_PATCHES", [])]
    cm = np.maximum.reduce(cor) if cor else np.zeros_like(n_big)
    bm = np.maximum.reduce(burn) if burn else np.zeros_like(n_big)
    if getattr(M, "burned_field", None):         # a map can paint its "burned" ground from a field (the Stormbank)
        bm = np.maximum(bm, M.burned_field(P, wp))
    P.fields["cm"] = cm.astype(np.float32)
    lush = getattr(M, "LUSH", 0.0)       # South Felwood: Kyle, 14 Nov: "make southern more vibrant"
    if lush:
        live = 1 - np.clip(cm * 1.4, 0, 1)
        S["grass"] = S["grass"] + lush * 0.55 * live * (0.5 + 0.5 * smoothstep(0.3, 0.7, n_mid))
        S["fern"] = S["fern"] + lush * 0.30 * live * smoothstep(0.45, 0.75, n_fine)
        S["bell"] = S["bell"] + lush * 0.22 * live * smoothstep(0.62, 0.82, n_big2)
        S["mulch"] = S["mulch"] - lush * 0.35 * live
        S["root"] = S["root"] - lush * 0.20 * live
    # Stonetalon East: inside the blast nothing living shows through the ash (BURN_SUPPRESS on the zone module)
    burn_k = getattr(M, "BURN_SUPPRESS", 0.0)
    if burn_k:
        for k in ("floor", "grass", "fern", "root", "mulch"):
            S[k] = S[k] - burn_k * bm
    dark_k = getattr(M, "DARK_SUPPRESS", 0.0)
    if dark_k:
        for k in ("floor", "grass", "fern", "root", "mulch", "bell"):
            S[k] = S[k] - dark_k * cm
    S["corrupt"] = 0.04 + 0.95 * cm * (0.6 + 0.4 * smoothstep(0.3, 0.6, n_mid))
    S["fel"] = 0.04 + 0.95 * cm * smoothstep(0.55, 0.78, n_fine) * smoothstep(0.1, 0.5, cm)
    S["burned"] = 0.04 + 0.95 * bm
    S["scorch"] = 0.04 + 0.95 * bm * smoothstep(0.55, 0.75, n_mid)
    S["satyr"] = 0.03 + 0.95 * getattr(M, "satyr_field", lambda P_, wp_: np.zeros_like(n_big))(P, wp)

    # -------- roads, paved gates, the moonwell's silver paving
    core, verge, _ = P.road_field(list(M.ROADS.values()))
    S["road"] = 0.05 + 1.3 * core
    S["verge"] = 0.08 + 0.95 * verge * (1 - core)
    pav = [P.blob(*b, 0.55, wp) for b in getattr(M, "PAVED_PATCHES", [])]
    S["paving"] = 0.04 + 1.1 * (np.maximum.reduce(pav) if pav else 0) * (0.9 + 0.1 * n_fine)
    if getattr(M, "paving_field", None):        # a map can pave whole built shapes (the Bastions' fort, quay and guns)
        S["paving"] = np.maximum(S["paving"], 0.04 + 1.1 * M.paving_field(P, wp))
    S["plaza"] = 0.03 + 1.1 * getattr(M, "plaza_field", lambda P_, wp_: np.zeros_like(n_big))(P, wp)

    # -------- water: sea / lakes & rivers / moon-pools
    sea_ext = M.sea(gx, gy) if getattr(M, "sea", None) else np.full_like(n_big, -99.0)
    sea_side = sea_ext > -3.0
    moon_zone = np.zeros_like(n_big, bool)
    for (cx, cy, r) in getattr(M, "MOON_POOLS", []):
        moon_zone |= (np.hypot(gx - cx, gy - cy) < r)
    lake_out = np.where(sea_side, 99.0, d_water_out)
    near_moon = np.where(moon_zone, d_water_out, 99.0)
    S["mud"] = 0.08 + 1.1 * (1 - smoothstep(0.35, 2.0, lake_out)) * (0.75 + 0.25 * n_fine)
    S["moonrim"] = 0.04 + 1.2 * (1 - smoothstep(0.2, 1.3, near_moon))
    sea_out = np.where(sea_side, d_water_out, 99.0)
    S["beach"] = 0.06 + 1.0 * (1 - smoothstep(1.0, 8.0, sea_out)) * (0.6 + 0.4 * smoothstep(0.25, 0.6, n_fine))
    S["wet"] = 0.06 + 1.1 * (1 - smoothstep(0.3, 1.7, sea_out))

    w_s = np.clip(sh_ext + wob, -4, 6)
    w_d = np.clip(dp_ext + wob, -6, 6)
    base_s = (1.6 + 10 * w_s).astype(np.float32)
    base_d = (1.6 + 10 * w_s + 2.5 * w_d).astype(np.float32)
    off = np.float32(-40.0)
    S["sea_s"] = np.where(sea_side, base_s, off).astype(np.float32)
    S["sea_d"] = np.where(sea_side, base_d, off).astype(np.float32)
    S["lake_s"] = np.where(sea_side | moon_zone, off, base_s).astype(np.float32)
    S["lake_d"] = np.where(sea_side | moon_zone, off, base_d).astype(np.float32)
    S["moon_s"] = np.where(moon_zone & ~sea_side, base_s, off).astype(np.float32)
    S["moon_d"] = np.where(moon_zone & ~sea_side, base_d, off).astype(np.float32)
    # fords: the river is wadeable here, show the pebble bed through the water
    near_ford = np.zeros_like(n_big)
    for (fx, fy, fr) in spec.fords:
        near_ford = np.maximum(near_ford, np.clip(1 - np.hypot(gx - fx, gy - fy) / fr, 0, 1))
    S["stream"] = (-2.0 + 12 * np.clip(sw + 0.4, 0, 1) * near_ford + 0.6 * near_ford).astype(np.float32)
    S["stream"] = np.maximum(S["stream"], (0.04 + 0.9 * (1 - smoothstep(0.0, 0.9, d_water_in)) *
                                            smoothstep(0.0, 0.3, d_water_in) * near_ford).astype(np.float32))
    knock = smoothstep(0.0, 0.7, sw)
    for k in ("floor", "grass", "fern", "root", "mulch", "bell", "rocky", "corrupt", "fel", "burned", "scorch",
              "satyr", "road", "verge", "paving", "plaza", "beach", "wet", "mud", "moonrim"):
        S[k] = (S[k] - 14.0 * knock).astype(np.float32)
    S["lake_s"] = (S["lake_s"] - 6.0 * near_ford * np.clip(1 - np.maximum(sw, 0) * 1.5, 0, 1)).astype(np.float32)

    # a sky map's walkable cloud (the Sunward Crown): the ground's own materials don't show on it at all
    sup = getattr(M, "ground_suppress", None)
    if sup is not None:
        m = sup(gx, gy)
        for k in ("floor", "grass", "fern", "root", "mulch", "bell", "rocky", "corrupt", "fel", "road", "verge",
                  "beach", "wet", "mud", "moonrim"):
            S[k] = (S[k] - 3.0 * m).astype(np.float32)

    # -------- cliffs (rock) and the dense-woods canopy (both impassable, drawn differently)
    depth_dark = smoothstep(2.0, 9.0, d_cliff_in)
    cs = 1.6 + 12 * cliff_f
    S["cliff_a"] = (cs - 1.0 * depth_dark).astype(np.float32)
    S["cliff_d"] = (cs - 2.6 + 2.6 * depth_dark).astype(np.float32)
    S["canopy"] = (1.6 + 12 * woods_f).astype(np.float32)
    cl_k = smoothstep(0.0, 0.30, cliff_f)
    wd_k = smoothstep(0.0, 0.30, woods_f)
    for k in list(S):
        if k.startswith("cliff_") or k == "canopy":
            continue
        S[k] = (S[k] - 14.0 * cl_k - 14.0 * wd_k - (40.0 * smoothstep(0.0, 1.2, cliff) if k.endswith(("_s", "_d")) else 0.0)
                ).astype(np.float32)
    # a mesa wins over a woods blob where both overlap, and vice versa the canopy must not paint over rock
    S["canopy"] = (S["canopy"] - 16.0 * cl_k).astype(np.float32)
    S["cliff_a"] = (S["cliff_a"] - 16.0 * wd_k * (1 - cl_k)).astype(np.float32)
    S["cliff_d"] = (S["cliff_d"] - 16.0 * wd_k * (1 - cl_k)).astype(np.float32)
    if getattr(M, "elevation", None):
        P.relief = _relief(M, gx, gy)
    return S


#: RELIEF, for a map that defines elevation(gx, gy) in tiles (tools/handbuilt_mulgore_quillboar_ground.py first, 30 Nov
#: 2026). The method is Southern Thousand Needles' (tools/bake_southern_needles.py): the light IS the elevation. A
#: hillshade with the sun in the NORTH-WEST (faces turned that way lit, the south-east faces dark), the shadow each
#: wall throws across the ground below it, and ENCLOSURE: a floor hemmed in by rock on both sides sits in shade, which
#: is what makes a ravine read deep from straight above. Kyle, 30 Nov 2026: "a ravine is not a prop, its a massive
#: gorge you bake into the land", and "you know how to make deep ravines".
RELIEF_SHADOW_STEPS = 12


def _relief(M, gx, gy):
    from scipy import ndimage as _ndi
    mpt = int(round(gx.shape[1] / M.W))                       # mask cells per tile
    p, st = 9 * mpt, 3 * mpt // 4                             # (every step below is a whole number of cells, so the land's asked for once)
    assert st * 4 == 3 * mpt
    x0, y0, h, w = float(gx[0, 0]), float(gy[0, 0]), *gx.shape
    wx, wy = np.meshgrid(x0 + np.arange(-p, w + mpt) / mpt, y0 + np.arange(-p, h + mpt) / mpt)
    wide = np.asarray(M.elevation(wx, wy), np.float32)
    cut = lambda dx, dy: wide[p + dy:p + dy + h, p + dx:p + dx + w]                          # noqa: E731
    elev = cut(0, 0)
    dzdx = ((cut(mpt, 0) - cut(-mpt, 0)) * 0.5).astype(np.float32)
    dzdy = ((cut(0, mpt) - cut(0, -mpt)) * 0.5).astype(np.float32)
    shadow = np.zeros_like(elev)
    for k in range(1, RELIEF_SHADOW_STEPS + 1):
        shadow = np.maximum(shadow, smoothstep(0.3, 1.8, cut(-k * st, -k * st) - elev - k * 0.22))
    high = smoothstep(0.6, 1.4, elev)
    around = _ndi.gaussian_filter(high, sigma=3.0 * mpt)
    enclosure = (around * (1 - high)).astype(np.float32)
    return dict(dzdx=dzdx, dzdy=dzdy, shadow=shadow.astype(np.float32), enclosure=enclosure, high=high)


def _light_relief(rgb, X, Y, P):
    R = P.relief
    sf = lambda a: P.sample_field(a, X, Y)                     # noqa: E731
    shade = np.clip(1.0 + 0.42 * (sf(R["dzdx"]) * 0.70 + sf(R["dzdy"]) * 0.70), 0.45, 1.35)
    rgb = rgb * shade[..., None]
    sh = sf(R["shadow"])[..., None]
    rgb = rgb * (1.0 - 0.48 * sh) * (1.0 - sh + sh * np.array([0.90, 0.92, 1.06], np.float32))
    enc = smoothstep(0.18, 0.55, sf(R["enclosure"]))[..., None]
    rgb = rgb * (1.0 - 0.42 * enc)
    rgb = rgb * (1.0 + 0.10 * sf(R["high"]))[..., None]         # the tops catch the light
    return rgb


def drop_depth(rgb, X, Y, drop):
    """Make the drop read as a long way down (docs/worldtree_brief.md, "How it's drawn"): what's far below fades toward
    the haze of height, the boughs throw a soft shadow down onto it from the top-left light, and the bark darkens where
    each bough rounds away at its edge. drop = {"sea": the module's sea field, "haze": RGB, "fade": 0..1,
    "shadow": (dx, dy) in tiles, "sat": how much colour distance leaves (0.55 by default; the city keeps its lanterns)}."""
    sea = drop["sea"]
    gx, gy = X / TILE_PX, Y / TILE_PX
    s = sea(gx, gy)
    below = smoothstep(-0.3, 0.9, s)                                     # 1 over the drop
    far = smoothstep(0.0, 10.0, s)                                       # deeper into the void, further down
    haze = np.array(drop.get("haze", (104, 142, 128)), np.float32)
    k = (drop.get("fade", 0.42) + 0.18 * far) * below
    lum = rgb.mean(axis=2, keepdims=True)
    flat = lum + (rgb - lum) * drop.get("sat", 0.55)                  # distance takes the colour out
    rgb = rgb * (1 - below[..., None]) + flat * below[..., None]
    rgb = rgb * (1 - k[..., None]) + haze * k[..., None]
    dx, dy = drop.get("shadow", (3.0, 5.0))
    cast = 1 - smoothstep(-3.0, 3.5, sea(gx - dx, gy - dy))              # bark up-left of here shades the canopy
    rgb = rgb * (1 - 0.42 * cast * below)[..., None]
    rim = smoothstep(-2.2, 0.0, s) * (1 - below)                         # the bough's edge falling away
    rgb = rgb * (1 - 0.38 * rim)[..., None]
    return rgb


def sky_cut(rgb, X, Y, P):
    """A sky map's drop, cut out (M.SKY; docs/worldtree_brief.md, "How it's drawn"). The ground stays where the land is,
    the drop goes clear so the renderer's cloud sea shows through, and under each island's southern edge its rock
    underside hangs down into the void, darkening and thinning away (the camera looks a little north, so the south
    face is the one you see): "Edges sell the height." Where the land is walkable cloud (SKY["cloud"], a function of
    tile x, y giving 0..1; the Sunward Crown's shelf), there's no rock under it: the cloud's edge is soft, and what
    hangs below it is a short, pale billow fading out. Returns (rgb, alpha 0..1)."""
    sky = P.sky_spec
    sea = sky["sea"]
    cloud_fn = sky.get("cloud")
    gx, gy = X / TILE_PX, Y / TILE_PX
    s = sea(gx, gy)
    cl_here = cloud_fn(gx, gy) if cloud_fn else np.zeros_like(s)
    land = 1 - smoothstep(-0.35 - 0.9 * cl_here, 0.25, s)
    depth = float(sky.get("underside", 4.0))
    depth_c = float(sky.get("cloud_underside", 2.2))
    under = np.zeros_like(s)
    under_c = np.zeros_like(s)
    for d in np.linspace(0.35, depth, 10):
        above = 1 - smoothstep(-0.3, 0.3, sea(gx, gy - d))               # land d tiles north of here
        under = np.maximum(under, above * (1 - d / depth) ** 0.8)
        if cloud_fn is not None and d <= depth_c:
            under_c = np.maximum(under_c, above * np.clip(1 - d / depth_c, 0, 1) ** 1.6)
    under = under * (1 - land)
    under_c = under_c * (1 - land)
    cl_above = cloud_fn(gx, gy - 1.0) if cloud_fn else np.zeros_like(s)
    # the rock: the map's cliff stone stretched down the face, banded, with a few roots and drips hanging lower
    tex = P.tex(sky.get("rock") or MATERIALS["cliff_a"][0])
    sx = (X % TEX).astype(np.int32)
    sy = ((Y * 0.45) % TEX).astype(np.int32)
    rock = tex[sy, sx].astype(np.float32)
    band = 0.80 + 0.20 * np.sin(Y / TILE_PX * 2.3 + P.sample_field(P.noise(5.0, "strata"), X, Y) * 3.0)
    rock = rock * band[..., None] * (0.38 + 0.55 * under)[..., None]
    roots = smoothstep(0.62, 0.80, P.sample_field(P.noise(1.3, "roots", octaves=1), X * 4.0, Y * 0.25))
    under_a = np.clip(under * 1.15 + roots * under * 0.5, 0, 1)
    if cloud_fn is not None:
        # the cloud's underside: its own texture squashed down, a little shadowed and blue, fading to nothing
        ctex = P.tex(sky.get("cloud_tex") or MATERIALS["satyr"][0])
        csy = ((Y * 0.6) % TEX).astype(np.int32)
        puff = ctex[csy, sx].astype(np.float32) * (0.72 + 0.22 * under_c)[..., None]
        puff = puff * np.array([0.96, 0.98, 1.04], np.float32)
        k = cl_above[..., None]
        rock = rock * (1 - k) + puff * k
        under_a = under_a * (1 - cl_above) + np.clip(under_c * 0.9, 0, 1) * cl_above
    rgb = rgb * land[..., None] + rock * (1 - land)[..., None]
    rim = smoothstep(-1.0, 0.0, s) * land                                 # the lip darkens where it rounds over
    rgb = rgb * (1 - 0.30 * rim * (1 - cl_here) + 0.06 * rim * cl_here)[..., None]
    lift = float(sky.get("cloud_lift", 0.0))     # walkable cloud lit brighter than the ground's shading leaves it
    if lift:
        rgb = rgb * (1 + lift * cl_here * land)[..., None]
    if cloud_fn is not None:
        # WALKABLE CLOUD THAT LOOKS SOLID. Kyle, 21 Nov 2026, on the Sunward Crown: "the cloud tiles... need to APPEAR
        # dense....right now it looks like im out of bounds... if we use cloud tiles they need to LOOK solid". The
        # shelf used the same soft cumulus as the sky far below, so standing on it read as standing on nothing. Now
        # it's shaded as a surface: big soft mounds lit from the top left, with shadow pooling in the dips between
        # them, so it reads as ground you could kick. Only where the cloud is land (cl_here * land); the drop and
        # the rock islands are untouched.
        hf = P.noise(4.5, "cloud_relief", octaves=2)
        h = P.sample_field(hf, X, Y)
        e = TILE_PX * 0.35
        hx = P.sample_field(hf, X + e, Y) - P.sample_field(hf, X - e, Y)
        hy = P.sample_field(hf, X, Y + e) - P.sample_field(hf, X, Y - e)
        relief = 1.0 - 1.7 * (0.5 * hx + hy)               # facing the top light brightens, away darkens
        relief = relief * (0.86 + 0.20 * h)                # the dips between mounds sit in a little shadow
        k = (cl_here * land)[..., None]
        rgb = rgb * (1 - k) + rgb * np.clip(relief, 0.76, 1.16)[..., None] * k
        # a firm, slightly shadowed lip where the cloud ends, so its edge reads as an edge
        lip = smoothstep(-1.4, -0.2, s) * (1 - smoothstep(-0.2, 0.3, s)) * cl_here
        rgb = rgb * (1 - 0.22 * lip)[..., None]
    alpha = np.maximum(land, under_a)
    side = float(sky.get("side_drop", 0.0))
    if side:
        # EVERY EDGE A DROP, NOT JUST THE SOUTH ONE (Kyle, 29 Nov 2026, at the Shardcut's gorge: "I want an obvious
        # distance from the walkable ground to the gorge"). The underside above only hangs off southern edges, so a
        # gorge running north to south had nothing at its sides: the paving just met the crystals. Now the land's lip
        # catches a hard pale line, and the void beside it falls into shadow for `side` tiles, the depths in its lee.
        lip = smoothstep(-1.1, -0.55, s) * (1 - smoothstep(-0.55, -0.1, s)) * land
        rgb = rgb + (np.float32(sky.get("lip_light", 34.0)) * lip)[..., None]
        shadow = (1 - smoothstep(0.0, side, s)) ** 1.4 * (1 - land) * (1 - under_a)
        k = np.clip(float(sky.get("side_dark", 0.72)) * shadow, 0, 1)
        dark = np.array(sky.get("side_col", (6, 8, 20)), np.float32)
        a_new = alpha + k * (1 - alpha)
        rgb = np.where(a_new[..., None] > 0,
                       (rgb * alpha[..., None] + dark * (k * (1 - alpha))[..., None]) / np.maximum(a_new, 1e-4)[..., None],
                       rgb)
        alpha = a_new
    return rgb, alpha


def post(rgb, X, Y, P):
    f = P.fields
    sf = lambda a: P.sample_field(a.astype(np.float32), X, Y)
    d_co, d_ci = sf(f["d_co"]), sf(f["d_ci"])
    d_wo, d_wi = sf(f["d_wo"]), sf(f["d_wi"])
    d_fo, d_fi = sf(f["d_fo"]), sf(f["d_fi"])
    # twilight dapple: big slow light patches under the canopy plus a little fine mottling
    dap = P.sample_field(P.noise(7.0, "dapple", octaves=3), X, Y)
    lum_n = P.sample_field(P.noise(18.0, "lumlow", octaves=2), X, Y)
    shade = (0.86 + 0.26 * dap) * (0.96 + 0.08 * lum_n)
    shade *= 1 - 0.26 * (1 - smoothstep(0.0, 1.7, d_co))      # rock: dark foot
    shade *= 1 - 0.26 * smoothstep(1.5, 11.0, d_ci)
    shade *= 1 - 0.30 * (1 - smoothstep(0.0, 2.6, d_fo))      # woods: shadow pooled at the treeline
    shade *= 1 - 0.40 * smoothstep(1.5, 10.0, d_fi)           # ... and deep inside the massif
    cf = sf(f["cf"])
    lip = smoothstep(0.0, 0.03, cf) * (1 - smoothstep(0.03, 0.14, cf))
    wf = sf(f["wf"])
    wl = smoothstep(0.0, 0.03, wf) * (1 - smoothstep(0.03, 0.12, wf))
    rgb = rgb * shade[..., None] + 26 * lip[..., None] + 12 * wl[..., None]
    wet = (1 - smoothstep(0.0, 1.0, d_wo)) * smoothstep(0.0, 0.25, d_wo)
    rgb *= (1 - 0.14 * wet)[..., None]
    foam = (1 - smoothstep(0.0, 0.30, d_wo + d_wi)) * 0.26
    foam = foam * (1 - smoothstep(-0.05, 0.12, cf))
    for (cx, cy, r) in getattr(P, "no_foam", None) or ():        # tar and lava don't foam at the edge (Un'Goro)
        foam = foam * smoothstep(r - 1.0, r, np.hypot(X / TILE_PX - cx, Y / TILE_PX - cy))
    drop = getattr(P, "drop", None)
    if drop:
        # a map over a long fall (the World Tree's tiers, M.DROP): the module's sea field is the drop, so no surf
        s_here = drop["sea"](X / TILE_PX, Y / TILE_PX)
        foam = foam * smoothstep(0.6, 2.2, np.abs(s_here))
    rgb = rgb * (1 - foam[..., None]) + np.array([225, 240, 240], np.float32) * foam[..., None]
    if drop:
        rgb = drop_depth(rgb, X, Y, drop)
    rgb = rgb * np.array([0.97, 0.99, 1.04], np.float32)       # cool twilight cast
    grade = getattr(P, "grade", None)
    if grade:
        # Living ground gets more colour and light; the corruption keeps its sick, dim cast.
        sat, val = grade
        live = 1 - np.clip(sf(f["cm"]) * 1.4, 0, 1)
        lum = rgb.mean(axis=2, keepdims=True)
        k_s = (1 + (sat - 1) * live)[..., None]
        k_v = (1 + (val - 1) * live)[..., None]
        rgb = (lum + (rgb - lum) * k_s) * k_v
    if getattr(P, "relief", None) is not None:
        rgb = _light_relief(rgb, X, Y, P)
    tint = getattr(P, "tint", None)
    if tint:
        # a colour cast over the whole map (Mulgore's stand-in ground, pushed toward the eclipse's dried red)
        rgb = rgb * np.array(tint, np.float32)
    lift = getattr(P, "lift", None)
    if lift:
        # the whole map, corruption and all (North Felwood: its blighted textures are dark at source)
        sat, val = lift
        lum = rgb.mean(axis=2, keepdims=True)
        rgb = (lum + (rgb - lum) * sat) * val
    light = getattr(P, "light", None)
    if light:
        # a map's own light, last of all (the Cloudbreak: fog at the foot of the climb, gold at the top)
        rgb = light(rgb, X / TILE_PX, Y / TILE_PX)
    return rgb


def bake(zone="west", preview=None, scale=4, only=None):
    if zone == "west":
        from tools import handbuilt_ashenvale_west as M
    elif zone == "felwood_south":
        # South Felwood is "high level Ashenvale" (Kyle, 14 Nov): the same materials and the same painter,
        # with more of the corruption palette as it runs north.
        from tools import handbuilt_felwood_south as M
    elif zone == "felwood_north":
        # North Felwood is the demon wastes: the same painter and plan, painted from the corruption
        # palette (NORTH_SHEET) so nothing in it reads as living forest.
        from tools import handbuilt_felwood_north as M
    elif zone == "wpl_south":
        # South Western Plaguelands (docs/plaguelands_design.md)
        from tools import handbuilt_wpl_south as M
    elif zone == "wpl_north":
        from tools import handbuilt_wpl_north as M
    elif zone == "epl_west":
        from tools import handbuilt_epl_west as M
    elif zone == "epl_east":
        from tools import handbuilt_epl_east as M
    elif zone == "stonetalon_west":
        from tools import handbuilt_stonetalon_west as M
    elif zone == "azshara_west":
        # West Azshara (docs/azshara_brief.md): autumn forest, Kyle's Azshara ground sheet (AZSHARA_SHEET)
        from tools import handbuilt_azshara_west as M
    elif zone == "dawnhaven_amberleaf":
        # Amberleaf Glade (docs/dawnhaven_brief.md): Dawnhaven's south, gold autumn (AMBERLEAF_SHEET)
        from tools import handbuilt_dawnhaven_amberleaf as M
    elif zone == "dawnhaven_duskfall":
        # Duskfall Woods: Dawnhaven's north, red autumn (DUSKFALL_SHEET)
        from tools import handbuilt_dawnhaven_duskfall as M
    elif zone == "dawnhaven_dawnrest":
        # Dawnrest: the waystation town on the road in, Duskfall's red autumn (DUSKFALL_SHEET)
        from tools import handbuilt_dawnhaven_dawnrest as M
    elif zone == "azshara_east":
        # East Azshara (docs/azshara_brief.md): the drowned coast (AZSHARA_EAST_SHEET)
        from tools import handbuilt_azshara_east as M
    elif zone == "azshara_central":
        # Central Azshara (docs/azshara_brief.md): the leylines, Eldarath and the Bay of Storms (AZSHARA_CENTRAL_SHEET)
        from tools import handbuilt_azshara_central as M
    elif zone == "deadwind_west":
        # Deadwind West (docs/deadwind_quest_plan.md): the tunnel, the dead forest, Morgan's Plot, the ogres (DEADWIND_SHEET)
        from tools import handbuilt_deadwind_west as M
    elif zone == "deadwind_east":
        # Deadwind East: the gorge, broken time, Karazhan's crag and the rupture under the wheel (DEADWIND_EAST_SHEET)
        from tools import handbuilt_deadwind_east as M
    elif zone.startswith(("underbed", "home_", "caverns_", "silithus_", "ungoro_", "sea_", "feralas_", "worldtree_", "caelora_", "mulgore_", "winterspring_", "wetlands_", "badlands_", "gorge_", "the_cauldron", "east_steppes", "west_steppes", "the_scorch", "desolace_")):
        # Feralas (docs/feralas_brief.md): the three open maps, FERALAS_SHEET / FERALAS_COAST_SHEET
        import importlib
        M = importlib.import_module(f"tools.handbuilt_{zone}")
    elif zone == "stonetalon_east":
        # Stonetalon East: the blast zone, painted from the Aspen materials (STONETALON_SHEET)
        from tools import handbuilt_stonetalon_east as M
    else:
        from tools import handbuilt_ashenvale_east as M
    sheet = dict(ZONE_SHEETS.get(zone) or getattr(M, "SHEET", None) or {})          # the Caverns keep theirs with the map
    # a map may bring materials of its own (the Tilting Fields' crop strips): {key: (stem, sheet entry)}, scored by its
    # extra_scores(P, S) after the shared scores are built
    extra = getattr(M, "EXTRA_MATERIALS", None) or {}
    for key, (stem, entry) in extra.items():
        sheet[stem] = entry
    mat_dir, provisional = build_material_dir(sheet or None)
    if provisional:
        print(f"PROVISIONAL textures for {len(provisional)} materials: {', '.join(provisional[:8])}...")
    P = Painter(M.W, M.H, mat_dir, seed=2101)
    # build the layout once so sealed pockets are painted as walls
    L = M.build_layout()
    P.sealed_land = getattr(L, "sealed_land", [])
    P.sealed_water = getattr(L, "sealed_water", [])
    P.grade = getattr(M, "GRADE", None)
    P.no_foam = getattr(M, "NO_FOAM", None)
    P.lift = getattr(M, "LIFT", None)
    P.tint = getattr(M, "TINT", None)
    P.relief = None
    P.light = getattr(M, "LIGHT", None)
    P.drop = dict(getattr(M, "DROP"), sea=M.sea) if getattr(M, "DROP", None) else None
    if getattr(M, "SKY", None):
        # a sky map: the drop is cut out and the cloud sea is the renderer's (ui/tilemap_renderer._draw_sky)
        P.sky_spec = dict(M.SKY, sea=M.sea)
        P.sky = sky_cut
        P.drop = None
    scores = build_scores(P, M)
    out = ROOT / M.BAKED_DIR
    mats = MATERIALS
    if extra:
        mats = dict(MATERIALS)
        for key, (stem, _entry) in extra.items():
            mats[key] = (stem, None, 1.0)
        scores.update(M.extra_scores(P, scores))
    if getattr(P, "sky_spec", None) and P.sky_spec.get("cloud"):
        # Walkable cloud drawn at near scale, its puffs a few tiles across, so it reads as cloud right under your
        # feet and not as the cloud sea a mile below (Kyle, 21 Nov 2026: "if we use cloud tiles they need to LOOK
        # solid"). Only the sky maps; the satyr earth this slot paints elsewhere keeps its scale.
        mats = dict(mats)               # keep the map's own materials (the Stonefallen has both)
        a, b, sc_ = mats["satyr"]
        mats["satyr"] = (a, b, sc_ * float(P.sky_spec.get("cloud_scale", 2.6)))
    written = P.bake(mats, scores, out, chunk_tiles=20, post=post, only=only)
    print(f"baked {len(written)} chunks -> {out}")
    if preview:
        full = Image.new("RGB", (M.W * TILE_PX, M.H * TILE_PX))
        for fn, cx, cy, w, h in written:
            im = Image.open(fn)
            if im.mode == "RGBA":          # a sky map: preview it over a flat sky blue so the cut reads
                bg = Image.new("RGBA", im.size, (150, 185, 225, 255))
                bg.alpha_composite(im)
                im = bg.convert("RGB")
            full.paste(im, (cx * TILE_PX, cy * TILE_PX))
        full.resize((M.W * scale, M.H * scale), Image.LANCZOS).save(preview)
        print("preview", preview)


def main():
    preview = None
    if "--preview" in sys.argv:
        preview = sys.argv[sys.argv.index("--preview") + 1]
    sc = int(sys.argv[sys.argv.index("--scale") + 1]) if "--scale" in sys.argv else 4
    zone = next((a for a in sys.argv if a.startswith(("caverns_", "underbed", "home_"))), None) or next((z for z in ("silithus_east", "silithus_south", "silithus_west", "ungoro_basin", "ungoro_understory", "ungoro_run", "ungoro_ridge", "desolace_north", "desolace_middle", "desolace_south", "sea_pearl_lagoon", "sea_outer_reef", "sea_sunlit_canopy", "sea_kelp_halls", "sea_holdfasts", "sea_reef_wall", "sea_coral_gardens", "sea_brine_marches", "sea_glow_plains", "sea_lantern_trench", "sea_bellmoor", "sea_tidelight", "sea_lastglow", "sea_white_reef", "sea_bakunawa_cradle", "sea_ryugu_ruin", "sea_taniwha_deep", "sea_challenger_deep", "east_steppes", "west_steppes", "the_scorch", "the_cauldron", "gorge_rim", "badlands_north", "badlands_south", "wetlands_north", "wetlands_south", "caelora_ardenhall", "caelora_tilting_fields", "caelora_rootdark", "caelora_stonefallen", "caelora_stormbelt", "caelora_veyrward_march", "caelora_drydock_reach", "caelora_ribhold", "caelora_wardenrise", "caelora_rodhaven", "caelora_kindlewatch", "caelora_lanternhang", "caelora_bracewell", "caelora_crownlands", "caelora_shardcut_north", "caelora_shardcut_south", "caelora_low_hoist", "caelora_coffer_ring", "caelora_lowstair", "caelora_lenswold", "caelora_loftwood", "caelora_gilded_canopy", "caelora_anchorhold", "caelora_shattered_reaches", "caelora_white_expanse", "caelora_lumen_reach", "worldtree_fading_firmament", "worldtree_ascendant_bastions", "worldtree_aurelion", "worldtree_anchorfields", "worldtree_celestial_expanse", "worldtree_halcyon_rest", "worldtree_keelstone", "worldtree_dawnspear_wreck", "worldtree_lastlight", "worldtree_spearhold", "worldtree_mossroof", "worldtree_heartwatch", "worldtree_highrest", "worldtree_lenswatch", "worldtree_sunward_crown", "worldtree_cloudbreak", "worldtree_upper_boughs", "worldtree_middle_boughs", "worldtree_great_settlement", "worldtree_lower_boughs", "worldtree_rootwater_isle", "mulgore_quillboar_ground", "mulgore_narache", "mulgore_bloodhoof", "mulgore_west", "mulgore_north", "winterspring_west", "winterspring_east", "winterspring_north", "winterspring_south", "feralas_high_wilderness", "feralas_forgotten_coast", "feralas_twin_colossals", "deadwind_west", "deadwind_east", "azshara_east", "azshara_central", "azshara_west", "dawnhaven_amberleaf", "dawnhaven_dawnrest", "dawnhaven_duskfall", "wpl_south", "wpl_north", "epl_west", "epl_east", "felwood_north", "felwood_south", "stonetalon_east", "stonetalon_west", "east") if z in sys.argv), "west")
    only = None
    if "--region" in sys.argv:       # x0,y0,x1,y1 in tiles: bake only the 20x20 chunks touching it (fast look-dev)
        x0, y0, x1, y1 = map(int, sys.argv[sys.argv.index("--region") + 1].split(","))
        only = {(cx, cy) for cx in range(x0 // 20 * 20, x1 + 1, 20) for cy in range(y0 // 20 * 20, y1 + 1, 20)}
    bake(zone, preview, sc, only)


if __name__ == "__main__":
    main()
