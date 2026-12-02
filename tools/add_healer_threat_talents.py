#!/usr/bin/env python3
"""Every healer spec gets a 3-point talent: 10/20/30% less threat from its heals (idempotent).

    PYTHONPATH=. python3 tools/add_healer_threat_talents.py

Kyle, 2 Dec 2026: "each healer class should get aggro reduction talents they can spec into etc. (like 3 point talents
that reduce aggro by 10/20/30% for HEALS)". One key, heal_threat_reduction_pct (a fraction a rank, read for heal
events only in CombatEngine._generate_threat_from_ability), on one shape: 3 ranks of 10%.

Four trees already had something like it, on three different keys, and those are rewritten onto this one: Subtlety
(Druid Restoration, which sat on threat_multiplier, a key the engine uses as a straight multiplier, so spending it
would have left the druid making no threat at all), Silent Resolve (Priest Discipline, all threat), Healing Grace
(Shaman Restoration), and Potent Mixes (Witch Doctor Brewing), which keeps its healing and loses its threat line to a
talent of its own. The other healer trees get a new node in their second row (5 points in), in a free hex beside
that row, wearing an existing icon: Silent Resolve's.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = "heal_threat_reduction_pct"
DESC = "Reduces the threat your healing generates by 10% per rank."
ICON = "priest_discipline_silent_resolve"

#: trees whose existing talent becomes the standard one
REWRITE = {"druid_restoration": "Subtlety", "priest_discipline": "Silent Resolve",
           "shaman_restoration": "Healing Grace"}
#: tree -> name of its new talent
NEW = {
    "bloodmage_fleshweaver": "Quiet Pulse",
    "chronomancer_time": "Unnoticed Moments",
    "cultist_heretic": "Hushed Rites",
    "paladin_holy": "Gentle Light",
    "priest_holy": "Quiet Prayers",
    "primalist_grovekeeper": "Still Grove",
    "pyromancer_flameweaving": "Banked Embers",
    "starcaller_moon_priest": "Moonshadow",
    "sun_cleric_blessings": "Soft Radiance",
    "tinker_invention": "Silent Servos",
    "venomancer_vizier": "Quiet Remedies",
    "witch_doctor_brewing": "Quiet Brews",
}


def free_hex(nodes, tier=1):
    """A free hex in the row: a gap inside it first, then either end (the trees run to +/-9)."""
    row = [n for n in nodes if n["tier"] == tier]
    y = row[0]["hex_y"] if row else -6 + 2 * tier
    taken = {(n["hex_x"], n["hex_y"]) for n in nodes}
    xs = sorted(n["hex_x"] for n in row) or [0]
    inside = [x for x in range(xs[0], xs[-1] + 1, 2) if (x, y) not in taken]
    ends = [xs[-1] + 2, xs[0] - 2, xs[-1] + 4, xs[0] - 4]
    for x in sorted(inside, key=abs) + ends:
        if -9 <= x <= 9 and (x, y) not in taken:
            return x, y
    raise SystemExit("no free hex")


def main():
    done = 0
    for tree in sorted(set(REWRITE) | set(NEW) | {"witch_doctor_brewing"}):
        path = ROOT / f"data/talents/{tree}.json"
        raw = path.read_text(encoding="utf-8")
        doc = json.loads(raw)
        nodes = doc["nodes"]
        before = json.dumps(doc, sort_keys=True)
        if tree in REWRITE:
            n = next(x for x in nodes if x["name"] == REWRITE[tree])
            n["effects"] = {KEY: 0.10}
            n["max_points"] = 3
            n["description"] = DESC
        if tree == "witch_doctor_brewing":
            n = next(x for x in nodes if x["name"] == "Potent Mixes")
            n["effects"].pop("threat_generation_pct", None)
            n["description"] = n["description"].replace(" and reduces the threat your spells generate by 15%", "")
        if tree in NEW:
            tid = f"{tree}_{NEW[tree].lower().replace(' ', '_')}"
            if not any(x["talent_id"] == tid for x in nodes):
                hx, hy = free_hex(nodes)
                nodes.append({"talent_id": tid, "name": NEW[tree], "description": DESC, "node_type": "passive",
                              "tier": 1, "max_points": 3, "cost_per_point": 1, "hex_x": hx, "hex_y": hy,
                              "effects": {KEY: 0.10}, "icon_id": ICON,
                              "_source": "2 Dec 2026, tools/add_healer_threat_talents.py"})
        if json.dumps(doc, sort_keys=True) != before:
            indent = 2 if raw.startswith('{\n  "') else None
            path.write_text(json.dumps(doc, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")
            done += 1
    print(f"{done} healer trees written")


if __name__ == "__main__":
    main()
