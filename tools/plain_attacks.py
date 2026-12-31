#!/usr/bin/env python3
"""Keeps the creatures' attacks on their plainer names (31 Dec 2026, docs/naming_standard.md). The zone builders still have the first names in
their data, so this goes over data/creatures/ability_kits.json after any of them has run (tools/finish_zones.sh does it).

    PYTHONPATH=. python3 tools/plain_attacks.py
"""
import json
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITS = ROOT / "data/creatures/ability_kits.json"
#: what fights in combat/encounters and the Unmapped look for by name
KEEP = {"The Weight of a Thousand Years", "Nothing Left to Lose", "Arise, My Champion", "Two Hearts Racing", "Every Door at Once", "All Three Hungry", "Every Neck at Once"}
SPARE = {"damage": ("Hard Hit", "Backhand", "Shove", "Clobber", "Haymaker"), "dot": ("Lasting Wound", "Deep Cut", "Slow Bleed"), "debuff": ("Rattle", "Off Balance", "Low Blow"),
         "buff": ("Stubborn Streak", "Fresh Temper", "Rally"), "heal": ("Breather", "Pull Together"), "summon": ("Call for Help",)}


def main():
    names = json.loads((ROOT / "data/creatures/renamed.json").read_text(encoding="utf-8"))["abilities"]
    raw = KITS.read_text(encoding="utf-8")
    d, n = json.loads(raw), 0
    for kit in d["kits"].values():
        had = {a["name"] for a in kit}
        used = {a["name"] for a in kit if a["name"] not in names or a["name"] in KEEP}
        for a in kit:
            was = a["name"]
            if was not in names or was in KEEP:
                continue
            new = names[was]
            if new in used and len(had) == len(kit):
                school = a.get("school") or "physical"
                pool = tuple(school.capitalize() + x for x in (" Surge", " Flare", " Wave")) if school != "physical" and a["kind"] in ("damage", "dot") else SPARE[a["kind"]]
                at = zlib.crc32(was.encode())
                new = next((p for i in range(len(pool)) for p in [pool[(at + i) % len(pool)]] if p not in used), new)
            a["name"] = new
            used.add(new)
            n += 1
    if n:
        KITS.write_text(json.dumps(d, indent=2, ensure_ascii="\\u" in raw) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    print(f"plain attacks: {n} put right")
    return 0


if __name__ == "__main__":
    sys.exit(main())
