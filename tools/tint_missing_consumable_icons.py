#!/usr/bin/env python3
"""Icons for the items that had none, made by tinting icons already in the game.

    python3 tools/tint_missing_consumable_icons.py [--sheet /tmp/shots/tinted_icons.png]

Kyle, 19 Dec 2026: "it doesn't need one icon, you can colour tint or reuse some". Each id below takes an existing
96x96 picture with its colour turned (and, where asked, its saturation or brightness), written as
assets/icons/consumables/<consumable_id>.png, which entities/consumable_icons.icon_for finds on its own. A tinted
copy is still a picture of its own, so no two items show exactly the same icon.

--sheet writes a contact sheet (base, then result) to look over before anything is kept.
"""
import argparse
import colorsys
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "assets/icons/consumables"

#: consumable_id -> (base icon, hue turn in degrees, saturation x, brightness x)
TINTS = {
    # four elixirs from the towns' own shelves that had none (26 Dec 2026)
    "rvt_big_othas_stock": ("assets/icons/consumables/drink_cooked_x16_cider_26.png", -75, 1.2, 0.95),
    "lgt_olgs_gravy": ("assets/icons/consumables/drink_cooked_x16_cider_19.png", 12, 0.8, 0.8),
    "kpt_dark_honey": ("assets/icons/consumables/elixir_mana_regen_greater.png", 165, 1.0, 0.7),
    "fld_the_blue": ("assets/gathering_nodes/reagents/cook_cheese.png", 165, 0.55, 1.0),
    # the Fallen Bluff's four (tools/build_raid_crafting.py, 23 Dec 2026)
    "raid_elixir_bluff_guard": ("assets/icons/consumables/raid_elixir_gate_thane.png", 160, 1.1, 0.75),
    "raid_elixir_black_sun": ("assets/icons/consumables/raid_elixir_lattice_sight.png", 110, 1.2, 0.55),
    "raid_meal_chieftains_table": ("assets/icons/consumables/raid_feast_forge_hall.png", -20, 1.15, 0.85),
    "raid_drink_long_watch": ("assets/icons/consumables/raid_drink_thunderhall_mead.png", -12, 0.7, 0.55),
    "liq_seep_washed_bandage": ("assets/icons/materials/inv_fabric_linen_01.png", 0, 0.55, 1.08),
    "cc_moonwell_draught": ("assets/icons/consumables/mana_potion_major.png", -25, 0.7, 1.12),
    "liq_iodine_tincture": ("assets/icons/consumables/elixir_stamina_lesser.png", -45, 1.0, 0.4),
    "wk_waking_tea": ("assets/icons/consumables/drink_cooked_x16_tea_5.png", 60, 0.9, 0.55),
    "fms_sentinel_draught": ("assets/icons/consumables/elixir_agility_lesser.png", 150, 1.0, 0.95),
    "hbt_heartsap_tonic": ("assets/icons/consumables/elixir_purple_lotus.png", 130, 1.0, 1.0),
    "aet_lenslight_draught": ("assets/icons/consumables/elixir_of_insight.png", 0, 0.6, 1.15),
    "ev_furnace_tonic": ("assets/icons/consumables/elixir_stamina_lesser.png", -20, 1.4, 1.05),
    "tp_quench_draught": ("assets/icons/consumables/elixir_stamina_greater.png", 0, 0.35, 0.9),
    "nb_airag": ("assets/icons/consumables/drink_cooked_x16_mead_5.png", 0, 0.15, 1.15),
    "dc_salvagers_grog": ("assets/icons/consumables/drink_booty_bay_black_rum.png", 90, 1.0, 1.0),
    "oa_glowwater": ("assets/icons/consumables/elixir_of_the_current.png", -100, 1.0, 1.15),
    "unc_freewater_draught": ("assets/icons/consumables/elixir_fortitude_greater.png", 75, 0.85, 1.05),   # the Unclaimed
    "surveyors_atlas": ("assets/icons/quest_items/qi_chart.png", 15, 0.8, 1.0),
}


#: other items with no picture: destination file -> the same (base, turn, saturation, brightness)
OTHERS = {
    # the Deadwood Headdress Feather (data/creatures/quest_drops.json), "stained green at the quill"
    "assets/icons/quest_items/qi_feather.png": ("assets/icons/vendor_trash/vt_feathers_t2.png", 55, 0.7, 0.95),
}


def tint(img, turn, sat, light):
    """The picture with its hue turned `turn` degrees, saturation times `sat` and brightness times `light`."""
    img = img.convert("RGBA")
    px = img.load()
    w, h = img.size
    shift = (turn % 360) / 360.0
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if not a:
                continue
            hh, ss, vv = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            hh = (hh + shift) % 1.0
            ss = min(1.0, ss * sat)
            vv = min(1.0, vv * light)
            r2, g2, b2 = colorsys.hsv_to_rgb(hh, ss, vv)
            px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
    return img


def make(cid):
    base, turn, sat, light = TINTS[cid] if cid in TINTS else OTHERS[cid]
    img = Image.open(ROOT / base).convert("RGBA")
    if img.size != (96, 96):
        img = img.resize((96, 96), Image.LANCZOS)
    return img, tint(img, turn, sat, light)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", help="write a before and after sheet here and keep nothing")
    a = ap.parse_args()
    if a.sheet:
        todo = list(TINTS) + list(OTHERS)
        sheet = Image.new("RGB", (2 * 104 + 8, len(todo) * 104 + 8), (20, 18, 26))
        d = ImageDraw.Draw(sheet)
        for i, cid in enumerate(todo):
            before, after = make(cid)
            sheet.paste(before, (8, 8 + i * 104), before)
            sheet.paste(after, (112, 8 + i * 104), after)
            d.text((8, 8 + i * 104), Path(cid).stem[:16], fill=(240, 220, 150))
        sheet.save(a.sheet)
        print(f"sheet: {a.sheet}")
        return 0
    for cid in TINTS:
        _before, after = make(cid)
        after.save(DEST / f"{cid}.png")
    for dest in OTHERS:
        _before, after = make(dest)
        after.save(ROOT / dest)
    print(f"wrote {len(TINTS) + len(OTHERS)} icons")
    return 0


if __name__ == "__main__":
    sys.exit(main())
