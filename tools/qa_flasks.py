#!/usr/bin/env python3
"""Flasks hold both elixir slots (Kyle, 14 Dec 2026: "We also need proper raid flasks (battle + guardian) or independent
guardian and battle elixirs").

    PYTHONPATH=. python3 tools/qa_flasks.py

  1. a flask goes on only with both elixir slots free, fills both, and its stats count once;
  2. while it's up, neither a battle nor a guardian elixir goes on;
  3. it lasts an hour, both slots run out together, and the stats go with them;
  4. a battle and a guardian elixir still go on side by side, each counting;
  5. after a save and load it still counts once;
  6. every raid brew and meal is in the game with its own icon and a recipe in its raid's pool.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def _consumable(cid):
    from entities.consumable import Consumable
    d = json.loads((ROOT / "data/consumables/consumable_types.json").read_text(encoding="utf-8"))
    for rows in d.values():
        if isinstance(rows, list):
            for r in rows:
                if r.get("consumable_id") == cid:
                    return Consumable.from_dict({**r, "quantity": 1})
    return None


def findings():
    from entities.character import Character
    bad = []
    flask, battle, guard = (_consumable("raid_flask_zero_light"), _consumable("raid_elixir_lattice_sight"),
                            _consumable("raid_elixir_glass_skin"))
    if None in (flask, battle, guard):
        return ["the raid flask or elixirs aren't in consumable_types.json"]
    hero = Character("Flasker", "Mage", level=60)
    base = hero.get_active_buff_stats().get("spell_power", 0)
    if not flask.can_use(hero):
        bad.append("a flask can't go on with both slots free")
    hero.apply_consumable_buff(flask.buff_category, flask)
    if hero.guardian_buff is None or hero.battle_buff is None:
        bad.append("a flask didn't fill both elixir slots")
    got = hero.get_active_buff_stats().get("spell_power", 0) - base
    if got != flask.stat_bonuses["spell_power"]:
        bad.append(f"a flask's spell power counted {got}, not {flask.stat_bonuses['spell_power']}")
    hero.consumable_cooldown = 0
    if battle.can_use(hero) or guard.can_use(hero):
        bad.append("an elixir went on over a flask")
    from entities.character import _buff_to_data, _buff_from_data
    back = Character("Flasker", "Mage", level=60)
    back.guardian_buff = _buff_from_data(_buff_to_data(hero.guardian_buff))
    back.battle_buff = _buff_from_data(_buff_to_data(hero.battle_buff))
    got = back.get_active_buff_stats().get("spell_power", 0) - base
    if got != flask.stat_bonuses["spell_power"]:
        bad.append(f"after a save and load a flask counted {got}")
    if flask.effect_duration != 3600:
        bad.append(f"a flask lasts {flask.effect_duration} seconds, not an hour")
    hero.update_buff_timers(3601)
    if hero.guardian_buff or hero.battle_buff or hero.get_active_buff_stats().get("spell_power", 0) != base:
        bad.append("a flask's slots didn't run out together")
    if not flask.can_use(hero):
        bad.append("a second flask couldn't go on after the first ran out")
    hero.apply_consumable_buff(battle.buff_category, battle)
    hero.consumable_cooldown = 0
    if flask.can_use(hero):
        bad.append("a flask went on over a battle elixir")
    if not guard.can_use(hero):
        bad.append("a guardian elixir couldn't go on beside a battle elixir")
    hero.apply_consumable_buff(guard.buff_category, guard)
    s = hero.get_active_buff_stats()
    if s.get("spell_power", 0) - base != battle.stat_bonuses["spell_power"] or "intellect" not in s:
        bad.append("a battle and a guardian elixir side by side didn't both count")
    # 6
    from entities.consumable_icons import icon_for
    sys.path.insert(0, str(ROOT / "tools"))
    import build_raid_crafting as RC
    from world.recipe_finds import raid_pool
    pools = {r: set(raid_pool(r)) for r in ("underforge", "gallery_zero", "sunless_call", "fallen_bluff")}
    for (raid, _cat, rec, rid, *_x) in RC.CONSUMABLES:
        cid = rec["consumable_id"]
        if _consumable(cid) is None:
            bad.append(f"{cid} isn't in the game")
        if icon_for(cid) != cid:
            bad.append(f"{cid} has no icon of its own")
        if rid not in pools[raid]:
            bad.append(f"{rid} isn't in {raid}'s pattern pool")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAIL ({len(bad)})")
        for b in bad:
            print("  - " + b)
        return 1
    print("flasks: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
