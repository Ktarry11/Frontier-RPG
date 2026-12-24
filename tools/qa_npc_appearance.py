#!/usr/bin/env python3
"""Every NPC's appearance_variant must have art on disk.

    PYTHONPATH=. python3 tools/qa_npc_appearance.py

An appearance variant is an ART DIRECTORY, not a free integer: assets/npcs/<race>/<race>_<n>/.
Point one at a number the sheet does not reach and nothing crashes - the NPC simply renders as
whatever the loader falls back to, forever, and it never appears in a diff or a test.

Three Glittervein and Abyssal NPCs shipped at 25 and 26 when the goblin sheet stops at 24. Finding
those found thirty-seven more across the game, written long before this pass, which is the real
reason this tool exists: the failure is silent, so it accumulates.

VARIANT 0 IS NOT A GAP. Twenty-five NPCs use it - Thrall, Gazlowe, most trainers - and it is the
loader's documented default rather than a missing directory.
"""
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))


def main():
    """What each of them will actually wear (world/faces.py): on disk, theirs to wear, and shared out."""
    import collections
    from world import faces, race_registry as R
    from world.zone_keys import zone_key
    bad, seen, n, swapped = [], collections.defaultdict(collections.Counter), 0, 0
    for path, key, idk in (("data/npcs/vendors.json", "vendors", "vendor_id"), ("data/npcs/ambient_npcs.json", "npcs", "npc_id")):
        for r in json.loads((ROOT / path).read_text(encoding="utf-8"))[key]:
            race, gender = R.race_key(r.get("race") or R.get_zone_default_race(r.get("zone"))), r.get("gender", "male")
            if r.get("prop") or r.get("invisible"):
                continue
            n += 1
            look = faces.look_of(r[idk], r.get("appearance_variant", 0) or 0)
            swapped += look != (r.get("appearance_variant", 0) or 0)
            fits = faces.looks(race, gender)
            base = R.sprite_base_path(race, gender, look)
            if look not in fits:
                bad.append(f"{r.get('name')} ({r.get('zone')}): look {look} isn't a {race} {gender}'s")
            if not base or not (ROOT / base / "down.png").exists():
                bad.append(f"{r.get('name')} ({r.get('zone')}): no picture at {base}")
            if not r.get("trains_class"):
                seen[(zone_key(str(r.get("zone", ""))), race, gender)][look] += 1
    for (zone, race, gender), c in seen.items():
        fits = faces.looks(race, gender)
        look, most = c.most_common(1)[0]
        if most > faces.PAIR and min(c[i] for i in fits) < most - 1:
            bad.append(f"{zone}: {most} {race} {gender}s wear look {look} while others go spare")
    for b in bad[:40]:
        print("  -", b)
    print(f"{n} people, {swapped} given a look that fits; " + (f"FAILED ({len(bad)})" if bad else "looks OK"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
