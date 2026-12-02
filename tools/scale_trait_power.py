#!/usr/bin/env python3
"""Every recruit's damage and healing traits beat what their own class can press, measured in play. Idempotent.

    PYTHONPATH=. SDL_VIDEODRIVER=dummy python3 tools/scale_trait_power.py --dry-run
    PYTHONPATH=. SDL_VIDEODRIVER=dummy python3 tools/scale_trait_power.py

Kyle, 1 Dec 2026, on Neil Hartley's Half-Life (rank 4: about 302 a turn on each enemy in a row, 12-turn cooldown): "Some
character trait skills are underscaled." The standing rule (13 Nov): "We need to ensure the END rank is stronger than
lvl 60 abilities. So that includes for dots, hots etc ... these should be massive 'oh shit' buttons, like trump cards.
hence why they have 10-15 turn CDs."

WHY THEY DRIFTED. tools/rank_kit_abilities.py sizes a trait's last rank from the class abilities' AUTHORED numbers, of
the same kind and width. Since then the classes have been re-shaped many times over (the rank curve, the healing
formula, the power coefficients, the spec kits), so a trait that was twice a class DoT on paper can lose in a fight to
the nuke beside it. Half-Life beat every AoE DoT a Felsworn has, and still did less over four turns, across a whole
row, than one Sargeras Embrace.

SO THIS MEASURES WHAT PLAY SEES: each recruit is built at 45 and 60 with the game's own gear, and every ability's
"with your gear" estimate is read (Ability.estimate_line, the number the tooltip shows).
  damage  a trait's whole cast (each target in a row counts 2.5, every enemy 3.5) must beat TRUMP times the best
          single cast their class has, of any width.
  heals   a single-target heal beats TRUMP times their best single-target class heal; a party heal (3 allies counted)
          beats TRUMP times their best party heal.
  bonuses a trait's own condition counts at half its cap (+25% a hit, up to 100%, counts 50%); one that always
          crits counts double; four strikes count four. A trait with a rider the estimate can't price (a share of
          maximum health, a stun, a party buff, an execute, stored damage) is left as it is (PLAIN).
A trait under its line gets a "trait_scale" (combat/ability_scaling.curved_ranks multiplies its ranks by it), the
smallest that clears both levels, capped at CAP. Nothing is ever scaled DOWN, and the authored ranks aren't touched,
so tools/rank_kit_abilities.py can still be re-run. Sworn skills ("slightly stronger than the other ones") clear
SWORN_TRUMP.
"""
import argparse
import contextlib
import copy
import io
import json
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

KITS = ROOT / "data/npcs/personal_kits.json"
SWORN = ROOT / "data/npcs/sworn_skills.json"
TRUMP, SWORN_TRUMP, CAP = 1.25, 1.4, 3.0
LEVELS = (45, 60)
FAMILY = {"dot": "dmg", "spell_dot": "dmg", "damage": "dmg", "ranged_damage": "dmg", "spell_damage": "dmg",
          "damage_and_heal": "dmg", "heal": "heal", "hot": "heal"}
WIDE = {"enemy_aoe": 2.5, "all_enemies": 3.5, "party": 3.0, "all_allies": 3.0}


def estimate(a, c):
    s = a.estimate_line(c) or ""
    m = re.search(r"about (\d+) to (\d+)", s)
    if m:
        return (int(m[1]) + int(m[2])) / 2
    m = re.search(r"about (\d+)", s)
    return float(m[1]) if m else 0.0


def condition(a):
    m = 2.0 if getattr(a, "always_crits", False) else 1.0
    m *= max(1, int(getattr(a, "repeat_hits", 1) or 1))
    for k in ("consecutive_target_bonus", "per_use_bonus"):
        v = getattr(a, k, None)
        if isinstance(v, dict):
            m *= 1 + v.get("cap", 0) / 200
    for k in ("high_health_bonus", "low_health_bonus"):
        v = getattr(a, k, None)
        if isinstance(v, dict):
            m *= 1 + v.get("bonus", 0) / 200
    m *= 1 + (getattr(a, "wounded_allies_bonus_pct", 0) or 0) * 1.5 / 100
    return m


def cast_value(a, c):
    return estimate(a, c) * WIDE.get(a.target_type, 1.0)


def class_lines(c):
    """{('dmg', None) | ('heal', wide?): the best class cast}, from the character's own book."""
    best = {}
    for a in c.ability_book.get_all_abilities():
        if a.ability_id.startswith(("personal_", "racial_")) or not getattr(a, "is_learned", True):
            continue
        f = FAMILY.get(a.effect_type)
        if not f:
            continue
        key = ("dmg", None) if f == "dmg" else ("heal", a.target_type in WIDE)
        v = cast_value(a, c)
        if v > best.get(key, (0, ""))[0]:
            best[key] = (v, a.name)
    return best


def line_for(entry, best):
    f = FAMILY.get(entry.get("effect_type"))
    if f == "dmg":
        return best.get(("dmg", None))
    wide = entry.get("target_type") in WIDE
    return best.get(("heal", wide)) or (best.get(("heal", not wide)) and
                                        (best[("heal", not wide)][0] * (3.0 if wide else 1 / 3.0) * 0.6,
                                         best[("heal", not wide)][1] + " (other width)"))


#: what a trait may carry and still be measured whole by its estimate (with condition() for the bonuses). Anything else
#: is a rider worth something the estimate can't see (a share of maximum health, a stun, a resource refund, a damage
#: buff for the party, an execute), so that trait is left as it is rather than lifted on half its value.
PLAIN = {"ability_id", "name", "from", "engine", "description", "stat_mods", "resource_type", "is_instant", "ranks",
         "effect_type", "target_type", "cooldown", "duration", "damage_school", "cast_speed", "trait_scale",
         "cannot_miss", "consecutive_target_bonus", "per_use_bonus", "high_health_bonus", "low_health_bonus",
         "wounded_allies_bonus_pct", "always_crits", "auto_enemy", "auto_lowest_ally", "reach", "repeat_hits",
         "armor_ignore_pct", "max_recipients", "formula_identity", "fixed_cost"}


def measurable(entry):
    return bool(FAMILY.get(entry.get("effect_type")) and len(entry.get("ranks") or []) > 1
                and not entry.get("stat_mods") and set(entry) <= PLAIN)


def value_at(entry, scale, c, level):
    from combat.abilities import _ability_from_data
    e = copy.deepcopy(entry)
    if scale == 1.0:
        e.pop("trait_scale", None)
    else:
        e["trait_scale"] = scale
    a = _ability_from_data(e)
    a.refresh_rank_for_level(level)
    return cast_value(a, c) * condition(a)


def needed_scale(entry, chars, trump):
    """The smallest trait_scale that clears TRUMP at every level, and what it measured before."""
    worst, report = 1.0, []
    for lv, (c, best) in chars.items():
        ref = line_for(entry, best)
        if not ref or not ref[0]:
            continue
        v = value_at(entry, 1.0, c, lv)
        report.append((lv, v, ref[0], ref[1]))
        if v <= 0:
            continue
        lo, hi = 1.0, CAP
        if value_at(entry, 1.0, c, lv) >= trump * ref[0]:
            continue
        for _ in range(18):
            mid = (lo + hi) / 2
            if value_at(entry, mid, c, lv) >= trump * ref[0]:
                hi = mid
            else:
                lo = mid
        worst = max(worst, hi)
    return round(worst, 2), report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    from world.recruit_manager import get_recruit_manager
    with contextlib.redirect_stdout(io.StringIO()):
        rm = get_recruit_manager()
    kits = json.loads(KITS.read_text(encoding="utf-8"))
    sworn = json.loads(SWORN.read_text(encoding="utf-8"))
    changes, checked = [], 0
    for rid, r in rm.recruits.items():
        chars = {}
        for lv in LEVELS:
            with contextlib.redirect_stdout(io.StringIO()):
                c = r.build_character(lv)
                c.level = lv
                c._refresh_ability_ranks()
            chars[lv] = (c, class_lines(c))
        entries = [(e, TRUMP) for e in (kits.get(rid) or {}).get("abilities", [])]
        if isinstance(sworn.get(rid), dict) and isinstance(sworn[rid].get("ability"), dict):
            entries.append((sworn[rid]["ability"], SWORN_TRUMP))
        for e, trump in entries:
            if not measurable(e):
                continue
            checked += 1
            s, rep = needed_scale(e, chars, trump)
            old = e.get("trait_scale", 1.0)
            # gear is rolled, so a measurement wobbles a few percent between runs: only a clear shortfall moves it,
            # and a trait already lifted is never brought back down
            if s > old * 1.05:
                e["trait_scale"] = s
                changes.append((rid, e["name"], old, s, rep))
    for rid, name, old, s, rep in sorted(changes, key=lambda x: -x[3]):
        at = "; ".join(f"{lv}: {int(v)} vs {nm} {int(ref)}" for lv, v, ref, nm in rep)
        print(f"  {s:4.2f}x  {rid:22} {name[:34]:34} ({at})")
    print(f"{checked} damage and healing traits measured, {len(changes)} lifted{' (dry run)' if args.dry_run else ''}")
    sworn_names = {v["ability"]["name"] for v in sworn.values() if isinstance(v, dict) and "ability" in v}
    if not args.dry_run and changes:
        KITS.write_text(json.dumps(kits, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        if any(name in sworn_names for _r, name, *_ in changes):
            # data/npcs/sworn_skills.json is built from tools/wave4/sworn_skills.json (tools/build_sworn_skills.py)
            print("  a Sworn skill needs lifting: put its trait_scale in tools/wave4/sworn_skills.json and rebuild")
    return 0


if __name__ == "__main__":
    sys.exit(main())
