#!/usr/bin/env python3
"""Every piece of gear from item level 60 carries Stamina (Kyle, 23 Dec 2026: "Treat it like wow... On 60+ gear").

    PYTHONPATH=. python3 tools/qa_stamina_60.py

entities/item.py puts it on as the piece is made, so hand-made loot, crafted gear, rolled drops and what's already in
somebody's bags all get it. This builds every hand-made piece and checks: at least the floor for its slot and item level,
a piece with more keeps it, nothing under 60 or on a trinket is touched, and a save and load changes nothing.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def findings():
    import raid_gear
    from entities.boss_loot import _item_from_def
    from entities.item import Item, stamina_floor
    raid_gear.FLOOR = 40
    bad, seen = [], 0
    for r in raid_gear.pool():
        it = _item_from_def(r)
        own = (r.get("primary_stats") or {}).get("stamina", 0)
        got = it.primary_stats.get("stamina", 0)
        least = stamina_floor(it.slot, it.item_level, it.rarity, it.weapon_type, it.armor_type)
        seen += least > 0
        # a piece with sockets pays for them out of its own stats (world/jewelcrafting.charge_sockets), never below the floor
        if got < least or (not it.sockets and got != max(int(own + 0.5), least)):
            bad.append(f"{it.name} ({it.slot}, item level {it.item_level}): {got} Stamina, should be {max(own, least)}")
        if (it.item_level < 60 or it.slot.startswith("trinket")) and least:
            bad.append(f"{it.name}: a floor of {least} on a {it.slot} at item level {it.item_level}")
        if Item.from_dict(it.to_dict()).primary_stats != it.primary_stats:
            bad.append(f"{it.name}: its stats changed over a save and a load")
    if seen < 1000:
        bad.append(f"only {seen} pieces found: the check isn't seeing the gear")
    return bad, seen


def main():
    bad, seen = findings()
    for b in bad[:20]:
        print("FAIL:", b)
    print(f"stamina at 60+: OK ({seen} hand-made pieces)" if not bad else f"{len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
