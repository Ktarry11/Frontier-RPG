#!/usr/bin/env python3
"""Write the Unmapped's twenty originals (world/unmapped/originals.py) into data/creatures: each one a level-60 boss
that only the Unmapped spawns (quest_only), flagged unmapped_original so world/unmapped/bosses.py knows it, with its kit.
Also the Lantern Shepherd's Lost Light. Safe to run again: it replaces its own entries.

    PYTHONPATH=. python3 tools/build_unmapped_originals.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from world.unmapped import originals as O  # noqa: E402


def main():
    cp = ROOT / "data/creatures/creatures.json"
    kp = ROOT / "data/creatures/ability_kits.json"
    cd = json.loads(cp.read_text(encoding="utf-8"))
    kd = json.loads(kp.read_text(encoding="utf-8"))
    for name, _sprite, template, _blurb, kit in O.ORIGINALS:
        kid = O.kit_id(name)
        cd["creatures"][name] = {"template": template, "level_range": [O.LEVEL, O.LEVEL], "is_boss": True,
                                 "boss_multiplier": O.MULTIPLIER, "ability_kit": kid, "quest_only": True,
                                 "unmapped_original": True}
        kd["kits"][kid] = kit
    name, _sprite, template, _blurb, kit = O.LOST_LIGHT
    kid = O.kit_id(name)
    cd["creatures"][name] = {"template": template, "level_range": [O.LEVEL, O.LEVEL], "is_boss": False,
                             "ability_kit": kid, "quest_only": True}
    kd["kits"][kid] = kit
    cp.write_text(json.dumps(cd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    kp.write_text(json.dumps(kd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(O.ORIGINALS)} originals and the Lost Light written")


if __name__ == "__main__":
    main()
