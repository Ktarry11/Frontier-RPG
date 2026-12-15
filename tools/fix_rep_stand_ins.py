#!/usr/bin/env python3
"""The Exalted and Revered rep patterns get their real level-60 ingredients. Idempotent.

    PYTHONPATH=. python3 tools/fix_rep_stand_ins.py [--check]

build_faction_rewards (and the faction builders made on it: Everlook, Thorium Point, the Nine Banners) writes every
rep pattern on PLACEHOLDER inputs marked "_rare_ingredients_todo", and build_master_crafting swaps them for each
trade's Master materials. The factions added after that builder last ran (14 Dec 2026: Everlook, Thorium Point and
the Nine Banners, 14 patterns) were left on the stand-ins, so their Exalted epics were made of nothing from level
60. build_master_crafting can't be re-run (it fails its own audit on an old m60 piece, tools/BUILDERS.md), so this is
the same swap on its own, with its rules imported, not copied.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT))


def main(write=True):
    import build_master_crafting as M
    import build_faction_rewards as F
    docs, swapped = {}, []
    for trade, (_b, epic_in, _t, epic_tier) in M.MATS.items():
        path = ROOT / "data" / M.TRADE_FILE[trade] / "recipes.json"
        d = docs.setdefault(path, json.loads(path.read_text(encoding="utf-8")))
        book = d["professions"][trade]["recipes"] if "professions" in d else d["recipes"]
        for rid, r in book.items():
            if not (rid.startswith("rep_") and r.get("_rare_ingredients_todo")):
                continue
            old_inputs = dict(r.get("inputs") or {})
            out = r.get("output") or {}
            slot = out.get("slot")
            made = out.get("item") if isinstance(out.get("item"), dict) else out
            if made.get("rarity") == "epic":
                r["inputs"], r["skill_required"], out["material_tier"] = M.scaled(epic_in, slot), 320, epic_tier
            elif (made.get("item_level") or 0) >= 66:
                r["inputs"], r["skill_required"], out["material_tier"] = M.scaled(M.MATS[trade][0], slot), 305, M.MATS[trade][2]
            else:
                pin, ptier = F.PLACEHOLDER[trade]
                r["inputs"], r["skill_required"], out["material_tier"] = M.scaled(dict(pin), slot), 300, ptier
            # a creature's material the pattern asked for (the Magma-Set Pendant's scorchglass scale) is its flavour,
            # not a stand-in: it stays
            r["inputs"].update({m: n for m, n in old_inputs.items() if m.startswith("mob_")})
            s = r["skill_required"]
            r["skill_range"] = [s + 3, s + 8, s + 13, s + 18] if s > 300 else [300, 305, 310, 315]
            del r["_rare_ingredients_todo"]
            swapped.append((trade, rid, s, dict(r["inputs"])))
    for t, rid, s, ins in swapped:
        print(f"  {t:15} {rid:34} skill {s}  {ins}")
    if write:
        for path, d in docs.items():
            path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(swapped)} rep pattern(s) {'given' if write else 'would get'} their real ingredients")
    return 1 if (swapped and not write) else 0


if __name__ == "__main__":
    sys.exit(main(write="--check" not in sys.argv))
