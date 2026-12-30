"""Every spec can fill every slot out of a tier's raids. Kyle, 29 Dec 2026, about a guild that broke up over the only caster staff in three weeks: "This is why the entire
development of frontier I always pushed for EACH class AND spec to get gear representation!"

    PYTHONPATH=. python3 tools/qa_raid_loot_for_everybody.py [-v]

Head, shoulders, chest, hands, legs and feet are the class sets' (data/items/gear_sets.json). Everything else has to come off a boss or the raid's trash: neck, back, wrist, waist,
two rings, two trinkets and something to hold, in the armor that the class wears and with the stats that the spec wants (world/spec_gear_needs, ui/gear_fit).
A new tier goes in TIERS.
"""
import collections
import glob
import json
import sys

from entities.proficiency import ARMOR_LADDER, _load_class_armor_map, _load_class_weapon_map
from ui.gear_fit import HEAL_STATS, TANK_STATS, USES, spec_weapons
from world.spec_gear_needs import SPEC_GEAR

TIERS = {"T1": ("raid_gallery_zero", "raid_sunless_call", "raid_underforge", "raid_fallen_bluff"),
         "T2": ("raid_himmelhval", "raid_three_nights", "raid_longfall", "t2_hunts", "raid_eighteen_thrones")}
SET = ("head", "shoulder", "chest", "hands", "legs", "feet")
NEED = {"neck": 1, "back": 1, "wrist": 1, "waist": 1, "ring": 2, "trinket": 2, "main_hand": 2}


def epics(files):
    found = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get("slot") and o.get("name") and o.get("item_level"):
                found[o["name"]] = o
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in files:
        walk(json.load(open(f"data/loot/{f}_loot.json", encoding="utf-8")))
    return list(found.values())


def suits(item, spec, armor, weapons):
    _a, wants, role, _w = SPEC_GEAR[spec]
    tmpl, has, w, a = item.get("stat_template"), set(item.get("primary_stats") or {}) | set(item.get("secondary_stats") or {}), item.get("weapon_type"), item.get("armor_type")
    uses = USES.get(wants, set()) | ({"int", "spi"} if "heal" in role else set())
    if tmpl and not USES.get(tmpl, {"?"}) <= uses:
        return False
    if has & TANK_STATS and "tank" not in role or has & (HEAL_STATS - {"mp5"}) and "heal" not in role and wants != "spi_healer":
        return False
    if w == "shield":
        return spec_weapons(spec)[0].get("off_hand") == "shield"
    return not (w and w not in weapons) and not (a in ARMOR_LADDER and item["slot"] != "back" and a != armor)


def main():
    armors, weapons = _load_class_armor_map(), _load_class_weapon_map()
    classes = sorted(armors, key=len, reverse=True)
    sets = json.load(open("data/items/gear_sets.json", encoding="utf-8"))["sets"].values()
    bad = []
    for tier, files in TIERS.items():
        loot = epics(files)
        dressed = {s["class"] for s in sets if s.get("tier") == tier and set(SET) <= set(s["slots"])}
        counts = {}
        for spec in SPEC_GEAR:
            c = next(k for k in classes if spec.startswith(k.lower().replace(" ", "_") + "_"))
            n = collections.Counter("main_hand" if i["slot"] == "two_hand" else i["slot"] for i in loot if suits(i, spec, armors[c], weapons.get(c) or ()))
            counts[spec] = sum(n.values())
            if c not in dressed:
                bad.append(f"{tier}: there's no set for the {c}")
            bad += [f"{tier}: {spec} finds {n[s]} for the {s}, and needs {k}" for s, k in NEED.items() if n[s] < k]
        low = min(counts, key=counts.get)
        print(f"{tier}: {len(loot)} pieces, {len(counts)} specs. The fewest that any of them can use is {counts[low]} ({low}).")
        if "-v" in sys.argv:
            print(sorted(counts.items(), key=lambda kv: kv[1]))
    for b in sorted(set(bad)):
        print("FAIL", b)
    return bool(bad)


if __name__ == "__main__":
    assert glob.glob("data/loot/raid_*.json")
    sys.exit(main())
