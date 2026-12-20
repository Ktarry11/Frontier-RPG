"""Every consumable, material and quest drop has a picture the game can find.

Kyle, 19 Dec 2026, on items drawn as two letters in a shop: tint or reuse an icon rather than leave one without
("it doesn't need one icon, you can colour tint or reuse some"; tools/tint_missing_consumable_icons.py does that).
This checks the way the screens look things up:
  * a consumable: entities/consumable_icons.icon_for finds a file in assets/icons/consumables;
  * a material: its gathering folder's file (assets/gathering_nodes/<folder>/<icon>.png), or failing that an icon
    the icon renderer can load (the shop and the bags try both);
  * a quest drop: its icon id is in one of the icon renderer's folders, or it's a material with art.

Run: python tools/qa_item_icons_present.py
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def main():
    from entities.consumable_icons import icon_for, _ICON_DIR
    from entities.consumable_manager import ConsumableManager
    import icon_system_core as I
    with contextlib.redirect_stdout(io.StringIO()):
        cm = ConsumableManager()
        from world.gathering_manager import GatheringNodeManager, MATERIAL_TYPE_FOLDERS
        gm = GatheringNodeManager()
    dirs = [Path(getattr(I.IconRenderer, n)) for n in (
        "ABILITY_ICON_DIR", "TALENT_ICON_DIR", "BAG_ICON_DIR", "GEAR_ICON_DIR", "VENDOR_TRASH_ICON_DIR",
        "QUEST_ITEM_ICON_DIR", "CONSUMABLE_ICON_DIR", "RECIPE_ICON_DIR", "COLLECTION_ICON_DIR")]

    def renderer_has(icon):
        return bool(icon) and any((d / f"{icon.split('~')[0]}.png").exists() for d in dirs)

    no_cons = [c for c in cm.consumables_db if not (icon_for(c) and (_ICON_DIR / f"{icon_for(c)}.png").exists())]
    check(not no_cons, f"all {len(cm.consumables_db)} consumables have a picture {no_cons[:8]}")

    def mat_ok(mid, m):
        t = m.get("material_type") if isinstance(m, dict) else getattr(m, "material_type", None)
        icon = (m.get("icon_id") if isinstance(m, dict) else getattr(m, "icon_id", None)) or mid
        folder = MATERIAL_TYPE_FOLDERS.get(t, t)
        return os.path.exists(f"assets/gathering_nodes/{folder}/{icon}.png") or renderer_has(icon)
    no_mat = [mid for mid, m in gm.materials.items() if not mat_ok(mid, m)]
    check(not no_mat, f"all {len(gm.materials)} materials have a picture {no_mat[:8]}")

    drops = json.loads(Path("data/creatures/quest_drops.json").read_text(encoding="utf-8"))
    bad = set()

    def walk(o):
        if isinstance(o, dict):
            if "item_id" in o and "icon_id" in o:
                iid = o["item_id"]
                if not (renderer_has(o["icon_id"]) or (iid in gm.materials and mat_ok(iid, gm.materials[iid]))):
                    bad.add(iid)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(drops)
    check(not bad, f"every quest drop has a picture {sorted(bad)[:8]}")

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
