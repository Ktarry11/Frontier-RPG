#!/usr/bin/env python3
"""Make a class's spells talent unlocks wherever CoA's own spec tree has them as talents (Kyle, 27-28 Nov 2026:
"a lot of these things you're seeing are talents. Are you making them talent unlocks?", "We need to ensure talent
unlocks for skills").

    python3 tools/coa_talent_unlocks.py Stormbringer stormbringer "Gifts=stormbringer_maelstrom,Lightning=stormbringer_lightning,Wind=stormbringer_wind" [--write]

A spell of ours is made a talent when the live CoA client has a node of Type "Talent" for it (matched by the node's
old name or its spell's live tooltip name) in a SPEC tab. It gets `requires_talent`, and a one-point active node
(effects.unlock_ability) in the spec tree the CoA talent sits in - or, if the spell is already locked to specs, the
first of those that CoA's tab maps to. The node goes in the tier its learning level reaches (TIER_BY_LEVEL), beside
the nearest node of the tier above, which it connects to. Left alone: a spell already taught by one of our trees,
basic attacks and forms, a spell learned before level 10 (a starter kit needs something to cast), and a spell one of
its specs gets FREE in CoA (an Ability record with no AECost in that spec's tab - Electrocute is free for Maelstrom and
a talent for Lightning; one ability can't be both here, so it stays learned).
"""
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
norm = lambda s: re.sub(r"[^a-z]", "", str(s).lower())
STARTER_LEVEL = 10
TIER_BY_LEVEL = [(15, 1), (25, 2), (35, 3), (45, 4), (52, 5), (99, 6)]


def tier_for(level):
    return next(t for lv, t in TIER_BY_LEVEL if level <= lv)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("coa_class"); ap.add_argument("slug"); ap.add_argument("tabs")
    ap.add_argument("--data", default="/home/claude/bharph/coa-preservation-data")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    data = Path(a.data)
    tabmap = {k: v.split("+") for k, v in (x.split("=") for x in a.tabs.split(","))}
    nodes = json.loads((data / "client-content/CharacterAdvancementData.json").read_text(encoding="utf-8"))
    tt = {}
    with open(data / "spell-tooltips/all-spell-tooltips-merged.ndjson", encoding="utf-8") as f:
        for line in f:
            o = json.loads(line); tt[o["id"]] = o.get("name")
    talent_tabs, free_tabs = {}, {}
    for r in nodes:
        # a spec gets a spell FREE when its tab lists it as an Ability with no ability-point cost (Stormbringer's
        # Electrocute in Maelstrom); the same spell as an AECost-3 Ability plus a Talent node is a talent pick there
        if r.get("Class") == a.coa_class and r.get("Type") == "Ability" and not r.get("AECost") \
                and r.get("Tab") in tabmap:
            for k in {norm(r.get("Name"))} | {norm(tt[s]) for s in (r.get("Spells") or []) if tt.get(s)}:
                free_tabs.setdefault(k, set()).add(r["Tab"])
        if r.get("Class") != a.coa_class or r.get("Type") != "Talent" or r.get("Tab") not in tabmap:
            continue
        keys = {norm(r.get("Name"))} | {norm(tt[s]) for s in (r.get("Spells") or []) if tt.get(s)}
        for k in keys:
            talent_tabs.setdefault(k, set()).add(r["Tab"])
    trees = {}
    for f in sorted((ROOT / "data/talents").glob(f"{a.slug}_*.json")):
        t = json.loads(f.read_text(encoding="utf-8")); trees[t["tree_id"]] = (f, t)
    taught = {u for _f, t in trees.values() for n in t["nodes"]
              for u in ([n.get("effects", {}).get("unlock_ability")] if isinstance(n.get("effects", {}).get("unlock_ability"), str)
                        else (n.get("effects", {}).get("unlock_ability") or []))}
    ap_ = ROOT / f"data/abilities/{a.slug}.json"
    doc = json.loads(ap_.read_text(encoding="utf-8"))
    changed = []
    for ab in doc["abilities"]:
        aid = ab["ability_id"]
        if aid in taught or ab.get("requires_talent") or ab.get("effect_type") == "shapeshift" \
                or norm(ab["name"]) == "attack":
            continue
        tabs = talent_tabs.get(norm(ab["name"]))
        if not tabs:
            continue
        if ab["ranks"][0].get("level_req", 1) < STARTER_LEVEL:
            continue        # a starter spell stays learned: nothing to cast before talents otherwise
        free_specs = {s for t in free_tabs.get(norm(ab["name"]), set()) for s in tabmap[t]}
        if free_specs & set(ab.get("specs") or free_specs):
            continue        # one of its specs gets it free; our engine can't make it a talent for only the other
        talent_specs = [s for t in sorted(tabs) for s in tabmap[t] if s in trees]
        if ab.get("specs"):
            # a spell shared by several specs is a talent in EVERY one of their trees, or it stays learned
            need = [s for s in ab["specs"] if s in trees]
            if not need or not set(need) <= set(talent_specs):
                continue
            tree_ids = need
        else:
            tree_ids = talent_specs[:1]
        if not tree_ids:
            continue
        lv = ab["ranks"][0].get("level_req", 1)
        tier = tier_for(lv)
        changed.append((ab["name"], ",".join(tree_ids), tier, lv))
        if not a.write:
            continue
        for tree_id in tree_ids:
            f, t = trees[tree_id]
            used = {(n["hex_x"], n["hex_y"]) for n in t["nodes"]}
            row = [n for n in t["nodes"] if n["tier"] == tier]
            y = row[0]["hex_y"] if row else max(n["hex_y"] for n in t["nodes"]) + 1
            xs = sorted(n["hex_x"] for n in row) or [0]
            x = next(c for c in [xs[-1] + 2, xs[0] - 2, xs[-1] + 1, xs[0] - 1, xs[-1] + 3, xs[0] - 3, xs[-1] + 4, xs[0] - 4]
                     if (c, y) not in used)
            above = [n for n in t["nodes"] if n["tier"] == tier - 1] or [n for n in t["nodes"] if n["tier"] < tier] \
                or t["nodes"]
            parent = min(above, key=lambda n: abs(n["hex_x"] - x))
            desc = str(ab.get("description", "")).rstrip(".")
            t["nodes"].append({
                "talent_id": f"{tree_id}_{aid.split('_', 1)[1]}_unlock", "name": ab["name"],
                "description": f"Learn {ab['name']}: {desc[:1].lower() + desc[1:]}." if desc else f"Learn {ab['name']}.",
                "node_type": "active", "tier": tier, "max_points": 1, "cost_per_point": 1, "hex_x": x, "hex_y": y,
                "effects": {"unlock_ability": aid}, "connected_to": [parent["talent_id"]],
                "_source": "28 Nov 2026, tools/coa_talent_unlocks.py: a Talent node in the CoA client's spec tree "
                           "(github.com/Bharph/coa-preservation-data), so a talent unlock here."})
        ab["requires_talent"] = True
        if not ab.get("specs"):
            ab["specs"] = list(tree_ids)
            ab["_spec_source"] = "28 Nov 2026: follows the spec tree that teaches it (tools/coa_talent_unlocks.py)."
    for name, tree_id, tier, lv in changed:
        print(f"  talent: {name:<28} -> {tree_id} tier {tier} (learned at {lv})")
    if a.write and changed:
        ap_.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        for f, t in trees.values():
            f.write_text(json.dumps(t, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("written")


if __name__ == "__main__":
    sys.exit(main())
