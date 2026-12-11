#!/usr/bin/env python3
"""Soul resonances, capstone pacts and living runes, played (tools/build_rune_resonances.py, world/runes.py).

    PYTHONPATH=. python3 tools/qa_rune_resonances.py

  1. Every named trio names three real families, and no two trios are the same three.
  2. Three damage runes wake Warpath; the Reaper's three also wake the Reaper; rank 1 runes wake it at a third.
  3. Glass Cannon with three damage runes eases its drawback; with a tank rune in the trio it doesn't.
  4. A rune that has seen 100 kills grows its upside 10% and not its drawback; the growth survives a save.
  5. The Choir: a heal past full health leaves a shield on the target.
  6. The Reaper: a kill takes a turn off every cooldown.
"""
import contextlib
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def _hero(cls="Warrior"):
    from entities.character import Character
    with contextlib.redirect_stdout(io.StringIO()):
        return Character(name="T", char_class=cls, level=60)


def findings():
    from world import runes as R
    bad = []
    d = R.resonance_data()
    fams = {v["family"] for v in R.data()["runes"].values() if not v["capstone"]}
    trios = set()
    for k, res in d["named"].items():
        if not set(res["families"]) <= fams or len(set(res["families"])) != 3:
            bad.append(f"{k}: families {res['families']}")
        key = frozenset(res["families"])
        if key in trios:
            bad.append(f"{k}: the same trio as another")
        trios.add(key)
    if len(d["named"]) < 30:
        bad.append(f"only {len(d['named'])} named resonances")

    c = _hero()
    c.soul_runes = ["rune_execution_3", "rune_devastation_3", "rune_bloodlust_3", None]
    keys = [k for k, _r, _s in R.resonances(c)]
    if keys != ["role_damage", "reaper"]:
        bad.append(f"Execution, Devastation and Bloodlust wake {keys}, not Warpath and the Reaper")
    if abs(R.effects(c).get("low_health_damage_pct", 0) - (0.2 + 0.10)) > 1e-6:
        bad.append(f"the Reaper's +10% to wounded targets isn't on top of Execution's: {R.effects(c)}")
    c.soul_runes = ["rune_execution_1", "rune_devastation_3", "rune_bloodlust_3", None]
    sc = [s for k, _r, s in R.resonances(c) if k == "reaper"]
    if not sc or abs(sc[0] - 1 / 3) > 1e-6:
        bad.append(f"a rank 1 rune in the Reaper's trio scales it by {sc}, not a third")

    cap = next(k for k, v in R.data()["runes"].items() if v["capstone"] and v["family"] == "glass_cannon" and v["rank"] == 3)
    c.soul_runes = ["rune_execution_3", "rune_devastation_3", "rune_bloodlust_3", cap]
    if not R.pact(c):
        bad.append("Glass Cannon with three damage runes makes no pact")
    c.soul_runes = ["rune_execution_3", "rune_devastation_3", "rune_bulwark_3", cap]
    if R.pact(c):
        bad.append("Glass Cannon makes a pact with a tank rune in the trio")

    c = _hero()
    c.soul_runes = ["rune_precision_3", None, None, None]
    before = R.effects(c)
    R.record_kills(c, 100)
    after = R.effects(c)
    if abs(after["crit_chance"] - before["crit_chance"] * 1.1) > 1e-6:
        bad.append(f"100 kills grew Precision's crit {before['crit_chance']} -> {after['crit_chance']}, not 10%")
    if after["crit_damage_pct"] != before["crit_damage_pct"]:
        bad.append("100 kills grew Precision's drawback too")
    from entities.character import Character
    with contextlib.redirect_stdout(io.StringIO()):
        back = Character.from_dict(c.to_dict())
    if R.growth_kills(back, "rune_precision_3") != 100:
        bad.append("a rune's growth doesn't survive a save")

    # 5: the Choir
    from combat.status_effects import ProcTrigger
    healer, ally = _hero("Priest"), _hero("Warrior")
    healer.soul_runes = ["rune_communion_3", "rune_radiance_3", "rune_atonement_3", None]
    healer._sync_equipment_procs()
    healer.fire_proc_trigger(ProcTrigger.ON_HEAL_CAST, {"amount": 500, "target": healer, "healed": ally,
                                                         "ability_id": "priest_heal"})
    ally.current_health = ally.health - 100
    ally.heal(600)
    if not any(getattr(e, "effect_id", "") == "overheal_shield" and getattr(e, "absorb", 0) > 0
               for e in ally._effects()):
        bad.append("the Choir: healing past full health left no shield")

    # 6: the Reaper
    c = _hero()
    c.soul_runes = ["rune_execution_3", "rune_devastation_3", "rune_bloodlust_3", None]
    c._sync_equipment_procs()
    abil = [a for a in c.ability_book.get_all_abilities() if getattr(a, "cooldown", 0)]
    if abil:
        a = abil[0]
        a.turns_remaining = 3
        c.fire_proc_trigger(ProcTrigger.ON_KILL, {"amount": 0, "target": None})
        if a.turns_remaining != 2:
            bad.append(f"the Reaper: a kill left {a.name} at {a.turns_remaining} turns, not 2")
    return bad


if __name__ == "__main__":
    b = findings()
    print("\n".join(f"  - {x}" for x in b) or "rune resonances OK: trios wake, pacts ease, runes grow, the Choir "
                                                 "shields and the Reaper refreshes")
    sys.exit(1 if b else 0)
