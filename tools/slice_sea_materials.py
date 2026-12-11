#!/usr/bin/env python3
"""Slice Kyle's two sea materials sheets (claude/underwater_materials_art_prompts.md, M1 and M2, delivered 10 Dec 2026)
into assets/gathering_nodes/, 32x32. Idempotent.

    PYTHONPATH=. python3 tools/slice_sea_materials.py

M1 (6x4) is the gathered set: the seabed nodes (ore deposits, the clam, coral, abalone, deepglass, the kelp and coral
"trees"), the herbs, hides, pearls, fish, sea silk and ambergris. M2 (5x3) is what the crafters make of them. Sliced by
blob and assigned to the nearest grid slot, like tools/slice_crafting_fix_icons.py.
"""
from pathlib import Path

from tools.slice_crafting_fix_icons import slice_sheet, GN

ROOT = Path(__file__).resolve().parent.parent

M1 = (ROOT / "assets/source_art/sea/sea_materials_m1.png", 6, 4, [
    "ore/brinesilver", "ore/reefiron", "ore/deepfire", "ore/giant_clam", "ore/red_coral", "ore/abalone",
    "ore/deepglass", "wood/ironkelp_stalk", "wood/staghorn_coral", "wood/black_coral", "herbs/sunweed",
    "herbs/kelpheart",
    "herbs/darklight_lily", "leather/reefshark_hide", "leather/stingray_hide", "leather/leviathan_scale",
    "gems/lagoon_pearl", "gems/black_lip_pearl",
    "gems/darklight_pearl", "fish/coral_trout", "fish/giant_trevally", "fish/abyssal_lanternfish", "cloth/sea_silk",
    "mob_reagents/ambergris",
])
M2 = (ROOT / "assets/source_art/sea/sea_materials_m2.png", 5, 3, [
    "bars/brinesilver", "bars/reefiron", "bars/deepfire", "planks/ironkelp_plank", "planks/staghorn_timber",
    "planks/black_coral_heartwood", "leather/sharkskin_leather", "leather/stingray_leather", "gems/red_coral_cabochon",
    "gems/abalone_inlay",
    "gems/deepglass_lens", "cloth/sea_silk_bolt", "enchanting/pearl_dust", "enchanting/tide_essence",
    "parts/pressure_valve",
])


#: C1, the brewing and cooking (claude/underwater_consumables_art_prompts.md), into assets/icons/consumables/, each named
#: for its consumable id (entities/consumable_icons.icon_for finds a file named after the consumable)
C1 = (ROOT / "assets/source_art/sea/sea_consumables_c1.png", 4, 3, ["../icons/consumables/" + c for c in [
    "sea_potion_sunweed", "sea_potion_kelpheart", "sea_elixir_tides", "sea_elixir_deep_sight",
    "sea_flask_deep", "sea_flask_darklight", "sea_drink_sunweed_tea", "sea_tonic_ambergris",
    "sea_meal_coral_trout", "sea_meal_trevally_steak", "sea_meal_lanternfish_chowder", "sea_feast_deepcaller",
]])


def main():
    n = sum(slice_sheet(*s) for s in (M1, M2, C1))
    print(f"{n} sea material icons -> {GN}")


if __name__ == "__main__":
    main()
