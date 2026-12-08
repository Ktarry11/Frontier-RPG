#!/usr/bin/env python3
"""Every authored weapon gets its own speed inside its type's band (Kyle, 8 Dec 2026: "Yes do that next bro. Since i
know we want variety"). Idempotent.

    PYTHONPATH=. python3 tools/pass_weapon_speeds.py [--check]

Until now an authored weapon either had no speed or its type's one (every greataxe 3.6). Weapon speed is real now
(combat/weapon_damage.py), so a weapon's speed is a choice: this gives each one a speed in its type's band
(combat/weapon_damage.SPEED_BANDS), seeded on its name so it never moves. A speed somebody chose by hand (anything
that isn't 0 or the type's old flat speed) is left alone. Kyle's hidden content (tools/curve_pass.PROTECTED) is never
touched. Damage numbers don't change: a weapon's stored range is its roll at the reference speed, and combat and the
item card scale it by the weapon's speed.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

PROTECTED = {"secret_uniques.json", "azshara.json"}


def files():
    out = sorted((ROOT / "data/quests").glob("*.json")) + sorted((ROOT / "data/loot").glob("*.json"))
    out += [p for p in sorted((ROOT / "data").glob("*/recipes.json"))]
    out += [ROOT / "data/items" / n for n in ("faction_rewards.json", "heroic_rewards.json", "mulgore_rewards.json",
                                              "unnamed_rewards.json", "spec_gear.json", "gear_sets.json")]
    return [p for p in out if p.exists() and p.name not in PROTECTED]


def fmt_of(text, doc):
    for ea in (False, True):
        for ind in (2, 4, 1):
            s = json.dumps(doc, indent=ind, ensure_ascii=ea)
            if s + "\n" == text:
                return ind, ea, "\n"
            if s == text:
                return ind, ea, ""
    return 2, False, "\n"


def main():
    from combat.weapon_damage import SPEED_BANDS, banded_speed, _base_speeds
    base = _base_speeds()
    changed, seen, written = 0, 0, 0

    def walk(o):
        nonlocal changed, seen
        if isinstance(o, dict):
            wt = o.get("weapon_type")
            if wt in SPEED_BANDS and (o.get("weapon_damage_max") or 0) > 0 and o.get("name"):
                seen += 1
                cur = float(o.get("attack_speed") or 0)
                want = banded_speed(wt, o["name"])
                if not cur or abs(cur - float(base.get(wt, 0) or 0)) < 1e-9:
                    if cur != want:
                        o["attack_speed"] = want
                        changed += 1
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for p in files():
        text = p.read_text(encoding="utf-8")
        doc = json.loads(text)
        before = changed
        walk(doc)
        if changed != before and "--check" not in sys.argv:
            ind, ea, tail = fmt_of(text, doc)
            p.write_text(json.dumps(doc, indent=ind, ensure_ascii=ea) + tail, encoding="utf-8")
            written += 1
    print(f"weapon speeds: {seen} authored weapons, {changed} given their own speed, {written} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
