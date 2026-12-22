#!/usr/bin/env python3
"""Every spec has a class-book trinket, and it answers to what that spec really casts. A simulation: a few minutes.

    PYTHONPATH=. python3 tools/qa_class_book_specs.py

Kyle, 21 Dec 2026: "Ensure all specs. Also mage gets healer option and shaman gets tank too". Damage specs run their own
rotation (tools/sim_dps_parity.py) and the share of casts the trinket answers to is measured; healers and tanks are
built with their talents, and must know at least two of the abilities named.
"""
import contextlib
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
import sim_dps_parity as S  # noqa: E402
import sim_matrix as M  # noqa: E402


def main():
    from combat.combat_engine import CombatEngine
    from world.creature_manager import CreatureManager
    from entities.loot_generator import LootGenerator
    with contextlib.redirect_stdout(io.StringIO()):
        cm, gen = CreatureManager(), LootGenerator()
    items = json.loads((ROOT / "data/items/class_books.json").read_text(encoding="utf-8"))["items"]
    gear = json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8"))
    casts = Counter()
    real = CombatEngine.execute_ability

    def seen(self, who, aid, *a, **k):
        out = real(self, who, aid, *a, **k)
        if out[0]:
            casts[aid] += 1
        return out
    CombatEngine.execute_ability = seen
    bad = []
    for spec, v in gear.items():
        if not (isinstance(v, dict) and v.get("class")):
            continue
        cls, job = v["class"], {"tank": "tanking", "healer": "healing"}.get(v["role"], "damage")
        name = spec[len(cls) + 1:].replace("_", " ").title()
        mine = [i for i in items.values() if i["class_book"] == cls and i["job"].startswith(job)]
        fit = [i for i in mine if re.search(rf"\b{name}\b", i["suits"])]
        if len(fit) != 1:
            bad.append(f"{spec}: {len(fit)} trinkets name it ({[i['suits'] for i in mine]})")
            continue
        ids = set(fit[0]["proc"]["ability_filter"])
        if job == "damage":
            casts.clear()
            S.damage_per_turn(spec, 60, 40, gen, cm)
            n = sum(casts.values())
            share = sum(casts[a] for a in ids) / max(1, n)
            ok = share >= 0.25
            note = f"{share:4.0%} of its casts" + ("" if ok else f"  it casts {casts.most_common(6)}")
        else:
            with contextlib.redirect_stdout(io.StringIO()):
                char = M.build(spec, {"tanking": "tank", "healing": "healer"}[job], 60, "geared", gen)
            known = {a for a in ids if a in {getattr(x, "ability_id", x) for x in char.ability_book.get_all_abilities()}} \
                if hasattr(char.ability_book, "get_all_abilities") else ids & set(char.ability_book.abilities)
            ok, note = len(known) >= 2, f"knows {len(known)} of {len(ids)}" + ("" if len(known) >= 2 else f" {sorted(ids)}")
        print(f"{'ok ' if ok else 'BAD'} {spec:34} {fit[0]['name']:34} {note}", flush=True)
        if not ok:
            bad.append(spec)
    print("\n".join(bad) if bad else "every spec's trinket answers to what it casts")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
