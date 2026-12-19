#!/usr/bin/env python3
"""Slice the 2 x 3 (and 2 x 4) background sheets (claude/ui_background_prompts.md) into ui/backdrops.py's paintings.

    python3 tools/slice_ui_backgrounds.py            # every sheet below that's in tools/icon_sheets/
    python3 tools/slice_ui_backgrounds.py <sheet.png> <name1> ... <name6>

Each sheet is six 16:9 panels, two across and three down, read left to right, top to bottom. Each panel is trimmed a
few pixels inside its edge (the generator's panels never land exactly on the grid), scaled to 1280x720 and saved as
assets/ui/backgrounds/<name>.jpg. A screen picks its painting up the next time it's drawn.
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "ui" / "backgrounds"
SHEETS = {
    "ui_callboard_backgrounds.png": ("cb_world", "cb_craft", "cb_gather", "cb_heroic", "cb_timewalk", "cb_quartermaster"),
    "ui_menu_backgrounds.png": ("menu_desk", "menu_armoury", "menu_shop", "menu_workshop", "menu_archive", "menu_camp"),
    "ui_shop_backgrounds.png": ("shop_orc", "shop_forsaken", "shop_tribal", "shop_goblin", "shop_dwarf",
                                "shop_aetherian"),
    "ui_craft_backgrounds.png": ("craft_forge", "craft_loom", "craft_still", "craft_arcane", "wilds", "tavern"),
    "ui_shop_backgrounds_2.png": ("shop_druid", "shop_furbolg", "shop_troll", "shop_argent", "shop_liquidator",
                                  "shop_wreck"),
    "ui_talk_backgrounds.png": ("talk_campfire", "talk_rain", "talk_ship", "talk_rooftop", "inn_room", "spirit_rest"),
    "ui_class_backgrounds.png": ("class_martial", "class_arcane", "class_nature", "class_shadow", "class_holy",
                                 "class_elements"),
    "ui_class_backgrounds_2.png": ("class_fel", "class_blood", "class_stars", "class_fire", "class_lodge",
                                   "class_hex"),
    # Kyle, 12 Dec 2026: "I don't like incomplete screens" (claude/town_ui_background_prompt.md)
    "ui_town_backgrounds.png": ("menu_town", "menu_house", "menu_unmapped", "menu_founding", "menu_festival",
                                "menu_build"),
    # the shop types (world/shops.py, claude/shop_type_background_prompts.md): eight to a sheet, 2 x 4
    "ui_shop_types.png": ("shop_weapons", "shop_armour", "shop_smithy", "shop_bowyer", "shop_outfitter",
                          "shop_leather", "shop_jeweller", "shop_enchanter"),
    "ui_shop_types_2.png": ("shop_apothecary", "shop_food", "shop_trade", "shop_general", "shop_inn",
                            "shop_exotic", "shop_pedlar", "shop_pedlar_night"),
    # the market rows' trades (tools/build_market_rows.py; claude/shop_type_background_prompts_3.md)
    "ui_shop_types_3.png": ("shop_butcher", "shop_baker", "shop_brewer", "shop_draper", "shop_tinker",
                            "shop_menagerie", "shop_cartographer", "shop_black_market"),
}
TRIM = 6


def slice_sheet(sheet, names):
    OUT.mkdir(parents=True, exist_ok=True)
    im = Image.open(sheet).convert("RGB")
    w, h = im.size
    rows = (len(names) + 1) // 2                   # six names are 2 x 3, eight are 2 x 4
    for i, name in enumerate(names):
        r, c = divmod(i, 2)
        box = (c * w // 2 + TRIM, r * h // rows + TRIM, (c + 1) * w // 2 - TRIM, (r + 1) * h // rows - TRIM)
        panel = im.crop(box)
        # the generator doesn't always paint 16:9 (Kyle's first two sheets came back 2.25:1): cover the screen
        # rather than stretch, trimming the long side evenly
        pw, ph = panel.size
        if pw / ph > 16 / 9:
            cw = round(ph * 16 / 9)
            panel = panel.crop(((pw - cw) // 2, 0, (pw - cw) // 2 + cw, ph))
        else:
            ch = round(pw * 9 / 16)
            panel = panel.crop((0, (ph - ch) // 2, pw, (ph - ch) // 2 + ch))
        panel.resize((1280, 720), Image.LANCZOS).save(OUT / f"{name}.jpg", quality=90)
    print(f"{Path(sheet).name}: {len(names)} backgrounds -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) in (8, 10):
        slice_sheet(sys.argv[1], sys.argv[2:])
    else:
        for fname, names in SHEETS.items():
            p = ROOT / "tools" / "icon_sheets" / fname
            if p.exists():
                slice_sheet(p, names)
