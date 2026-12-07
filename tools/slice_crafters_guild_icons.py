#!/usr/bin/env python3
"""Slice Kyle's Crafters' Guild sheet (4x4, #FF00FF key, delivered 7 Dec 2026): the Commendation, the guild's
contract (the desk's tab), the guild tabard and keepsake (crafter-only, to be wired), and the Unbroken Horn's twelve
raid consumables (tools/build_unbroken_horn.py, to come). Idempotent; run tools/convert_png_webp.py after.

    PYTHONPATH=. python3 tools/slice_crafters_guild_icons.py
"""
from pathlib import Path

from PIL import Image

from tools.slice_crafting_fix_icons import objects
from tools.slice_mob_reagents import key

ROOT = Path(__file__).resolve().parent.parent
SHEET = ROOT / "tools/icon_sheets/crafters_guild_sheet.png"
C = "assets/icons/consumables/"
#: slot -> [(path, size)]
OUT = [
    [("assets/gathering_nodes/reagents/crafter_commendation.png", 32), ("assets/icons/ui/crafter_commendation.png", 64)],
    [("assets/icons/ui/cb_tab_guild.png", 64)],
    [("assets/icons/gear/tabard_crafters_guild.png", 96)],
    [("assets/icons/collection/col_keepsake_guild_tool_roll.png", 96)],
    *[[(C + f"{i}.png", 96)] for i in (
        "horn_flask_eclipse", "horn_flask_gloam", "horn_flask_unbroken", "horn_potion_wraithbloom",
        "horn_potion_nightcap", "horn_oil_umbral", "horn_bomb_umbrite", "horn_feast_warped_kodo",
        "horn_meal_eclipse_kodo_steak", "horn_elixir_bloodthistle", "horn_elixir_voidpetal", "horn_drink_wraithbloom")],
]


def main():
    sheet = Image.open(SHEET).convert("RGB")
    W, H = sheet.size
    boxes = objects(sheet, 4, 4)
    for i, outs in enumerate(OUT):
        c, r = i % 4, i // 4
        x0, y0, x1, y1 = boxes[(c, r)]
        im = key(sheet.crop((max(0, x0 - 6), max(0, y0 - 6), min(W, x1 + 6), min(H, y1 + 6))))
        im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
        side = int(max(im.size) * 1.06) + 2
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(im, ((side - im.size[0]) // 2, (side - im.size[1]) // 2))
        for path, size in outs:
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            sq.resize((size, size), Image.LANCZOS).save(ROOT / path)
    print(f"{len(OUT)} Crafters' Guild icons")


if __name__ == "__main__":
    main()
