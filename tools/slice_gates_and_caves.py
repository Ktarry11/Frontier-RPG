#!/usr/bin/env python3
"""Cut Kyle's seven sheets of gates, caves, ways out and docks (30 Dec 2026, docs/gates_and_caves_art_prompts.md).

    PYTHONPATH=.:tools python3 tools/slice_gates_and_caves.py FOLDER     # with any of EG-A.png to EG-G.png in it
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

from slice_icon_sheet import key_magenta

ROOT = Path(__file__).resolve().parent.parent
ENT, SHORE = ROOT / "assets/tiles/cave_entrances", ROOT / "assets/tiles/shore/props"
SHEETS = {
    "EG-A": """ent_way_red_cliffs ent_way_rock_arch ent_way_ribcage ent_way_jackals ent_way_termites ent_way_baobab
        ent_way_orc_fort ent_way_war_axe ent_way_tauren ent_way_serpents ent_way_goblin_crane ent_way_crates
        ent_way_buttress ent_way_redwood ent_way_oaks ent_way_covered_bridge ent_way_farm_wall ent_way_gatehouse
        ent_side_red_stack ent_side_orc_spikes ent_side_totem ent_side_idol ent_side_old_oak ent_side_goblin_lamp""",
    "EG-B": """ent_way_crags ent_way_snowdrift ent_way_icefall ent_way_dwarven ent_way_eagles ent_way_mammoth
        ent_way_graveyard ent_way_angels ent_way_boardwalk ent_way_thorns ent_way_mushrooms ent_way_barricade
        ent_way_elven_wings ent_way_floating_arch ent_way_giants_door ent_way_longship ent_way_burned ent_way_obsidian
        ent_side_cairn ent_side_iron_cross ent_side_bottle_tree ent_side_spire ent_side_rune_stone ent_side_figurehead""",
    "EG-C": """ent_in_red_crack ent_in_tan_shelf ent_in_burrow ent_in_well_steps ent_in_sand_temple ent_in_fossil
        ent_in_snow ent_in_glacier ent_in_basalt ent_in_frozen_stream ent_in_bear_den ent_in_plank_stair
        ent_in_upturned_tree ent_in_stone_ring ent_in_peat ent_in_sea ent_in_waterfall ent_in_dead_trunk
        ent_in_mine ent_in_lava_tube ent_in_geode ent_in_chalk ent_in_doorframe ent_in_wasp_nest""",
    "EG-D": """ent_out_gray ent_out_wet ent_out_sandstone ent_out_ice ent_out_moss ent_out_lava
        ent_out_roots ent_out_scramble ent_out_crack ent_out_crystal ent_out_mushrooms ent_out_webs
        ent_out_mine ent_out_steps ent_out_crypt ent_out_dwarven ent_out_sewer ent_out_breach
        ent_out_ship ent_out_hollow_tree ent_out_serpent ent_out_marble ent_out_hatch ent_out_hides""",
    "EG-E": """ent_dock_long_pier ent_dock_bamboo ent_dock_orc ent_dock_crane ent_dock_rock_steps ent_dock_broken
        ent_dock_snow ent_dock_marsh ent_dock_elven_leaf ent_dock_ruin ent_dock_whalebone ent_dock_pirate
        sh_boat_black sh_boat_outrigger sh_boat_punt sh_boat_smack sh_boat_trestles sh_boat_sunk
        sh_bell sh_fire_basket sh_lobster_pots sh_net_rack sh_channel_marker sh_wreck_stern""",
    "EG-F": """ent_post_redrock_a ent_post_redrock_b ent_post_orcish_a ent_post_orcish_b ent_post_sandstone_a ent_post_sandstone_b
        ent_post_jungle_a ent_post_jungle_b ent_post_branch_a ent_post_branch_b ent_post_drystone_a ent_post_drystone_b
        ent_post_mourner_a ent_post_mourner_b ent_post_pine_a ent_post_pine_b ent_post_heron_a ent_post_heron_b
        ent_post_glass_a ent_post_glass_b ent_post_marble_a ent_post_marble_b ent_post_runes_a ent_post_runes_b""",
    "EG-G": """ent_out_hall ent_out_chapel ent_out_kitchen ent_out_library ent_out_cellar ent_out_prison
        ent_out_canyon ent_out_limestone ent_out_smashed ent_out_giants ent_out_tomb ent_out_bones
        ent_down_spiral ent_down_face ent_down_vault ent_down_portcullis ent_down_curtain ent_down_dug
        ent_down_lift ent_down_ice ent_down_roots ent_down_flooded ent_down_lions ent_down_furnace"""}


def pad(im, name):
    """The map stretches a picture over its footprint, so a post is made 1 by 2 and a gate about as wide as the old ones, with clear space and not by squashing."""
    if name.startswith("sh_"):
        return im
    lo, hi = (.5, .5) if name.startswith(("ent_side_", "ent_post_")) else (1.04, 1.16)
    w, h = im.size
    if w / h < lo:
        w = round(h * lo)
    elif w / h > hi:
        h = round(w / hi)
    out = Image.new("RGBA", (w, h))
    out.paste(im, ((w - im.width) // 2, h - im.height))
    return out


def cut(sheet, names):
    im = Image.open(sheet).convert("RGB")
    rgb = np.asarray(im).astype(float)
    rgba = key_magenta(rgb)
    # what's left of the key where it showed through a gap in the grass: pink that has nothing to do with the prop
    r, g, b = rgba[..., 0], rgba[..., 1], rgba[..., 2]
    pink = (r > g * 1.6 + 30) & (b > g * 1.6 + 30) & (np.abs(r - b) < 70) & (r > 120)
    rgba[..., 3][pink] = 0
    W, H = im.size
    cw, ch = W / 6, H / 4
    solid = rgba[..., 3] > 24
    labels, n = ndimage.label(ndimage.binary_dilation(solid, iterations=4))
    cells = {}
    for lab, box in enumerate(ndimage.find_objects(labels), 1):
        m = (labels[box] == lab) & solid[box]
        if m.sum() < 25:
            continue
        cy, cx = ndimage.center_of_mass(m)
        k = (min(3, int((cy + box[0].start) // ch)), min(5, int((cx + box[1].start) // cw)))
        cells.setdefault(k, np.zeros(solid.shape, bool))[box] |= m
    for i, name in enumerate(names):
        m = cells.get(divmod(i, 6))
        if m is None:
            sys.exit(f"nothing in the cell of {name}")
        a = rgba.copy()
        a[..., 3] *= ndimage.binary_dilation(m, iterations=2)
        ys, xs = np.where(a[..., 3] > 24)
        out = Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype("uint8"), "RGBA")
        out = pad(out, name)
        d = SHORE if name.startswith("sh_") else ENT
        d.mkdir(parents=True, exist_ok=True)
        out.save(d / f"{name}.png", optimize=True)


if __name__ == "__main__":
    for key, names in SHEETS.items():
        if (Path(sys.argv[1]) / f"{key}.png").exists():
            cut(Path(sys.argv[1]) / f"{key}.png", names.split())
            print(key, "cut")
