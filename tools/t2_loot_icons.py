#!/usr/bin/env python3
"""What every T2 raid drop looks like (30 Dec 2026). Idempotent; tools/raid_builder.py and tools/finish_zones.sh run it.

    PYTHONPATH=.:tools python3 tools/t2_loot_icons.py [--check]

Kyle: "weapons and some armor and the T2 sets should get new icons", rings, necklaces and trinkets can stay as they are, and "T2 raid loot can be reskinned a bit from itself but not from base game". So a weapon has a picture of its own,
armor takes its raid's own suit (his sheets, tools/slice_t2_icons.py), and where a raid has more of one piece than there are pictures, the next one's the same picture in another color. No two drops look the same."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
GEAR = ROOT / "assets/icons/gear"
#: whose suit each raid drops first, and then the others
LOOKS = {"raid_himmelhval": ("sky", "deep", "wild"), "raid_three_nights": ("sky", "wild", "deep"), "raid_longfall": ("deep", "sky", "wild"), "raid_eighteen_thrones": ("deep", "sky", "wild"), "t2_hunts": ("wild", "sky", "deep")}
#: how far round the colors go for the second, the third and so on
TURNS = (0, 150, 215, 95, 30, 185, 60, 250, 120, 275, 335, 80)
#: the cloaks with enough color in them to be worth turning
BRIGHT = (1, 3, 4, 5, 9, 10, 11, 12, 13, 14, 15)
PIECES = ("head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet")


def turned(base, turn):
    """A picture with its colors turned, saved under its own name. Gray stays gray, and nothing's turned to hot pink."""
    if not turn:
        return base
    name = f"{base}_t{turn}"
    if not (GEAR / f"{name}.png").exists():
        im = Image.open(GEAR / f"{base}.png").convert("RGBA")
        a = np.asarray(im).copy()
        hsv = np.asarray(Image.fromarray(a[..., :3]).convert("HSV")).astype(float)
        h = (hsv[..., 0] + turn / 360 * 255) % 255
        h = np.where((h > 205) & (h < 240), h - 45, h)
        hsv[..., 0] = h
        hsv[..., 1] = np.clip(hsv[..., 1] * 1.05 + 6 * (hsv[..., 2] > 90), 0, 255)
        a[..., :3] = np.asarray(Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB"))
        Image.fromarray(a, "RGBA").save(GEAR / f"{name}.png")
    return name


def drops(d):
    for who, rows in d.items():
        if isinstance(rows, list):
            for it in rows:
                if isinstance(it, dict) and "item_level" in it and it.get("slot"):
                    yield it


def main():
    from entities.boss_loot import _item_from_def
    from tools.slice_t2_icons import slug
    used, bad, n = {}, [], 0
    for f, looks in LOOKS.items():
        p = ROOT / f"data/loot/{f}_loot.json"
        raw = p.read_text(encoding="utf-8")
        d = json.loads(raw)
        for it in drops(d):
            slot, kind = it["slot"], it.get("armor_type")
            if it.get("weapon_type"):
                icon = f"gear_t2w_{slug(it['name'])}"
                if not (GEAR / f"{icon}.png").exists():
                    from entities.item import seed_name          # its picture's still filed under the name it had first
                    icon = f"gear_t2w_{slug(seed_name(it['name']))}"
                if not (GEAR / f"{icon}.png").exists():
                    bad.append(f"{it['name']} has no picture")
                    continue
            elif slot == "back":
                k = used["back"] = used.get("back", -1) + 1
                icon = f"gear_t2a_cloak_{k + 1:02d}" if k < 16 else turned(f"gear_t2a_cloak_{BRIGHT[(k - 16) % len(BRIGHT)]:02d}", TURNS[1 + (k - 16) // len(BRIGHT)])
            elif slot in PIECES and kind in ("cloth", "leather", "mail", "plate"):
                have = [x for x in looks if (GEAR / f"gear_t2a_{x}_{kind}_{slot}.png").exists()]
                icon = None
                for turn in TURNS:
                    for look in have:
                        if (look, kind, slot, turn) not in used:
                            used[look, kind, slot, turn] = it["name"]
                            icon = turned(f"gear_t2a_{look}_{kind}_{slot}", turn)
                            break
                    if icon:
                        break
                if not icon:
                    bad.append(f"{it['name']}: out of pictures")
                    continue
            else:
                continue                                     # rings, necklaces and trinkets
            if it.get("icon_id") != icon:
                if "--check" in sys.argv:
                    bad.append(f"{it['name']} should be {icon}, and it's {it.get('icon_id')}")
                it["icon_id"] = icon
            if "--check" in sys.argv and _item_from_def(it).icon_id != icon:
                bad.append(f"{it['name']} drops with somebody else's picture")
            n += 1
        if "--check" not in sys.argv:
            ind = 1 if raw[2:4] != "  " else 2
            p.write_text(json.dumps(d, indent=ind, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{n} T2 drops with pictures of their own")
    for b in bad[:12]:
        print("  -", b)
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
