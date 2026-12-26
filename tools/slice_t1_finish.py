#!/usr/bin/env python3
"""Cut the thirteen sheets of 26 Dec 2026 (docs/t1_finish_art_prompts.md, Kyle's art).

    python3 tools/slice_t1_finish.py AT1 AT2 DB1 DB2 DB3 DB4 BG1 BG2 BG3 CN1 CN2 CN3 CN4

AT1 Atlas and Helada -> assets/npcs/unique, AT2 his portrait -> assets/ui/portraits, DB1 to DB4 96 dungeon bosses -> assets/creatures/db_*,
BG1 to BG3 24 combat backdrops -> assets/backgrounds/hb_*, CN1 to CN4 the Prestige sky -> assets/ui/sky.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from tools import slice_underdark_expansion as U  # noqa: E402
from tools.slice_silithus_sheets import key  # noqa: E402
from tools.t1_finish_names import DB, BG, FIGURES, MEDALS, PURPLE  # noqa: E402

SKY = ROOT / "assets/ui/sky"


def main(at1, at2, d1, d2, d3, d4, b1, b2, b3, c1, c2, c3, c4):
    SKY.mkdir(parents=True, exist_ok=True)
    U.PURPLE = PURPLE
    for name, im in U.cells(at1, ["atlas", "atlas_mace", "helada", "helada_up"], 2, 2):
        h = 400 if "atlas" in name else 300
        im.resize((round(im.width * h / im.height), h), Image.LANCZOS).save(ROOT / "assets/npcs/unique" / f"{name}.png")
    im = Image.fromarray(key(Image.open(at2)), "RGBA")
    im = im.crop(im.getbbox())
    im.resize((round(im.width * 420 / im.height), 420), Image.LANCZOS).save(ROOT / "assets/ui/portraits/npc_atlas.png")
    for path, row in zip((d1, d2, d3, d4), DB):
        for name, im in U.cells(path, [r[0] for r in row], 6, 4):
            im.save(ROOT / "assets/creatures" / f"{name}.png")
    for path, names in zip((b1, b2, b3), BG):
        sheet = Image.open(path).convert("RGB")
        W, H = sheet.size
        for i, n in enumerate(names):
            c, r = i % 2, i // 2
            d = ROOT / "assets/backgrounds" / n
            d.mkdir(parents=True, exist_ok=True)
            sheet.crop((round(c * W / 2) + 2, round(r * H / 4) + 2, round((c + 1) * W / 2) - 2, round((r + 1) * H / 4) - 2)).save(d / f"{n}.jpg", quality=93)
    for path, names in zip((c1, c2), FIGURES):                       # light on black, laid over the night by adding it
        a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
        a = np.clip((a - 9) * 255 / 246, 0, 255).astype(np.uint8)
        sheet = Image.fromarray(a)
        W, H = sheet.size
        for i, n in enumerate(names):
            c, r = i % 4, i // 4
            cell = sheet.crop((round(c * W / 4), round(r * H / 4), round((c + 1) * W / 4), round((r + 1) * H / 4))).resize((320, 320), Image.LANCZOS)
            if n == "primalist":
                cell = cell.transpose(Image.FLIP_LEFT_RIGHT)         # its taller mountain's on the right in the stars
            cell.save(SKY / f"fig_{n}.png")
    a = key(Image.open(c3))                                          # the ornate ones touch their neighbours, so they're cut by the cell
    H, W = a.shape[:2]
    for i, name in enumerate(MEDALS):
        c, r = i % 6, i // 6
        im = Image.fromarray(a[round(r * H / 6):round((r + 1) * H / 6), round(c * W / 6):round((c + 1) * W / 6)], "RGBA")
        im = im.crop(im.getbbox())
        im.resize((160, 160), Image.LANCZOS).save(SKY / f"medal_{name}.png")
    Image.open(c4).convert("RGB").resize((1280, 720), Image.LANCZOS).save(SKY / "night.jpg", quality=92)


if __name__ == "__main__":
    main(*sys.argv[1:14])
