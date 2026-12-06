#!/usr/bin/env python3
"""Slice Kyle's T1 armour-set sheets into one icon per set piece.

    python3 tools/slice_t1_set_icons.py

Sheets are tools/icon_sheets/t1_sets_sheet<N>.png, laid out as docs/archive/t1_set_icon_prompts.md asks (Kyle, 5 Dec 2026:
"batches of 20", done as 18 so a set never splits): one ROW per set, six icons left to right in
tools/build_t1_sets.SLOTS order (head, shoulder, chest, hands, legs, feet). A sheet not yet here is skipped.

ONE PICTURE PER PIECE, NO RECOLOURS (Kyle: "each token we only use identical looks. Hence why 30x6 do 180 icons and
not like 468"): every version of a piece shows assets/icons/gear/t1_<class>_<slot>.png, which
world/gear_sets.icon_for() falls back to. Keying and cutting are T0's (tools/slice_t0_set_icons.py): only the magenta
connected to the sheet's edge is background, so violet sets keep their colour.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from slice_t0_set_icons import cut, SHEET_DIR, OUT  # noqa: E402
import slice_t0_set_icons as T0  # noqa: E402

SLOTS = ["head", "shoulder", "chest", "hands", "legs", "feet"]

#: sheet number -> the classes on it, top row first (docs/archive/t1_set_icon_prompts.md)
SHEETS = {
    1: ["Warrior", "Paladin", "Knight of Xoroth"],
    2: ["Guardian", "Cultist", "Starcaller"],
    3: ["Sun Cleric", "Primalist", "Shaman"],
    4: ["Hunter", "Witch Hunter", "Tinker"],
    5: ["Venomancer", "Reaper", "Rogue"],
    6: ["Druid", "Barbarian", "Witch Doctor"],
    7: ["Felsworn", "Templar", "Bloodmage"],
    8: ["Ranger", "Runemaster", "Priest"],
    9: ["Mage", "Warlock", "Necromancer"],
    10: ["Pyromancer", "Chronomancer", "Stormbringer"],
}


def find_rows(rgb):
    """Rows of six framed icons, in reading order (T0's finder, six to a row)."""
    flat = [icon for row in T0.find_icons(rgb) for icon in row]
    flat.sort(key=lambda f: f[1][0].start)
    rows = [flat[i:i + 6] for i in range(0, len(flat), 6)]
    return [sorted(r, key=lambda f: f[1][1].start) for r in rows]


def main():
    sets = json.loads((ROOT / "data/items/gear_sets.json").read_text(encoding="utf-8"))["sets"]
    OUT.mkdir(parents=True, exist_ok=True)
    done, problems, waiting = 0, [], []
    for n, classes in SHEETS.items():
        path = SHEET_DIR / f"t1_sets_sheet{n}.png"
        if not path.exists():
            waiting.append((n, classes))
            continue
        rgb = np.asarray(Image.open(path).convert("RGB"))
        rows = find_rows(rgb.astype(np.float64))
        if len(rows) != len(classes) or any(len(r) != 6 for r in rows):
            problems.append(f"sheet {n}: found rows of {[len(r) for r in rows]}, wanted {len(classes)} rows of 6")
            continue
        for char_class, row in zip(classes, rows):
            sid = "t1_" + char_class.lower().replace(" ", "_")
            if sid not in sets:
                problems.append(f"no set {sid}")
                continue
            for slot, (mask, sl) in zip(SLOTS, row):
                cut(rgb, mask, sl).save(OUT / f"{sid}_{slot}.png")
                done += 1
    print(f"{done} T1 set-piece icons written to {OUT.relative_to(ROOT)}")
    for n, classes in waiting:
        print(f"  waiting on sheet {n}: {', '.join(classes)}")
    for p in problems:
        print("  PROBLEM", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
