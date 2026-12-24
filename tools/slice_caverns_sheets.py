"""
Cut Kyle's sheets of 24 Dec 2026 (docs/caverns_art_prompts.md): props CP1 to CP3, buildings CB1, creatures CC1, CC2, CX1 and CX2,
people CN1, the two gods CG1, and Moonglade's bosses MD1. Ground (CT1, CT2), icons (CM1) and backdrops (CG-A to CG-D) have
tools/install_caverns_art.py.

    python3 tools/slice_caverns_sheets.py DIR_WITH_SHEETS OUT_DIR
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

from slice_silithus_sheets import key

CP1 = ["cv_beast_skull", "cv_weapon_rack", "cv_firepit", "cv_feast_table", "cv_antler_chair", "cv_hide_map",
       "cv_hourglass", "cv_sand_fountain", "cv_crack_gold", "cv_crack_violet", "cv_crack_red", "cv_saddle_pile",
       "cv_wave_great", "cv_wave_small", "cv_splash", "cv_boat_on_swell", "cv_gulls", "cv_kite",
       "cv_wind_tree", "cv_lighthouse_lamp", "cv_picnic", "cv_signpost", "cv_whale", "cv_stopped_clock",
       "cv_driftwood", "cv_tide_rocks", "cv_beach_hut", "cv_rowboat", "cv_washing", "cv_amber_fire"]
CP2 = ["cv_giant_fern", "cv_giant_dandelion", "cv_giant_toadstools", "cv_seed_pod", "cv_giant_flower", "cv_four_leaf_tree",
       "cv_great_chisel", "cv_great_hammer", "cv_spare_peak", "cv_spare_boulders", "cv_river_coil", "cv_half_bear",
       "cv_clay_shelf", "cv_clay_animals", "cv_plumb_frame", "cv_first_egg", "cv_warm_stone", "cv_footprint_pond",
       "cv_ivy_gate_tower", "cv_ivy_barricade", "cv_ivy_roost", "cv_ivy_statue", "cv_ivy_hut", "cv_shop_counter",
       "cv_rain_drum", "cv_ivy_weapons", "cv_flower_cauldron", "cv_bone_signpost", "cv_ivy_stair", "cv_anvil_tree"]
CP3 = ["cv_court_throne", "cv_court_decanter", "cv_court_chandelier", "cv_court_table", "cv_court_fountain", "cv_court_screen",
       "cv_court_roses", "cv_court_harp", "cv_court_cage", "cv_court_mirror", "cv_court_vials", "cv_court_bust",
       "cv_court_window", "cv_court_carriage", "cv_court_gates", "cv_court_desk", "cv_court_banner", "cv_court_obelisk",
       "cv_burn_counter", "cv_burn_blackboard", "cv_burn_desks", "cv_burn_lamp", "cv_burn_sentry_box", "cv_burn_toll_gate",
       "cv_burn_bench", "cv_burn_fountain", "cv_burn_statue", "cv_burn_coal_cart", "cv_burn_old_arms", "cv_burn_seedling"]
CB1 = ["cv_long_lodge", "cv_bunkhouse", "cv_stable", "cv_leaf_shelter", "cv_elf_farmhouse", "cv_canal_house", "cv_pavilion",
       "cv_elf_mansion", "cv_demon_town_hall", "cv_demon_terrace", "cv_ivy_great_hall", "cv_open_shop", "cv_court_palace",
       "cv_court_townhouse", "cv_court_dome", "cv_court_gatehouse"]
CC1 = ["cv_leaf_stag", "cv_beaked_grazer", "cv_running_bird", "cv_roller", "cv_six_cat", "cv_moth_bear",
       "cv_fever_stag", "cv_fever_bird", "cv_fever_pack", "cv_clay_beast", "cv_makers_helper", "cv_sand_wolf",
       "cv_glass_man", "cv_foam_crab", "cv_last_wind", "cv_clock_gull", "cv_drowned_keeper", "cv_boat_hermit",
       "cv_fox_reveller", "cv_fever_noble", "cv_palace_guard", "cv_festival_cook", "cv_flautist", "cv_owl_doctor"]
CC2 = ["cv_demon_clerk", "cv_tax_collector", "cv_constable", "cv_cadet", "cv_schoolmistress", "cv_old_felhound",
       "cv_broom_imp", "cv_ash_worker", "cv_lamplighter", "cv_paving_infernal", "cv_alderman", "cv_chained_fire",
       "cv_ivy_guard", "cv_moss_wolf", "cv_tunnel_goblin", "cv_tunnel_orc", "cv_rust_walker", "cv_fern_kodo",
       "cv_courtier", "cv_court_lady", "cv_lacquer_guard", "cv_mosquito", "cv_steward", "cv_glass_hound"]
CX1 = ["cv_boss_first_animal", "cv_boss_last_wave", "cv_boss_lanterns", "cv_boss_governor"]
CX2 = ["cv_boss_farseer", "cv_boss_warchief", "cv_boss_champion", "cv_boss_stuck_hour"]
CG1 = ["cv_oryon", "cv_morrigan"]
CN1 = [f"cv_npc_{i:02d}" for i in range(1, 25)]
MD1 = [f"md1_{i:02d}" for i in range(1, 25)]
SHEETS = {"CP1": (CP1, 6, 5), "CP2": (CP2, 6, 5), "CP3": (CP3, 6, 5), "CB1": (CB1, 4, 4), "CC1": (CC1, 6, 4), "CC2": (CC2, 6, 4),
          "CX1": (CX1, 2, 2), "CX2": (CX2, 2, 2), "CG1": (CG1, 2, 1), "CN1": (CN1, 6, 4), "MD1": (MD1, 6, 4)}


def cut(path, names, out, cols, rows):
    """A sprite is every piece of paint whose middle is nearest its cell's middle; the sheets' last rows sit a little high."""
    px = key(Image.open(path))
    H, W = px.shape[:2]
    solid = px[..., 3] > 24
    # the rows are where the paint is, not where the sheet was ruled
    lab, n = ndi.label(solid, np.ones((3, 3)))
    idx = range(1, n + 1)
    sizes = ndi.sum(solid, lab, idx)
    mids = np.array(ndi.center_of_mass(solid, lab, idx))
    big = np.argsort(-np.asarray(sizes))[: len(names)]
    ys = np.sort(mids[big, 0])
    row_y = [ys[r * cols:(r + 1) * cols].mean() for r in range(rows)]
    os.makedirs(out, exist_ok=True)
    cell_of = [(int(np.argmin([abs(m[0] - y) for y in row_y])), min(cols - 1, int(m[1] * cols / W))) for m in mids]
    for i, name in enumerate(names):
        want = divmod(i, cols)
        ids = [k + 1 for k in range(n) if sizes[k] >= 12 and cell_of[k] == want]
        mask = ndi.binary_dilation(np.isin(lab, ids), iterations=1)
        cell = px.copy()
        cell[~mask] = 0
        im = Image.fromarray(cell, "RGBA")
        im = im.crop(im.getbbox())
        im.save(f"{out}/{name}.png")
        print(name, im.size, len(ids))


if __name__ == "__main__":
    src, out = sys.argv[1:3]
    for sheet, (names, cols, rows) in SHEETS.items():
        cut(f"{src}/{sheet}.png", names, f"{out}/{sheet}", cols, rows)
