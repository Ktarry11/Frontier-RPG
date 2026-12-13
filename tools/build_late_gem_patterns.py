#!/usr/bin/env python3
"""Patterns for the cuts of the two stones Mulgore's ores give up (glacier sapphire and sylvan emerald, skill 310).

    python3 tools/build_late_gem_patterns.py

Kyle, 12 Dec 2026, on the cut gems nobody could make: "Everything should be craftable. Can make it through rare drops,
some patterns are sold, some trainers, some frontier marks, some hidden vendors."

tools/build_jewelcrafting.py stops at skill 300 (its MAX_SKILL), because the stones above that waited for their ores.
Frostforged silver and sylvanite are mined in Mulgore now, so their twelve cuts get patterns here, spread over every
kind of source. This file only adds: it never removes anything, and running it twice changes nothing. The town QA checks
every one of these is still taught and still sold, so a builder that rewrites a shelf can't quietly drop them.

The stones above 310 still wait: their ores aren't in the world yet.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECIPES = ROOT / "data/jewelcrafting/recipes.json"
GEMS = ROOT / "data/jewelcrafting/gems.json"
VENDORS = ROOT / "data/npcs/vendors.json"

#: a pattern sold for gold, at a smith on the way to the level 60 content
GOLD_SELLER = "tl_smith"
#: the Frontier Quartermasters, who take Frontier Marks
MARK_SELLERS = ("fq_orgrimmar", "fq_undercity", "fq_aurelion")
MARK_PRICE = 15
#: a seller in a hidden place (never named to anyone; world/secrets.py)
HIDDEN_SELLER = "secret_hz_winter_knapper"

#: cut -> where its pattern comes from
SOURCES = {
    "cut_solid_glacier_sapphire": "trainer",
    "cut_sparkling_glacier_sapphire": "gold",
    "cut_lustrous_glacier_sapphire": "drop",
    "cut_stormy_glacier_sapphire": "marks",
    "cut_jagged_sylvan_emerald": "trainer",
    "cut_enduring_sylvan_emerald": "gold",
    "cut_dazzling_sylvan_emerald": "drop",
    "cut_sundered_sylvan_emerald": "hidden",
    "cut_lambent_sylvan_emerald": "marks",
    "cut_vivid_sylvan_emerald": "drop",
    "cut_serene_sylvan_emerald": "gold",
    "cut_piercing_sylvan_emerald": "hidden",
}


def skill_range(skill):
    return [skill, skill + 10, skill + 20, skill + 30]


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, d):
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def recipe_id(cut):
    return f"jc_{cut}"


def main():
    gems = load(GEMS)
    raw, cuts = gems["raw_gems"], gems["cut_gems"]
    doc = load(RECIPES)
    recipes = doc["recipes"]
    for n, (cut, how) in enumerate(SOURCES.items()):
        c = cuts[cut]
        base = raw[c["raw"]]["skill"]
        skill = base if how == "trainer" else base + 10
        r = {"name": c["name"], "inputs": {c["raw"]: 1}, "skill_required": skill,
             "output": {"kind": "material", "material_id": cut}, "tool": "jewelers_kit",
             "skill_range": skill_range(skill),
             "source": {"trainer": "trainer", "drop": "drop"}.get(how, "vendor")}
        if how == "hidden":
            r["secret"] = True
            r["sold_by"] = [HIDDEN_SELLER]
        if how == "marks":
            r["sold_by"] = list(MARK_SELLERS)
        recipes[recipe_id(cut)] = r
    save(RECIPES, doc)

    vdoc = load(VENDORS)
    rows = vdoc["vendors"] if isinstance(vdoc, dict) else vdoc
    by = {v["vendor_id"]: v for v in rows}
    shelf = {GOLD_SELLER: [c for c, h in SOURCES.items() if h == "gold"],
             HIDDEN_SELLER: [c for c, h in SOURCES.items() if h == "hidden"]}
    for s in MARK_SELLERS:
        shelf[s] = [c for c, h in SOURCES.items() if h == "marks"]
    for vid, cut_ids in shelf.items():
        v = by[vid]
        sells = v.setdefault("sells", [])
        for cut in cut_ids:
            rid = recipe_id(cut)
            if rid not in sells:
                sells.append(rid)
            if vid in MARK_SELLERS:
                v["barter"]["prices"][rid] = MARK_PRICE
                if v.get("tabs") and ["recipe", "Patterns"] not in v["tabs"]:
                    v["tabs"].append(["recipe", "Patterns"])
    save(VENDORS, vdoc)
    counts = {}
    for h in SOURCES.values():
        counts[h] = counts.get(h, 0) + 1
    print(f"  {len(SOURCES)} patterns: {counts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
