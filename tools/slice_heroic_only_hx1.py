#!/usr/bin/env python3
"""Heroic-only epics, HX1 (claude/heroic_only_icons_hx1.md): one 6 x 6 sheet of 36 icons.

    PYTHONPATH=. python3 tools/slice_heroic_only_hx1.py

Kyle, 20 Dec 2026: "Need some generic icon art for heroic items bro bro?", then "Naturally you can reskin some and leave
them as unused". The first eleven are the eleven dungeons' heroic-only pieces (tools/build_heroic_rewards.py). The other
25 are general heroic epics kept in reserve, as gear_epic_hx_reserve_<slot>_<n>, for the dungeons and heroics to come;
reskin them as they're needed.

The sheet (tools/icon_sheets/heroic_only_hx1.png, gitignored) is cut and keyed by tools/slice_crafted_epics_ce.py's
slicer: pure magenta only, de-fringed, centred on a 96x96 square in assets/icons/gear/.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slice_crafted_epics_ce as CE  # noqa: E402

SHEET = "tools/icon_sheets/heroic_only_hx1.png"
NAMED = ["Marrow-Gnawed Bracers", "Bindings of the Bound Winter", "Thunderwell Mantle", "Sallow's Boarding Cutlass",
         "Gemcutter's Leggings", "The Founder's Signet", "Anchor-Chain Girdle", "Lord-Keeper's Quiet Hood",
         "Treads of the Bound Hierarch", "Quell's Blasting Rifle", "Hide of the Oldest Herd"]
RESERVE = ["robe", "leather_helm", "mail_legs", "plate_chest", "cloth_shoulder", "leather_boots", "plate_legs",
           "mail_hands", "cloth_wrist", "leather_belt", "plate_feet", "cloak_1", "cloak_2", "neck_1", "neck_2",
           "ring_1", "ring_2", "staff", "polearm", "axe_1h", "mace_2h", "dagger", "bow", "wand", "shield"]


def icon_id(name):
    """A named piece's icon, gear_epic_hx_<name>; a reserve one, gear_epic_hx_reserve_<what>."""
    slug = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    return "gear_epic_hx_" + slug


NAMES = NAMED + [f"reserve {r}" for r in RESERVE]


def main():
    assert len(NAMES) == 36
    CE.epic_icon_id = icon_id
    out = CE.slice_sheet(SHEET, NAMES, cols=6, rows=6)
    print(f"wrote {len(out)} icons to {CE.OUT}")


if __name__ == "__main__":
    main()
