#!/usr/bin/env python3
"""An item's proc suits the player its stats are for. In the QA gate.

Kyle, 30 Nov 2026: "having a spell power trinket giving healing power proc is...interesting... or a thing with
healing power having damaging spells. We should be careful of these."

    heal procs (on_heal_cast)        the item carries healing power or spirit, and no spell power or attack power
    spell damage procs (on_damage_cast) the item carries spell power (any school) or intellect, and no healing power
    weapon procs (on_weapon_swing, on_crit, on_kill)  the item carries str, agi or attack power, and no healing power
    the buff a proc gives matches too: a heal proc never hands out spell or attack power, a damage proc never
    healing power. Defensive triggers (being hit, dodge, parry, block) and either-way triggers are not checked.

    PYTHONPATH=. python3 tools/qa_proc_fit.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPELL = {"spell_power", "fire_spell_power", "frost_spell_power", "shadow_spell_power", "nature_spell_power",
         "arcane_spell_power", "holy_spell_power"}
PHYS = {"strength", "agility", "attack_power"}


def _triggers():
    sys.path.insert(0, str(ROOT))
    from combat.status_effects import ProcTrigger
    return {v for k, v in vars(ProcTrigger).items() if k.isupper() and isinstance(v, str)}


TRIGGERS = _triggers()


def gives_check(stats, gives):
    """What a proc or an on-use hands out can't belong to another kind of player: a healer's item never gives spell
    or attack power, a damage caster's never healing or attack power, a physical item never spell or healing power."""
    has = {k for k, v in stats.items() if isinstance(v, (int, float)) and v > 0}
    if "healing_power" in has and gives & (SPELL | PHYS):
        return "hands a healer's item damage power"
    if has & SPELL and "healing_power" not in has and gives & ({"healing_power"} | PHYS):
        return "hands a caster's item healing or physical power"
    if has & PHYS and not has & (SPELL | {"healing_power", "intellect"}) and gives & (SPELL | {"healing_power"}):
        return "hands a physical item spell or healing power"
    return None


def check(stats, proc):
    """A problem string, or None."""
    trig = proc.get("trigger")
    if trig not in TRIGGERS:
        return f"a proc on '{trig}', which nothing fires"
    has = {k for k, v in stats.items() if isinstance(v, (int, float)) and v > 0}
    ae = proc.get("apply_effect") or {}
    ae = ae if isinstance(ae, list) else [ae]
    gives = {k for e in ae if isinstance(e, dict) for k in (e.get("stat_mods") or {})}
    if trig == "on_heal_cast":
        if has & (SPELL | {"attack_power"}) or not has & {"healing_power", "spirit"}:
            return "a heal proc on an item without healer stats"
        if gives & (SPELL | {"attack_power"}):
            return "a heal proc that hands out damage power"
    elif trig == "on_damage_cast":
        # one that heals somebody with the damage is the Cryotherapist's, who heals by hurting, so it wants both (Hrimveil, 29 Dec 2026)
        if ("healing_power" in has and not proc.get("smart_heal_pct")) or not has & (SPELL | {"intellect"}):
            return "a spell damage proc on an item without caster stats"
        if "healing_power" in gives:
            return "a spell damage proc that hands out healing power"
    elif trig == "on_weapon_swing" and not proc.get("ability_filter"):
        if "healing_power" in has or not has & PHYS:
            return "a weapon proc on an item without physical stats"
        if gives & ({"healing_power"} | SPELL):
            return "a weapon proc that hands out spell or healing power"
    # on_crit fires for spell crits too, on_kill for a spell's killing blow (Last Light of a Dying Star, 4 Dec 2026),
    # and on_cast for anything: only what they hand out is checked.
    g = gives_check(stats, gives)
    if g:
        return "a proc that " + g
    return None


def walk(o, out, path):
    if isinstance(o, dict):
        if o.get("name") and o.get("slot") and o.get("item_level") and isinstance(o.get("proc"), dict):
            stats = {**(o.get("primary_stats") or {}), **(o.get("secondary_stats") or {})}
            p = check(stats, o["proc"])
            if p:
                out.append(f"{path}: {o['name']} has {p}")
        for v in o.values():
            walk(v, out, path)
    elif isinstance(o, list):
        for v in o:
            walk(v, out, path)


def findings():
    out = []
    for f in sorted((ROOT / "data").rglob("*.json")):
        if "saves" in f.parts:
            continue
        try:
            walk(json.loads(f.read_text(encoding="utf-8")), out, str(f.relative_to(ROOT)))
        except (OSError, json.JSONDecodeError):
            pass
    return out


if __name__ == "__main__":
    b = findings()
    for x in b:
        print(x)
    print("procs fit their items" if not b else f"{len(b)} mismatch(es)")
    sys.exit(1 if b else 0)
