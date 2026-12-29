#!/usr/bin/env python3
"""Every hand-crafted trinket and relic at level 30+ does something, and what it does is sound. In the QA gate.

    PYTHONPATH=. python3 tools/qa_item_effects.py

  * each one carries a proc or an on-use, its own or from data/items/item_effects.json (tools/build_item_effects.py)
  * every spell a relic answers to, or resets, is a real ability of a class that can wear that relic
  * no buff is a sliver: a power buff is at least half the item level, a primary at least a fifth, armour at least
    three times (Kyle: no "+0.1 haste")
  * the effect suits the player the stats are for (tools/qa_proc_fit.py's rules, run on the table effects too)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

WEARERS = {"idol": ("druid_",), "libram": ("paladin_", "sun_cleric_", "templar_"),
           "totem": ("shaman_", "primalist_")}
POWER = {"attack_power", "spell_power", "healing_power", "nature_spell_power", "fire_spell_power",
         "frost_spell_power", "shadow_spell_power", "arcane_spell_power", "holy_spell_power"}
PRIMARY = {"strength", "agility", "intellect", "stamina", "spirit"}


def ability_ids():
    ids = set()
    for f in (ROOT / "data/abilities").glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        ab = d.get("abilities", d) if isinstance(d, dict) else d
        if isinstance(ab, dict):
            ids |= {k for k, v in ab.items() if isinstance(v, dict)}
        else:
            ids |= {a.get("ability_id") for a in ab if isinstance(a, dict)}
    return ids


def findings():
    from build_item_effects import hand_crafted
    from qa_proc_fit import check, gives_check
    table = json.loads((ROOT / "data/items/item_effects.json").read_text(encoding="utf-8"))["effects"]
    known = ability_ids()
    bad = []
    for name, it in hand_crafted().items():
        fx = table.get(name) or {}
        proc, use = it.get("proc") or fx.get("proc"), it.get("use") or fx.get("use")
        if not proc and not use:
            bad.append(f"{name} (level {it['item_level']}) is a stat stick")
            continue
        il = int(it["item_level"])
        stats = {**(it.get("primary_stats") or {}), **(it.get("secondary_stats") or {})}
        wt = it.get("weapon_type")
        if proc:
            p = check(stats, proc)
            if p:
                bad.append(f"{name} has {p}")
            ids = list(proc.get("ability_filter") or [])
            rc = proc.get("reset_cooldown") or {}
            ids += list(rc.get("abilities") or ([] if not rc.get("ability") else [rc["ability"]]))
            for a in ids:
                if a not in known:
                    bad.append(f"{name} answers to {a}, which is no ability")
                elif wt in WEARERS and not a.startswith(WEARERS[wt]):
                    bad.append(f"{name} is a {wt} but answers to {a}")
        ae = (proc or {}).get("apply_effect") or {}
        mods = dict(ae.get("stat_mods") or {}) if isinstance(ae, dict) else {}
        if use:
            mods.update(use.get("stat_mods") or {})
            g = gives_check(stats, set(use.get("stat_mods") or {}))
            if g:
                bad.append(f"{name}'s on-use {g}")
        stacks = int(ae.get("max_stacks") or 1) if isinstance(ae, dict) else 1
        for st, v in mods.items():
            # a percentage is judged at its full stack (Den-Mother's Tooth: 3% armour, five times), and 5% is no sliver
            if st.endswith("_pct"):
                # damage_taken_pct is a fraction (entities/character: taken_mult += it, so -0.25 is a quarter less
                # damage taken), every other _pct here a whole percent; a reduction is negative, so judge its size
                size = abs(v) * (100 if st == "damage_taken_pct" else 1)
                if size * stacks < (4 if ae.get("on_target") else 5):           # 4% more damage from the whole party isn't one either
                    bad.append(f"{name} hands out a sliver: +{v}% {st}")
                continue
            floor = il // 2 if st in POWER else (il // 5 if st in PRIMARY else (il * 3 if st == "armor" else il // 5))
            if (abs(v) if ae.get("on_target") else v) < floor:         # what's taken off an enemy is written as a minus
                bad.append(f"{name} hands out a sliver: +{v} {st}")
    return bad


if __name__ == "__main__":
    b = findings()
    for x in b:
        print(x)
    print("trinket and relic effects OK" if not b else f"{len(b)} problem(s)")
    sys.exit(1 if b else 0)
