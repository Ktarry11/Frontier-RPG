#!/usr/bin/env python3
"""A talent spell's first rank starts where its talent can first be taken.   (idempotent)

    python3 tools/align_talent_spell_ranks.py            # show
    python3 tools/align_talent_spell_ranks.py --write

Kyle, 28 Nov 2026: "confirm we are ensuring classes have proper spell ranks for heals / attacks / buffs for that
sense of growth", then "Move stormstrike to a lvl 20 talent enhancement unlock."

WHAT WAS WRONG. A talent-granted spell is known the moment its talent has a point (combat/abilities.py,
refresh_rank_for_level), at rank 1's full size, and nothing scales a rank down for a caster below its level. So
a node that opens at level 19 teaching a spell whose rank 1 is authored at 42 handed a level 19 character a level
42 spell: a level 10 Hellfire knight swung Flamewrath at 2.5x what its level should give. 422 nodes opened more
than four levels before their spell's first rank.

THE RULE. A tree tier opens at (tier requirement + 4): points start at level 5, one a level. Where a spell's
first rank comes later than the earliest node that teaches it, ranks are added from that level up, every 8
levels, ending before the old first rank. Each is on the authored line (combat values grow 3.636% a level):
value = rank 1 x line(level) / line(rank 1 level). Mana costs scale the same way; built resources (rage, energy,
felfury...) keep rank 1's flat cost, as their attacks do. heal_value and absorb scale like the value. Nothing at
or above the old rank 1 changes, so a spell at max level is exactly what it was.
"""
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STEP = 8
SLACK = 4          # a first rank this close to the node's level is fine
line = lambda lv: 1 + 0.03636 * (lv - 1)  # noqa: E731
#: effect types whose rank value is a size (damage, healing, a buff's stats); forms and utility are left alone
SIZED = ("damage", "spell_damage", "dot", "spell_dot", "heal", "hot", "buff", "debuff", "damage_and_heal",
         "damage_and_restore_mana")
SKIP_FILES = ("asher_unique.json", "_universal.json")


def main():
    write = "--write" in sys.argv
    opens = {}
    for p in sorted(glob.glob(str(ROOT / "data/talents/*.json"))):
        t = json.load(open(p, encoding="utf-8"))
        req = {int(k): v for k, v in (t.get("tier_requirements") or {}).items()}
        for n in t["nodes"]:
            aid = (n.get("effects") or {}).get("unlock_ability")
            if aid:
                lv = max(5, req.get(n.get("tier", 0), 5 * n.get("tier", 0)) + 4)
                opens[aid] = min(opens.get(aid, 99), lv)
    changed = 0
    for p in sorted(glob.glob(str(ROOT / "data/abilities/*.json"))):
        if p.endswith(SKIP_FILES):
            continue
        d = json.load(open(p, encoding="utf-8"))
        dirty = False
        for a in d["abilities"]:
            lv0 = opens.get(a["ability_id"])
            ranks = a.get("ranks") or []
            if lv0 is None or not ranks or a.get("effect_type") not in SIZED:
                continue
            first = ranks[0]
            lv1 = first.get("level_req") or 1
            if lv1 <= lv0 + SLACK:
                continue
            mana = a.get("resource_type") == "mana"
            new = []
            lv = lv0
            while lv <= lv1 - SLACK:
                f = line(lv) / line(lv1)
                r = dict(first, level_req=lv)
                if first.get("effect_value"):
                    r["effect_value"] = max(1, int(round(first["effect_value"] * f)))
                if mana and first.get("cost"):
                    r["cost"] = max(1, int(round(first["cost"] * f)))
                for k in ("heal_value", "absorb"):
                    if first.get(k):
                        r[k] = max(1, int(round(first[k] * f)))
                new.append(r)
                lv += STEP
            if not new:
                continue
            a["ranks"] = new + ranks
            for i, r in enumerate(a["ranks"]):
                r["rank"] = i + 1
            if isinstance(a.get("_tuning"), str):
                a["_tuning"] = [a["_tuning"]]
            a.setdefault("_tuning", []).append(
                f"28 Nov 2026: its talent opens at level {lv0} but rank 1 was {lv1}; ranks added from {lv0} on the "
                f"authored line so it arrives sized for the level it is taken at (tools/align_talent_spell_ranks.py)")
            changed += 1
            dirty = True
            print(f"  {a['ability_id']:<44} talent at {lv0:>2}, rank 1 was {lv1:>2}: +{len(new)} rank(s)")
        if dirty and write:
            open(p, "w", encoding="utf-8").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    print(f"{changed} talent spell(s) {'re-ranked' if write else 'would be re-ranked'}")


if __name__ == "__main__":
    main()
