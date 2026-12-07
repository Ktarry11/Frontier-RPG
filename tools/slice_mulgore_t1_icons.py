#!/usr/bin/env python3
"""Slice Kyle's Mulgore T1 sheet (the "T1M" sheet, 4x4, #FF00FF key, delivered 7 Dec 2026) into
assets/gathering_nodes/, 32x32. The materials are tools/build_mulgore_t1.py's. The four herbs were drawn already.
Idempotent; run tools/convert_png_webp.py after.

    PYTHONPATH=. python3 tools/slice_mulgore_t1_icons.py
"""
from pathlib import Path

from tools.slice_crafting_fix_icons import slice_sheet

ROOT = Path(__file__).resolve().parent.parent
SHEET = (ROOT / "tools/icon_sheets/mulgore_t1_sheet.png", 4, 4, [
    "ore/umbrite", "bars/umbrite", "wood/bloodbark_tree", "planks/plank_bloodbark",
    "leather/leather_gloamhide", "cloth/cloth_mournweave", "cloth/bolt_mournweave", "meat/meat_warped_kodo_flank",
    "gems/eclipse_garnet", "gems/gloam_sapphire", "gems/sunscar_topaz", "gems/bloodmoon_diamond",
    "enchanting/umbral_dust", "enchanting/eclipse_essence", "enchanting/eclipse_shard", "enchanting/eclipse_crystal",
])

if __name__ == "__main__":
    print(f"{slice_sheet(*SHEET)} Mulgore T1 icons")
