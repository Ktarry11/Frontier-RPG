#!/usr/bin/env python3
"""Every tank gets a weak AoE between levels 10 and 15 (idempotent).

    PYTHONPATH=. python3 tools/add_tank_early_aoe.py

Kyle, 2 Dec 2026: "I guess all tanks should get some kind of AoE attack, a weak one but some tanks are harder to tank
with" and "A weak AoE between lvl 10 to 15 so they can actually tank". Measured: Warrior, Cultist, Felsworn, Knight
of Xoroth, Primalist, Reaper, Starcaller, Templar, Venomancer and Witch Hunter already have one usable while tanking
by 15. The rest had theirs later: Consecration at 20, Justice at 20, Sound of War at 18, Claw Sweep at 16, bear Swipe
at 26. Each gets a new first rank at level 12, its damage and cost scaled down by 12 over the old first rank's level,
so it's weak and grows into the ranks it already had. Saves keep what they trained (a save records each trained
rank's level, Character._restore_trained_ranks). The Shaman gets a talent instead: Shattering Earth, Earth Shock hits
3 targets while Earthen Guardian is up (Kyle's own pick), read by CombatEngine as ability_<id>_tank_targets.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVEL = 12
EARLY = {"paladin": "paladin_consecration", "sun_cleric": "sun_cleric_justice", "guardian": "guardian_sound_of_war",
         "bloodmage": "bloodmage_claw_sweep", "druid": "druid_swipe_cat"}


def write(path, doc, raw):
    indent = 2 if raw.startswith('{\n  "') else None
    path.write_text(json.dumps(doc, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    n = 0
    for cls, aid in EARLY.items():
        path = ROOT / f"data/abilities/{cls}.json"
        raw = path.read_text(encoding="utf-8")
        doc = json.loads(raw)
        ab = next(a for a in doc["abilities"] if a["ability_id"] == aid)
        first = ab["ranks"][0]
        if first["level_req"] <= LEVEL:
            continue
        f = LEVEL / first["level_req"]
        new = {k: v for k, v in first.items()}
        new["level_req"] = LEVEL
        new["effect_value"] = max(1, round(first["effect_value"] * f))
        if first.get("cost"):
            new["cost"] = max(1, round(first["cost"] * f))
        new.pop("train_cost", None)
        ab["ranks"].insert(0, new)
        for i, r in enumerate(ab["ranks"], start=1):
            r["rank"] = i
        ab.setdefault("_tuning", [])
        if isinstance(ab["_tuning"], list):
            ab["_tuning"].append("2 Dec 2026: a weak first rank at 12 so the tank has an AoE early "
                                 "(tools/add_tank_early_aoe.py)")
        write(path, doc, raw)
        n += 1

    # the Shaman's talent
    path = ROOT / "data/talents/shaman_enhancement.json"
    raw = path.read_text(encoding="utf-8")
    doc = json.loads(raw)
    tid = "shaman_enhancement_shattering_earth"
    if not any(x["talent_id"] == tid for x in doc["nodes"]):
        nodes = doc["nodes"]
        row = [x for x in nodes if x["tier"] == 1]
        y = row[0]["hex_y"]
        taken = {(x["hex_x"], x["hex_y"]) for x in nodes}
        xs = sorted(x["hex_x"] for x in row)
        cand = [x for x in range(xs[0], xs[-1] + 1, 2) if (x, y) not in taken] + [xs[-1] + 2, xs[0] - 2]
        hx = next(x for x in cand if -9 <= x <= 9 and (x, y) not in taken)
        nodes.append({"talent_id": tid, "name": "Shattering Earth",
                      "description": "While Earthen Guardian is active, Earth Shock hits up to 3 targets in a row.",
                      "node_type": "passive", "tier": 1, "max_points": 1, "cost_per_point": 1, "hex_x": hx,
                      "hex_y": y, "effects": {"ability_shaman_earth_shock_tank_targets": 3},
                      "icon_id": "shaman_earth_shock",
                      "_source": "2 Dec 2026, Kyle: 'lets give shaman a talent that lets earth shock hit 3 targets "
                                 "when they have earthen guardian up (It helps them to tank easier)'"})
        write(path, doc, raw)
        n += 1
    print(f"{n} files written")


if __name__ == "__main__":
    main()
