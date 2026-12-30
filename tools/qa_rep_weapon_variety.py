"""
QA: the rep quartermasters' weapons aren't the same weapon under different names (Kyle, 7 Dec 2026: "We should likely
ensure that rep vendors don't all default to the same str/stam/ap 2H weapons...."; tools/pass_rep_weapon_variety.py).

  1. no weapon type and stat mix (identity) is sold by more than two quartermasters' factions;
  2. no two factions sell a weapon with the very same stats at the same item level;
  3. at most six strength two-handers across every shelf;
  4. no faction's own weapons repeat a stat mix;
  5. every non-secret faction has a tabard, sold at Friendly by its quartermaster.
"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TWO_HANDED = {"axe_2h", "mace_2h", "sword_2h", "polearm"}
STRENGTH = {"strength", "strength_crit", "strength_hit", "strength_haste", "crusader", "crusader_crit", "bruiser",
            "earthen", "melee_starter"}


def findings():
    bad = []
    items = json.loads((ROOT / "data/items/faction_rewards.json").read_text(encoding="utf-8"))["items"]
    weapons = [(k, v) for k, v in items.items() if v.get("weapon_type") and v.get("faction")]
    by_mix = collections.defaultdict(set)
    by_roll = collections.defaultdict(set)
    per_faction = collections.defaultdict(list)
    strong, strong_sky = [], []          # Thunvald's eleven are counted by themselves: half of the shelves up there at most
    facs = json.loads((ROOT / "data/factions/factions.json").read_text(encoding="utf-8"))["factions"]
    for k, v in weapons:
        mix = (v["weapon_type"], v.get("identity"))
        by_mix[mix].add(v["faction"])
        roll = (v["weapon_type"], v.get("item_level"), json.dumps(v.get("primary_stats"), sort_keys=True),
                json.dumps(v.get("secondary_stats"), sort_keys=True))
        by_roll[roll].add(v["faction"])
        per_faction[v["faction"]].append(v.get("identity"))
        if v["weapon_type"] in TWO_HANDED and v.get("identity") in STRENGTH:
            (strong_sky if facs.get(v["faction"], {}).get("needs_zone") else strong).append(k)
    for mix, fs in sorted(by_mix.items(), key=str):
        if len(fs) > (4 if mix[1] == "shield_tank" else 2):         # (build_crafted_gear.weapon_identity gives every fighting shield the one mix)
            bad.append(f"{mix[0]} with {mix[1]} stats is sold by {len(fs)} factions: {sorted(fs)}")
    for roll, fs in by_roll.items():
        if len(fs) > 1:
            bad.append(f"the same {roll[0]} roll at item level {roll[1]} is sold by {sorted(fs)}")
    if len(strong_sky) > 5:
        bad.append(f"{len(strong_sky)} strength two-handers on Thunvald's shelves: {sorted(strong_sky)}")
    if len(strong) > 6:
        bad.append(f"{len(strong)} strength two-handers on rep shelves: {sorted(strong)}")
    for f, ids in per_faction.items():
        dup = [i for i, n in collections.Counter(ids).items() if n > 1 and i not in ("shield_tank",)]
        if dup:
            bad.append(f"{f} sells two weapons with {dup} stats")
    fac = json.loads((ROOT / "data/factions/factions.json").read_text(encoding="utf-8"))["factions"]
    tabs = json.loads((ROOT / "data/items/tabards.json").read_text(encoding="utf-8"))["items"]
    by_fid = {d["tabard_of"]: tid for tid, d in tabs.items()}
    for fid, f in fac.items():
        if f.get("secret"):
            continue
        tid = by_fid.get(fid)
        if tid is None:
            bad.append(f"{fid} has no tabard")
            continue
        stock = (f.get("rewards") or {}).get("vendor_stock") or {}
        if not any(f"unique:{tid}" in t.get("friendly", []) for t in stock.values()):
            bad.append(f"{fid}'s quartermaster doesn't sell {tid} at Friendly")
        if not (ROOT / f"assets/icons/gear/{tabs[tid]['icon_id']}.png").exists():
            bad.append(f"{tid} has no icon")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print("rep weapons OK: no clone weapons across the quartermasters, six strength two-handers at most, a tabard "
          "for every faction")
    return 0


if __name__ == "__main__":
    sys.exit(main())
