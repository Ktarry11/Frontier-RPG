#!/usr/bin/env python3
"""Propose (and with --write, apply) the `specs` of every ability of a class, by the rules settled 27 Nov 2026
(Kyle, claude/coa_spec_split.md):

  1. A spell one of OUR spec trees teaches (a talent node's unlock_ability) belongs to that spec - a spec-locked
     spell must follow the tree that teaches it, or nobody can learn it.
  2. Else a spell that sits in exactly the spec tab(s) of the live CoA client, and not in its Class tab, belongs to
     those specs (old tab keys are mapped to our trees by the Tab=spec argument).
  3. Else it is the class's: every spec keeps it (Kyle: keep our extras; the Class tab and post-February spells the
     frozen tree file doesn't know default here, unless the class's note says otherwise).

    python3 tools/coa_spec_assign.py Reaper reaper "Domination=reaper_domination,Reaping=reaper_harvest,Soul=reaper_soul" [--write]

Never touches an ability whose data already names `specs` set by hand (a `_spec_source` mentioning Kyle), and prints
every decision so it can be read before writing.
"""
import argparse, glob, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
norm = lambda s: re.sub(r"[^a-z]", "", str(s).lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("coa_class"); ap.add_argument("slug"); ap.add_argument("tabs")
    ap.add_argument("--data", default="/home/claude/bharph/coa-preservation-data")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    data = Path(a.data)
    # a tab can feed two specs: "Blood=bloodmage_sanguine+bloodmage_fleshweaver" (a 4th spec grew out of it)
    tabmap = {k: v.split("+") for k, v in (x.split("=") for x in a.tabs.split(","))}
    all_specs = {s for v in tabmap.values() for s in v}
    nodes = json.loads((data / "client-content/CharacterAdvancementData.json").read_text(encoding="utf-8"))
    tt = {}
    with open(data / "spell-tooltips/all-spell-tooltips-merged.ndjson", encoding="utf-8") as f:
        for line in f:
            o = json.loads(line); tt[o["id"]] = o.get("name")

    def names(r):
        out = {norm(r.get("Name"))}
        for s in r.get("Spells") or []:
            if tt.get(s):
                out.add(norm(tt[s])); break
        return out

    in_tab = {}
    for r in nodes:
        if r.get("Class") == a.coa_class:
            for n in names(r):
                in_tab.setdefault(n, set()).add(r["Tab"])
    taught = {}
    for f in glob.glob(str(ROOT / f"data/talents/{a.slug}_*.json")):
        t = json.loads(Path(f).read_text(encoding="utf-8"))
        for n in t["nodes"]:
            u = n.get("effects", {}).get("unlock_ability")
            for x in ([u] if isinstance(u, str) else (u or [])):
                taught.setdefault(x, set()).add(t["tree_id"])
    p = ROOT / f"data/abilities/{a.slug}.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    for ab in doc["abilities"]:
        if "Kyle" in str(ab.get("_spec_source", "")):
            print(f"  keep  {ab['name']:<28} {ab.get('specs')}  (set by hand)")
            continue
        aid, n = ab["ability_id"], norm(ab["name"])
        if aid in taught:
            specs, why = sorted(taught[aid]), "taught by our tree"
        else:
            tabs = in_tab.get(n, set())
            spec_tabs = sorted({s for t in tabs if t in tabmap for s in tabmap[t]})
            if spec_tabs and "Class" not in tabs:
                specs, why = spec_tabs, "CoA spec tab"
            else:
                specs, why = None, ("CoA Class tab" if "Class" in tabs else "not in the CoA tree: class")
        if specs and set(specs) >= all_specs:
            specs, why = None, why + " (every spec: class)"
        print(f"  {'SPEC ' if specs else 'class'} {ab['name']:<28} {specs or ''}  - {why}")
        if a.write:
            if specs:
                ab["specs"] = specs
                ab["_spec_source"] = ("28 Nov 2026, tools/coa_spec_assign.py: " + why + ", from the live CoA client "
                                      "(github.com/Bharph/coa-preservation-data).")
            else:
                ab.pop("specs", None)
    if a.write:
        p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {p.relative_to(ROOT)}")


if __name__ == "__main__":
    sys.exit(main())
