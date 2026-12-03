#!/usr/bin/env python3
"""Every crafted piece can be upgraded (Kyle, 2 Dec 2026: "We 100% need kits").

    PYTHONPATH=. python3 tools/qa_upgrade_kits.py

  1. every crafted armour and weapon pattern names a material that has a kit (world/upgrade_manager.MATERIAL_KITS);
  2. every kit is a real material with an icon on disk, and some recipe makes it;
"""
import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def findings():
    from world.upgrade_manager import MATERIAL_KITS
    from world.recipe_manager import _load_all_recipes
    from world.gathering_manager import MATERIAL_TYPE_FOLDERS
    R = _load_all_recipes()
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    tiers = set(MATERIAL_KITS.values())
    bad = []
    first = {}
    for rid, (p, r) in R.items():
        o = r.get("output") or {}
        if o.get("kind") not in ("armor", "weapon"):
            continue
        m = o.get("material_tier")
        if m not in tiers:
            bad.append(f"{rid} ({p}) is made from {m!r}, which has no upgrade kit")
        else:
            first[m] = min(first.get(m, 999), r.get("skill_required", 0))
    made = {}
    for rid, (p, r) in R.items():
        mid = (r.get("output") or {}).get("material_id")
        if mid in MATERIAL_KITS:
            made[mid] = min(made.get(mid, 999), r.get("skill_required", 0))
    for kid, m in MATERIAL_KITS.items():
        mat = mats.get(kid)
        if mat is None:
            bad.append(f"{kid} isn't a material")
            continue
        icon = ROOT / "assets/gathering_nodes" / MATERIAL_TYPE_FOLDERS["upgrade_kit"] / f"{mat.get('icon_id', kid)}.png"
        if not icon.exists():
            bad.append(f"{kid} has no icon")
        if kid not in made:
            if m in first:
                bad.append(f"nothing makes {kid}, and gear needs it")
            continue
    return bad


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        bad = findings()
    if bad:
        print(f"FAIL ({len(bad)})")
        for b in bad[:40]:
            print("  -", b)
        return 1
    print("upgrade kits OK: every crafted piece has a kit, and every kit can be made")
    return 0


if __name__ == "__main__":
    sys.exit(main())
