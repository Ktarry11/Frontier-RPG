#!/usr/bin/env python3
"""Party feasts: one use of a feast or a shared drink feeds everyone in the party.

    PYTHONPATH=. python3 tools/build_party_feasts.py

Kyle, 11 Dec 2026: "so we can have party feasts, why not build that ability? For both food and drink". The ability is
entities/consumable.Consumable.use(party=...): a consumable whose data says "party": true gives every living member the
regen and the buff from one use (the bag screen and the rest button pass the party). This marks which ones: the meals
already written as feasts and tables, and two drinks that are passed round. Their recipes make one, not two, since one
feeds the table. ADDITIVE and idempotent.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CON = ROOT / "data/consumables/consumable_types.json"
REC = ROOT / "data/crafting/recipes.json"
NOTE = " Shared with the whole party."

FEASTS = ["meal_cooked_feast_roast", "meal_cooked_sagefish_feast", "meal_cooked_feast_platter",
          "meal_cooked_bulwark_feast", "meal_cooked_seer_s_table", "meal_cooked_old_guard_s_feast",
          "meal_cooked_banquet_service", "meal_cooked_cooks_own_table", "horn_feast_warped_kodo",
          "sea_feast_deepcaller", "meal_seafarers_feast", "drink_bluff_plains_mead", "drink_everlook_frost_ale"]


def main():
    con = json.loads(CON.read_text(encoding="utf-8"))
    found = set()
    for cat, rows in con.items():
        if not isinstance(rows, list):
            continue
        for c in rows:
            if isinstance(c, dict) and c.get("consumable_id") in FEASTS:
                c["party"] = True
                if NOTE.strip() not in c["description"]:
                    c["description"] = c["description"].rstrip() + NOTE
                found.add(c["consumable_id"])
    missing = set(FEASTS) - found
    if missing:
        raise SystemExit(f"not found: {sorted(missing)}")
    rec = json.loads(REC.read_text(encoding="utf-8"))
    n = 0
    for book in rec["professions"].values():
        for r in (book.get("recipes") or {}).values():
            o = r.get("output") or {}
            if o.get("kind") == "consumable" and o.get("consumable_id") in FEASTS and r.get("count", 1) != 1:
                r["count"] = 1
                n += 1
    CON.write_text(json.dumps(con, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    REC.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(found)} party feasts and drinks; {n} recipes now make one")


if __name__ == "__main__":
    main()
