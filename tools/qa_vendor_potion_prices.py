#!/usr/bin/env python3
"""No potion, elixir or flask is sold under its floor (world/consumable_prices.py).

Kyle, 3 Dec 2026: "4 silver for a lvl 30 flask? fuck no" and "no point in AH if this is this cheap". The builders that
write these files set their own prices, so a rebuild could put the old ones back; this catches it.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def findings():
    from world.consumable_prices import floor_for
    d = json.loads((ROOT / "data/consumables/consumable_types.json").read_text(encoding="utf-8"))
    bad = []
    for cat in ("health_potions", "mana_potions", "elixirs"):
        for e in d.get(cat, []):
            f = floor_for(cat, e)
            if f and (e.get("vendor_price") or 0) < f:
                bad.append(f"vendor price: {e['consumable_id']} costs {e.get('vendor_price')}c, under its floor of {f}c")
    return bad


def main():
    bad = findings()
    for b in bad[:20]:
        print("  FAIL", b)
    if bad:
        return 1
    print("vendor potion prices OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
