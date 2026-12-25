#!/usr/bin/env python3
"""Cut the six sheets for the Tallows and the Hush (docs/underdark_expansion_art_prompts.md, Kyle's art 25 Dec 2026).

    python3 tools/slice_underdark_expansion.py KW1.png KW2.png KW3.png KW4.png KW5.png KW6.png

KW1 24 kobolds -> assets/npcs/kobold, KW2 and KW3 30 props each, KW4 16 buildings, KW5 24 creatures, KW6 36 grounds. The keying is Silithus's (tools/slice_silithus_sheets.py).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from tools.slice_silithus_sheets import key  # noqa: E402

KW2 = "wax_pillar wax_mound wax_boulder wax_tree wax_tree_dead wax_stumps wax_falls wax_pool wax_mushrooms wick_reeds wax_hive wax_arch candle_lamp candle_rack tallow_vat candle_stall candle_crates wax_cart stub_shelf wax_table wax_well coat_line snuffer_stand stub_fence great_candle great_candle_dead candle_throne candle_cage candle_mould draft_door".split()
KW3 = "white_tussock thread_tree thread_tree_young white_boulder glow_stalks puff_bush white_stalagmite milk_pool moss_ledge great_bones white_mushring touch_stone great_bell bell_post stone_rail knot_rope finger_door wind_harp fold_gate white_wall wool_heap loom cheese_shelf trough dead_lamp lamp_pile lamp_lens lamp_statue oil_barrels dented_door".split()
KW4 = "inn stump_hut smithy workshop tower burrow market temple farmhouse dairy bell_tower weaver gatehouse lamp_house watch_post storehouse".split()
KW5 = "wax_brute soot_moth tallow_slug wax_bee crust_badger soot_curl snuffer gone_out wax_knight candle_king dipping_mother moth_queen white_ram listening_hound feeler_bird whisker_bear listening_crab pale_mole lamp_miner bell_knight lamp_golem listener lamp_keeper mouth".split()
PURPLE = ("soot_curl", "listener", "snuffer", "lamp_keeper", "candle_king", "gone_out", "dipping_mother", "market", "coat_line", "candle_stall")
KW6 = "wax_cream wax_honey wax_path wax_soot wax_cracked wax_earth wax_liquid wick_grass cave_soil straw stub_cobbles wax_cliff wax_planks tin_sheets sooty_brick temple_floor soot_rock wick_ash white_grass white_long sheep_track chalk_gravel silver_moss milk_water limestone flowstone blue_rock chalk_cliff black_water root_soil flagstones touch_tiles bronze_plates oil_stone hall_wall glass_dust".split()


def cells(path, names, cols, rows):
    px = key(Image.open(path))
    H, W = px.shape[:2]
    lab, n = ndi.label(px[..., 3] > 24, np.ones((3, 3)))
    idx = range(1, n + 1)
    sizes, mids = ndi.sum(np.ones_like(lab), lab, idx), ndi.center_of_mass(np.ones_like(lab), lab, idx)
    for i, name in enumerate(names):
        r, c = divmod(i, cols)
        ids = [k + 1 for k in range(n) if sizes[k] >= 12 and int(mids[k][0] * rows / H) == r and int(mids[k][1] * cols / W) == c]
        cell = px.copy()
        cell[~ndi.binary_dilation(np.isin(lab, ids), iterations=1)] = 0
        if name not in PURPLE:                       # what's left of the magenta in thin things: grass, wicks, wing edges
            f = cell.astype(np.int16)
            over = np.minimum(f[..., 0], f[..., 2]) - f[..., 1]
            f[..., 0] -= np.where(over > 5, np.minimum(over, f[..., 0]), 0)
            f[..., 2] -= np.where(over > 5, np.minimum(over, f[..., 2]), 0)
            cell = f.clip(0, 255).astype(np.uint8)
        im = Image.fromarray(cell, "RGBA")
        yield name, im.crop(im.getbbox())


def seamless(im, size=512):
    """A generated tile is only nearly seamless: its edges are blended into its own shifted copy."""
    a = np.asarray(im.convert("RGB").resize((size, size), Image.LANCZOS)).astype(np.float32)
    for ax in (0, 1):
        roll = np.roll(a, size // 2, ax)
        d = np.abs(np.arange(size) - (size - 1) / 2) / (size / 2)                    # 1 at the edge, 0 in the middle
        w = np.clip((d - 0.78) / 0.2, 0, 1)
        w = (w * w * (3 - 2 * w)).reshape((-1, 1, 1) if ax == 0 else (1, -1, 1))
        a = a * (1 - w) + roll * w
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def main(k1, k2, k3, k4, k5, k6):
    T = ROOT / "assets/tiles/tallows"
    for d in (T / "props", T / "ground"):
        d.mkdir(parents=True, exist_ok=True)
    for name, im in cells(k1, [f"kobold_{i}" for i in range(1, 25)], 6, 4):
        d = ROOT / "assets/npcs/kobold" / name
        d.mkdir(parents=True, exist_ok=True)
        wide = Image.new("RGBA", (int(im.height * 0.74), im.height), (0, 0, 0, 0))       # people are drawn to their width, and a kobold comes up to your chest
        wide.alpha_composite(im, ((wide.width - im.width) // 2, 0))
        wide.save(d / "down.png")
    for path, names, cols, rows in ((k2, KW2, 6, 5), (k3, KW3, 6, 5), (k4, KW4, 4, 4)):
        for name, im in cells(path, names, cols, rows):
            im.save(T / "props" / f"kw_{name}.png")
    for name, im in cells(k5, KW5, 6, 4):
        im.save(ROOT / "assets/creatures" / f"kw_{name}.png")
    sheet = Image.open(k6).convert("RGB")
    a = np.asarray(sheet).astype(int)
    line = (a[..., 0] > 200) & (a[..., 1] < 90) & (a[..., 2] > 190)
    W, H = sheet.size
    for i, name in enumerate(KW6):
        r, c = divmod(i, 6)
        x0, x1, y0, y1 = (int(c * W / 6), int((c + 1) * W / 6), int(r * H / 6), int((r + 1) * H / 6))
        sub = line[y0:y1, x0:x1]
        cx, cy = np.where(sub.mean(0) < 0.4)[0], np.where(sub.mean(1) < 0.4)[0]
        seamless(sheet.crop((x0 + cx[0] + 3, y0 + cy[0] + 3, x0 + cx[-1] - 2, y0 + cy[-1] - 2))).save(T / "ground" / f"kw_{name}.png")


if __name__ == "__main__":
    main(*sys.argv[1:7])
