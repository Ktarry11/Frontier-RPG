#!/usr/bin/env python3
"""Dire Maul's icons, sheets CB1 to CB4 (claude/dire_maul_icon_prompts.md): 144 icons, 6 x 6 a sheet.

    PYTHONPATH=. python3 tools/slice_dire_maul_icons.py

CB1 is the 31 class books and what it takes to rebind one, CB2 and CB3 the class trinkets, and the end of CB3 the
Gordok's tribute. The names come from the builders (tools/build_class_books.py, tools/build_gordok_tribute.py), so a
picture and its item can't drift apart. The sheets are tools/icon_sheets/dire_maul_cb*.png (gitignored).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_class_books as B  # noqa: E402
import build_gordok_tribute as G  # noqa: E402
import slice_crafted_epics_ce as CE  # noqa: E402
from build_item_effects import slug  # noqa: E402

BOOKS = [f"cb_book_{c.lower().replace(' ', '_')}" for c in B.BOOKS] + list(B.PIECE_ICONS.values())
#: the trinkets the two sheets were drawn for, in the builder's order (the later ones are sheet CB4's)
TRINKETS = ["gear_epic_cb_" + slug(r[2]) for r in B.ROWS if r[2] not in B.LATER]
TRIBUTE = [("gear_epic_cb_" if rows is G.CROWN else "gear_cb_") + slug(r[1]) for rows in (G.COURT, G.CROWN) for r in rows]

#: sheet CB4: the later trinkets, the crafted pieces (tools/build_dire_maul_patterns.py), then what isn't gear and
#: lives elsewhere, and seven finds for Un'Goro
def cb4():
    import build_dire_maul_patterns as P
    from build_crafted_gear import epic_icon_id
    late = ["gear_epic_cb_" + slug(r[2]) for r in B.ROWS if r[2] in B.LATER]
    made = [epic_icon_id(g[2]) for g in P.GEAR]
    away = {P.SCROLL_ICON: [("assets/gathering_nodes/enchanting", 96)], P.RUNE_ID: [("assets/gathering_nodes/runes", 128)],
            P.ELIXIR["consumable_id"]: [("assets/icons/consumables", 32)],
            P.SNACKS["consumable_id"]: [("assets/icons/consumables", 32)],
            P.GILT_ID: [("assets/icons/materials", 96), ("assets/gathering_nodes/mob_reagents", 96)]}
    away.update({n: [("assets/icons/materials", 96)] for n in (
        "ug_red_power_crystal", "ug_blue_power_crystal", "ug_green_power_crystal", "ug_yellow_power_crystal",
        "ug_jungle_tar", "ug_devilsaur_hide", "ug_bloodpetal")})
    return late + made + list(away), away


#: soft glows and smoke that were painted over the magenta: the pink mixed into them is taken back out. Only these,
#: because a purple flame on another icon is meant to be purple.
GLOWS = ["cb_book_sun_cleric", "cb_book_pyromancer", "cb_book_knight_of_xoroth", "cb_book_chronomancer",
         "cb_book_barbarian", "gear_epic_cb_horseshoe__still_warm", "gear_epic_cb_somebody_s_warm_windowsill",
         "gear_epic_cb_tomorrow_s_bookmark", "gear_epic_cb_first_light__bottled",
         "gear_epic_cb_feather_off_a_falling_valkyr", "enchant_scroll_weapon_borrowed_hour", "dm_elixir_long_evening",
         "gear_epic_crafted_unwarped_shepherd_s_crook"]


def unpink(name):
    """Each pixel is some glow over (255, 0, 255): work out how much was background, and take that much away."""
    import numpy as np
    from PIL import Image
    path = os.path.join(CE.OUT, name + ".png")
    px = np.asarray(Image.open(path).convert("RGBA")).astype(float)
    r, g, b, a = (px[..., i] for i in range(4))
    pink = np.clip((np.minimum(r, b) - g - 12) / 200.0, 0, 1)
    keep = 1 - pink
    safe = np.maximum(keep, 0.05)
    out = np.stack([np.clip((r - 255 * pink) / safe, 0, 255), np.clip(g / safe, 0, 255),
                    np.clip((b - 255 * pink) / safe, 0, 255), a * keep], axis=-1)
    Image.fromarray(out.round().astype("uint8"), "RGBA").save(path)


def main():
    names = BOOKS + TRINKETS + TRIBUTE
    assert len(names) == 108 and len(set(names)) == 108, len(names)
    CE.epic_icon_id = lambda n: n
    for k in range(3):
        CE.slice_sheet(f"tools/icon_sheets/dire_maul_cb{k + 1}.png", names[k * 36:k * 36 + 36], cols=6, rows=6)
    more, away = cb4()
    assert len(more) == 36, len(more)
    CE.slice_sheet("tools/icon_sheets/dire_maul_cb4.png", more, cols=6, rows=6)
    for n in GLOWS:
        unpink(n)
    from PIL import Image
    for n, places in away.items():
        src = os.path.join(CE.OUT, n + ".png")
        im = Image.open(src).convert("RGBA")
        for folder, size in places:
            im.resize((size, size), Image.LANCZOS).save(os.path.join(folder, n + ".png"))
        os.remove(src)
    names += more
    print(f"wrote {len(names)} icons to {CE.OUT}")


if __name__ == "__main__":
    main()
