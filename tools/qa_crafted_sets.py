#!/usr/bin/env python3
"""Crafted gear sets hold together (tools/build_crafted_sets.py).

    PYTHONPATH=. python3 tools/qa_crafted_sets.py

Kyle, 11 Dec 2026: "we can have set bonuses up to 3 or 4 crafted... But not class specific ever."

  1. Every set is 3 or 4 pieces, in different slots, all one armour type, and names no class.
  2. Every piece's recipe stamps that set, and nothing else stamps a set that doesn't list it.
  3. No two bonuses of a set give the same stat, and its top bonus is a proc.
  4. Crafting the pieces really makes items in the set, and wearing them turns the bonuses on in order.
"""
import contextlib
import glob
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def findings():
    bad = []
    sets = json.loads((ROOT / "data/items/crafted_sets.json").read_text(encoding="utf-8"))["sets"]
    recs = {}
    for p in glob.glob(str(ROOT / "data/**/recipes.json"), recursive=True):
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        for book in (d["professions"] if "professions" in d else {"_": d}).values():
            recs.update(book.get("recipes") or {})
    for rid, r in recs.items():
        sid = (r.get("output") or {}).get("set_id")
        if sid and rid not in (sets.get(sid) or {}).get("recipes", {}).values():
            bad.append(f"{rid} stamps {sid}, which doesn't list it")
    for sid, s in sets.items():
        n = len(s["pieces"])
        if n not in (3, 4):
            bad.append(f"{sid}: {n} pieces")
        if s.get("class"):
            bad.append(f"{sid}: names a class ({s['class']})")
        arms = set()
        for slot, rid in s["recipes"].items():
            o = (recs.get(rid) or {}).get("output") or {}
            if o.get("set_id") != sid:
                bad.append(f"{sid}: {rid} doesn't stamp the set")
            if o.get("slot") != slot:
                bad.append(f"{sid}: {rid} is not a {slot}")
            arms.add(o.get("armor_type"))
        # roles from the items crafting makes, never the recipe's label (the two can disagree)
        sys.path.insert(0, str(ROOT / "tools"))
        import build_crafted_gear as C
        import build_crafted_sets as B
        roles = set()
        for rid in s["recipes"].values():
            ident = ((recs.get(rid) or {}).get("output") or {}).get("item", {}).get("identity")
            if ident in C.IDENTITIES:
                roles.add(B.role_of(ident, C.IDENTITIES[ident][1]))
        if len({B.FAMILY.get(r) for r in roles}) > 1:
            bad.append(f"{sid}: its pieces lean different ways {sorted(roles)}")
        if "caster" in roles and "healer" in roles:
            bad.append(f"{sid}: mixes caster and healer pieces")
        if len(arms) != 1:
            bad.append(f"{sid}: mixes armour types {arms}")
        seen = set()
        for need in sorted(s["bonuses"], key=int):
            st = set((s["bonuses"][need].get("stats") or {}))
            if st & seen:
                bad.append(f"{sid}: the {need}-piece bonus repeats {st & seen}")
            seen |= st
        if "proc" not in s["bonuses"][str(n)]:
            bad.append(f"{sid}: its {n}-piece bonus isn't a proc")
    # 4: one set of each size, end to end
    from entities.character import Character
    from world import crafted_items, gear_sets as GS
    for sid in [next((k for k, v in sets.items() if len(v["pieces"]) == n), None) for n in (3, 4)]:
        if not sid:
            continue
        with contextlib.redirect_stdout(io.StringIO()):
            c = Character(name="T", char_class="Warrior", level=60)
        got = []
        for rid in sets[sid]["recipes"].values():
            it = crafted_items.build(recs[rid])
            if getattr(it, "set_id", None) != sid:
                bad.append(f"{sid}: crafting {rid} doesn't make a set piece")
                break
            c.equipment.slots[it.slot] = it
            got.append((bool(GS.active_bonuses(c)), bool(GS.active_procs(c))))
        want = [(False, False), (True, False)] + [(True, False)] * (len(got) - 3) + [(True, True)]
        if got != want:
            bad.append(f"{sid}: bonuses by pieces worn {got}, wanted {want}")
    return bad


if __name__ == "__main__":
    b = findings()
    print("\n".join(f"  - {x}" for x in b) or "crafted sets OK")
    sys.exit(1 if b else 0)
