"""Every piece of gear that's written down anywhere has to go on somebody (28 Dec 2026: 435 two-handers said "two_hand", there's no such place on a character, and a click did nothing).

    PYTHONPATH=. python3 tools/qa_every_slot_fits.py
"""
import collections
import contextlib
import glob
import io
import json
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path[:0] = ["."]


def rows(node):
    if isinstance(node, dict):
        if isinstance(node.get("name"), str) and isinstance(node.get("slot"), str) and ("item_level" in node or "weapon_type" in node or "armor_type" in node):
            yield node
        for v in node.values():
            yield from rows(v)
    elif isinstance(node, list):
        for v in node:
            yield from rows(v)


def main():
    from entities.equipment import Equipment
    from entities.item import Item
    eq, bad, seen = Equipment(), collections.defaultdict(list), 0
    for path in sorted(glob.glob("data/**/*.json", recursive=True)):
        if "/saves/" in path:
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if '"slot"' not in text:
            continue
        for r in rows(json.loads(text)):
            seen += 1
            it = Item(item_id="qa", name=r["name"], slot=r["slot"], item_level=int(r.get("item_level") or 1), rarity=r.get("rarity") or "common", armor_type=r.get("armor_type"), weapon_type=r.get("weapon_type"))
            if it.is_gear and it.slot not in ("bag", "use") and not (eq.has_slot_for(it) and eq.slot_options(it)):
                bad[(r["slot"], path)].append(r["name"])
    for (slot, path), names in sorted(bad.items()):
        print(f"  - {path}: {len(names)} with the slot '{slot}', which nobody has ({names[0]})")
    print("FAIL  slots" if bad else f"Every slot fits: OK ({seen} pieces)")
    return 1 if bad else 0


if __name__ == "__main__":
    with contextlib.redirect_stderr(io.StringIO()):
        code = main()
    sys.exit(code)
