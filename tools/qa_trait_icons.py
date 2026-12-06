#!/usr/bin/env python3
"""Every character trait (personal kit ability) has an icon.

    PYTHONPATH=. python3 tools/qa_trait_icons.py

Kyle, 29 Nov 2026: "bro none of the new characters have character trait icons??" Twelve recruits from the last two
recruit batches shipped their kits without art (36 traits, sheet T5 in docs/archive/trait_icons_t5_prompts.md). A trait's icon
is assets/icons/abilities/<ability_id>.png. A recruit added later with no art fails here instead of shipping as a blue
square, and the output names the recruits so the next icon sheet is easy to write.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)


def main():
    kits = json.load(open("data/npcs/personal_kits.json", encoding="utf-8"))
    total, missing = 0, {}
    for key, kit in kits.items():
        if key.startswith("_") or not isinstance(kit, dict):
            continue
        for ab in kit.get("abilities", []):
            total += 1
            if not os.path.exists(f"assets/icons/abilities/{ab['ability_id']}.png"):
                missing.setdefault(kit.get("name", key), []).append(ab["name"])
    if os.path.exists("assets/icons/abilities/no_such_trait_icon.png"):
        missing["(control)"] = ["negative control resolved; this check cannot fail"]
    n = sum(len(v) for v in missing.values())
    print(f"{total} traits, {n} without an icon")
    for who, names in missing.items():
        print(f"  - {who}: {', '.join(names)}")
    if missing:
        return 1
    print("every trait has an icon")
    return 0


if __name__ == "__main__":
    sys.exit(main())
