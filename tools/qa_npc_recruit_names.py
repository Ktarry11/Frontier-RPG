"""No NPC may share a recruit's name (Kyle, 19 Dec 2026: "No npcs same name as recruits").

Checks every named NPC in data/npcs/*.json (except the recruit files) against every recruit's full name, ignoring
accents and a leading title ("Farmer Owen Pryce" counts as Owen Pryce). Single-name recruits (Asher, Rafa) are
checked against single-name NPCs only. Exit code 1 on any clash.
"""
import json, os, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"recruits.json", "bonds.json", "background_layers.json", "group_lines.json", "relationships.json",
        "keepsakes.json", "personal_kits.json", "sworn_skills.json", "recruit_upkeep_lines.json"}


def norm(s):
    return " ".join("".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower().split())


def names_in(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "name" and isinstance(v, str):
                yield v
            else:
                yield from names_in(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from names_in(v)


def main():
    recruits = json.load(open(os.path.join(ROOT, "data/npcs/recruits.json"), encoding="utf-8"))["recruits"]
    full = {norm(r["name"]): r["recruit_id"] for r in recruits}
    bad = []
    d = os.path.join(ROOT, "data/npcs")
    for f in sorted(os.listdir(d)):
        if not f.endswith(".json") or f in SKIP:
            continue
        for nm in names_in(json.load(open(os.path.join(d, f), encoding="utf-8"))):
            n = norm(nm)
            words = n.split()
            for k, rid in full.items():
                kw = k.split()
                if (len(kw) == 1 and n == k) or (len(kw) > 1 and words[-len(kw):] == kw):
                    if rid == "asher" and f == "ambient_npcs.json" and nm == "Asher":
                        continue                    # it is him, at one of his camps (world/asher.py)
                    bad.append(f"{f}: '{nm}' shares {rid}'s name")
    for b in bad:
        print("FAIL", b)
    print(f"npc/recruit names: {len(bad)} clash(es)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
