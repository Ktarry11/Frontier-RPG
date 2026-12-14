#!/usr/bin/env python3
"""Keep CoA classes' talent % boosts in line with classic (Kyle, 28 Nov 2026: "flesh out talents, keep % boosts in line
with classic").

    python3 tools/talent_classic_caps.py            # report every CoA talent over the classic cap
    python3 tools/talent_classic_caps.py --write    # scale them down to it

THE CAP, per effect key: the largest TOTAL (value x max points) any classic class's talent gives for that key
(Druid, Hunter, Mage, Paladin, Priest, Rogue, Shaman, Warlock, Warrior). A CoA talent whose total runs over it has its
per-point value scaled so its total equals the cap; its description's numbers are left for tools/qa_talent_text to
flag. Measured 28 Nov 2026: CoA medians ran up to 3.5x classic (Spirit %, spell damage, DoT damage, ability cost).
Keys no classic talent uses are left alone (they're CoA-only mechanics). Unlock and boolean effects are never touched.
"""
import argparse, glob, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLASSIC = {"druid", "hunter", "mage", "paladin", "priest", "rogue", "shaman", "warlock", "warrior"}


def cls_of(tree_id):
    for c in ("knight_of_xoroth", "sun_cleric", "witch_doctor", "witch_hunter"):
        if tree_id.startswith(c):
            return c
    return tree_id.split("_")[0]


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def caps():
    out = {}
    for f in glob.glob(str(ROOT / "data/talents/*.json")):
        t = json.loads(Path(f).read_text(encoding="utf-8"))
        if cls_of(t["tree_id"]) not in CLASSIC:
            continue
        for n in t["nodes"]:
            mp = n.get("max_points", 1) or 1
            for k, v in (n.get("effects") or {}).items():
                if num(v) and v:
                    out[k] = max(out.get(k, 0.0), abs(v) * mp)
    return out


def _shown(v):
    """How a value reads in text: fractions as percents (0.05 -> 5), points as themselves."""
    x = abs(v) * 100 if abs(v) < 1 else abs(v)
    return f"{x:.1f}".rstrip("0").rstrip(".")


def clean_down(per):
    """A per-rank value rounded DOWN to a whole unit (Kyle: "Talent percentages must be clean numbers", the rule
    tools/clean_talent_numbers.py enforces): a whole percent for a fraction, a whole point otherwise, never less than
    one unit. Rounding down keeps the total at or under the classic cap; rounding up put 28 talents back over it."""
    import math
    if per < 1:
        return max(1, math.floor(per * 100 + 1e-9)) / 100
    return float(max(1, math.floor(per + 1e-9)))


def retext(desc, old, new, mp):
    """Swap the old numbers in a description for the capped ones: per point and total ("by 7%", "21%")."""
    import re
    for o, n_ in ((old * mp, new * mp), (old, new)):
        desc = re.sub(r"(?<![\d.])" + re.escape(_shown(o)) + r"(?=%)", _shown(n_), desc)
    return desc


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--write", action="store_true"); a = ap.parse_args()
    cap = caps()
    n_over = 0
    for f in sorted(glob.glob(str(ROOT / "data/talents/*.json"))):
        p = Path(f); t = json.loads(p.read_text(encoding="utf-8"))
        if cls_of(t["tree_id"]) in CLASSIC:
            continue
        changed = False
        for n in t["nodes"]:
            mp = n.get("max_points", 1) or 1
            for k, v in list((n.get("effects") or {}).items()):
                if not num(v) or not v or k not in cap:
                    continue
                total = abs(v) * mp
                if total > cap[k] * 1.001:
                    n_over += 1
                    new = clean_down(cap[k] / mp) * (1 if v > 0 else -1)
                    print(f"  {t['tree_id']:<30} {n['name']:<28} {k:<28} {v} x{mp} = {total:g} > classic {cap[k]:g} -> {new}")
                    if a.write:
                        n["description"] = retext(n.get("description", ""), v, new, mp)
                        n["effects"][k] = new
                        n.setdefault("_classic_cap", f"28 Nov 2026: {k} {v} per point capped to the classic maximum total "
                                                     f"{cap[k]:g} (tools/talent_classic_caps.py)")
                        changed = True
        if changed:
            p.write_text(json.dumps(t, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{n_over} CoA talent effect(s) over the classic cap" + (" - capped" if a.write else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
