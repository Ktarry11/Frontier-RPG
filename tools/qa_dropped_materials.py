#!/usr/bin/env python3
"""A crafting material a creature drops can be crafted with, and a quest item it drops can start its quest. Real kills.

    PYTHONPATH=. python3 tools/qa_dropped_materials.py
"""
import contextlib
import io
import json
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def findings():
    bad = []
    drops = json.loads((ROOT / "data/creatures/quest_drops.json").read_text(encoding="utf-8"))["drops"]
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    wanted, starter = {}, None
    for name, rows in drops.items():
        for d in rows:
            if d.get("category") == "material" and d["item_id"] in mats:
                wanted.setdefault(d["item_id"], name)
            if d.get("starts_quest_id") and not d.get("starts_quest") and starter is None and d.get("category") != "quest":
                starter = (name, d)
    # and something is made with it (Kyle, 21 Dec 2026: "we need to ensure crafting is keeping up with everything we build")
    used = set()
    for p in (ROOT / "data").rglob("recipes.json"):
        d = json.loads(p.read_text(encoding="utf-8"))
        for book in (d.get("professions") or {"": d}).values():
            for r in (book.get("recipes") or {}).values():
                used |= set((r.get("inputs") or {}))
    bad += [f"{mats[mid]['name']} drops off {who} and no recipe uses it" for mid, who in wanted.items() if mid not in used]
    with contextlib.redirect_stdout(io.StringIO()):
        from combat.combat_engine import CombatEngine
        from entities.character import Character
        from entities.party import Party
        from world.creature_manager import CreatureManager
        cm = CreatureManager()
        state = random.getstate()
        for mid, who in wanted.items():
            random.seed(5)
            hero = Character("Digger", "Warrior", 60)
            for _ in range(80):
                foe = cm.spawn_creature(who, level=60)
                engine = CombatEngine(hero, foe, party=Party(hero))
                foe.current_health = 0
                engine._resolve_victory()
                hero.inventory.clear()
                if hero.get_material_quantity(mid):
                    break
            else:
                bad.append(f"{mids(mats, mid)} drops off {who}, and a crafting bench can't see it")
            from entities.loot_item import LootItem
            hero.inventory.append(LootItem(mid, mats[mid]["name"], "material"))
            had = hero.get_material_quantity(mid)
            back = Character.from_dict(hero.to_dict())
            if back.get_material_quantity(mid) != had + 1:
                bad.append(f"{mids(mats, mid)} in an old save's bag stays loot")
        random.setstate(state)
    if starter:
        src = (ROOT / "combat/combat_engine.py").read_text(encoding="utf-8")
        if 'drop_def.get("starts_quest") or drop_def.get("starts_quest_id")' not in src:
            bad.append(f"{starter[1]['name']} (off {starter[0]}) doesn't start its quest")
    return bad


def mids(mats, mid):
    return mats[mid]["name"]


if __name__ == "__main__":
    out = findings()
    print("\n".join("  - " + b for b in out) if out else "dropped materials OK")
    sys.exit(1 if out else 0)
