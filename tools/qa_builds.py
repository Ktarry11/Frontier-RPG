#!/usr/bin/env python3
"""Every build of every class (world/builds.py) is in everything that's made for each of them.

    PYTHONPATH=. python3 tools/qa_builds.py [-v]        -v prints the whole list

  - each talent tree is in the list, and each second build's own job is one that its tree's gear allows for (world/spec_gear_needs)
  - each class's T0 and T1 set has a version for every second build
  - each class weapon that's been made has a form for every build (world/class_weapons.py), and no form that's for nobody
"""
import json
import sys
from pathlib import Path


def main():
    from world.builds import EXTRA, builds, of_class
    from world.class_weapons import everything
    from world.spec_gear_needs import SPEC_GEAR
    every, bad = builds(), []
    trees = {p.stem for p in Path("data/talents").glob("*.json")}
    bad += [f"{t} is a talent tree, and it isn't in the list" for t in sorted(trees - set(every))]
    for k, d in EXTRA.items():
        if d["role"].split("_")[-1] not in SPEC_GEAR[d["spec"]][2]:
            bad.append(f"{k}: {d['spec']} doesn't gear for a {d['role']} (world/spec_gear_needs.py)")
    sets = json.loads(Path("data/items/gear_sets.json").read_text(encoding="utf-8"))["sets"]
    for s in sets.values():
        labels = " / ".join(v["label"] for v in s["variants"].values())
        bad += [f"{s['name']} ({s['tier']}): no version for the {d['label']}" for k, d in of_class(s["class"]).items() if k in EXTRA and d["label"] not in labels]
    left = []
    for cls in sorted({d["class"] for d in every.values()}):
        row = everything().get(cls.lower().replace(" ", "_"))
        if row is None:
            left.append(cls)
            continue
        want, have = {d["label"] for d in of_class(cls).values()}, [f["label"] for f in row["forms"]]
        bad += [f"{row['title']}: nothing for {w}" for w in sorted(want - set(have))] + [f"{row['title']}: {h} isn't a build of the {cls}" for h in have if h not in want]
    if "-v" in sys.argv:
        for cls in sorted({d["class"] for d in every.values()}):
            print(f"{cls:17}", ", ".join(f"{d['label']} ({d['role']})" for d in of_class(cls).values()))
    for b in bad:
        print("FAIL", b)
    print(f"builds: {len(every)} across {len({d['class'] for d in every.values()})} classes; class weapons for {32 - len(left)} so far{', ' + str(len(bad)) + ' wrong' if bad else ', OK'}")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
