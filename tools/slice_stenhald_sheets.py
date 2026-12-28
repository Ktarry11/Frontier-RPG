#!/usr/bin/env python3
"""Cut Kyle's four sheets for the capital (27 Dec 2026; docs/thunvald_background_prompts.md): SC1 landmarks, SC2 city buildings, SC3 street things, SC4 ordinary giants.

    PYTHONPATH=. python3 tools/slice_stenhald_sheets.py SC1 SHEET.png [--look OUT.png]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from slice_icon_sheet import key_magenta      # noqa: E402

SHEETS = {
    "SC1": (3, 3, "buildings", 640, "sc_high_seat sc_great_doorway sc_queens_house sc_skalds_hall sc_treasury sc_auction_house sc_armory sc_pillar_houses sc_fire_tower"),
    "SC2": (4, 4, "buildings", 512, "sc_townhouse sc_terrace sc_jarls_house sc_inn sc_bakery sc_weavers sc_goldsmith sc_mead_hall sc_law_house sc_bath_house sc_ram_stable sc_healers sc_table_town sc_small_houses sc_small_bank sc_lift"),
    "SC3": (6, 5, "buildings", 384, "sc_brazier sc_street_lamp sc_hearth sc_candle_tree sc_log_cradle sc_soup_cauldron sc_carved_post sc_crossed_banners sc_queen_statue sc_ax_statue sc_royal_bench sc_red_carpet "
            "sc_cheese_stall sc_fur_stall sc_fish_stall sc_arms_stall sc_jewel_stall sc_scales sc_long_table sc_loom sc_silver_chest sc_barrel_rack sc_freight_sledge sc_bear_fountain sc_fruit_stall_small sc_crates_small sc_garden_bowl sc_shield_bench sc_rope_bridge sc_box_houses"),
    "SC4": (6, 4, "creatures", 512, "th_v_grandmother th_v_bucket_lad th_v_bread_wife th_v_piper th_v_firewood th_v_cat_man th_v_hay_wife th_v_shepherd th_v_beekeeper th_v_net_mender th_v_fishwife th_v_ferryman "
            "th_v_merchant th_v_clerk th_v_weaver th_v_innkeeper th_v_lamplighter th_v_noble th_v_traveler th_v_messenger th_v_shoveler th_v_mourner th_v_flute th_v_carpenter"),
}


def main(argv):
    cols, rows, where, most, names = SHEETS[argv[0]]
    names = names.split()
    assert len(names) == cols * rows
    im = np.clip(np.asarray(key_magenta(np.asarray(Image.open(argv[1]).convert("RGB")).astype(float))), 0, 255).astype(np.uint8)
    thin = im[..., 3] < 245                                                 # the key turns pink steam green where it's thin
    im[..., 1] = np.where(thin, np.minimum(im[..., 1], im[..., :3:2].max(-1)), im[..., 1])
    h, w = im.shape[:2]
    lab, n = ndimage.label(im[..., 3] > 40, structure=np.ones((3, 3)))
    size = ndimage.sum(im[..., 3] > 40, lab, range(1, n + 1))
    mid = ndimage.center_of_mass(im[..., 3] > 40, lab, range(1, n + 1))
    cell = np.full(n + 1, -1)
    for i, (y, x) in enumerate(mid):
        if size[i] >= 30:
            cell[i + 1] = min(rows - 1, int(y / h * rows)) * cols + min(cols - 1, int(x / w * cols))      # every piece goes with the cell that its middle's in
    own = cell[lab]
    own = np.where(own >= 0, own, -1)
    grown = ndimage.maximum_filter(own, 5)                                  # and the soft edge goes with it
    shown = []
    for k, name in enumerate(names):
        mask = (own == k) | ((own == -1) & (grown == k))
        ys, xs = np.nonzero(mask & (im[..., 3] > 8))
        if len(ys) < 400:
            print("EMPTY", name)
            continue
        cut = im * mask[..., None].astype(np.uint8)
        pic = Image.fromarray(cut[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
        pic.thumbnail((most, most), Image.LANCZOS)
        pic.save(ROOT / "assets" / where / f"{name}.png")
        shown.append((name, pic))
    if "--look" in argv:
        cw = 300
        page = Image.new("RGB", (cols * cw, rows * cw), (74, 80, 92))
        for i, (_n, p) in enumerate(shown):
            q = p.copy()
            q.thumbnail((cw - 16, cw - 16))
            page.paste(q, (i % cols * cw + (cw - q.width) // 2, (i // cols + 1) * cw - q.height - 6), q)
        page.save(argv[argv.index("--look") + 1])
    print(argv[0], len(shown), "of", len(names))
    return len(shown) != len(names)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
