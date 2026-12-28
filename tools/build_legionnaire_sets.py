#!/usr/bin/env python3
"""Add the Legionnaire's T0 and T1 sets to data/items/gear_sets.json (idempotent), with their icons.

    PYTHONPATH=. python3 tools/build_legionnaire_sets.py [--icons]

Kyle, 28 Dec 2026: "All plate yes. They'll still be 'physical' in the core". So every piece is worth exactly what the Guardian's is (the file has been tuned by hand since the first
builders ran, see tools/build_tideweaver_sets.py), and only the names and the T1 bonuses are the Legionnaire's own.

    T0  one for each spec (Kyle, the same day: "Also needs T0 and T1 sets for specs")
    T1  one for each spec too; the 2-piece bonuses are the ones every tank and every damage dealer has

ICONS: a recolor of the Warrior's set art until there's a sheet (claude/legionnaire_art_prompts.md); one picture a slot for every version.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from build_tideweaver_sets import ICONS, PATH, T0_SLOTS, T1_SLOTS, _tint  # noqa: E402

T0_NAME, T0_WORD = "Plate of the Long Road", "Long Road"
T1_NAME, T1_WORD = "Grudgebearer's Warplate", "Grudgebearer's"
CATACLYSM_T0 = ["Casque", "Spaulders", "Cuirass", "Wristplates", "Grips", "Warbelt", "Cuisses", "Treads"]
CATACLYSM_WORDS = ["Casque", "Spaulders", "Cuirass", "Grips", "Greaves", "Treads"]
P = "legionnaire_"
T1 = {
    "requital": ("Requital", "vanguard", None, {
        "4": {"text": "You hit back 10% harder.", "effects": {"legionnaire_answer_pct": 0.10}},
        "6": {"text": "You have a 15% chance to hit back twice.", "effects": {"legionnaire_answer_twice": 0.15}}}),
    "ravager": ("Ravager", "gladiator", None, {
        # the 2-piece that everybody else who deals damage has pays back a cost, and his swings haven't got one
        "2": {"text": "Your critical strikes have a 25% chance to give 10 Force.",
              "proc": {"trigger": "on_damage_cast", "chance": 25, "icd": 0, "crit_only": True, "grant_resource": {"resource": "force", "amount": 10}}},
        "4": {"text": "Stave In and Swing Through deal 15% more.", "effects": {f"ability_{P}stave_in_damage": 0.15, f"ability_{P}swing_through_damage": 0.15}},
        "6": {"text": "Critical strikes with Executioner's Fall and Bring It Down give 15 Force.",
              "proc": {"trigger": "on_damage_cast", "chance": 100, "icd": 0, "crit_only": True, "ability_filter": [P + "executioners_fall", P + "bring_it_down"],
                       "grant_resource": {"resource": "force", "amount": 15}}}}),
    "cataclysm": ("Cataclysm", "gladiator", CATACLYSM_WORDS, {
        "4": {"text": "Force Bolt and Faultline deal 15% more.", "effects": {f"ability_{P}force_bolt_damage": 0.15, f"ability_{P}faultline_damage": 0.15}},
        "6": {"text": "Drop the Sky deals 25% more.", "effects": {f"ability_{P}drop_the_sky_damage": 0.25}}}),
}


def _renamed(pieces, old, new, words=None):
    out = copy.deepcopy(pieces)
    for i, p in enumerate(out.values()):
        p["name"] = f"{new} {words[i]}" if words else p["name"].replace(old, new)
        assert p["name"].startswith(new), p["name"]
    return out


def build(sets):
    g0, g1 = sets["t0_guardian"], sets["t1_guardian"]
    t0 = {"name": T0_NAME, "class": "Legionnaire", **{k: copy.deepcopy(g0[k]) for k in ("tier", "rarity", "armor_type", "slots")}, "variants": {}}
    for kind, label, like, words in (("melee", "Ravager", "melee", None), ("tank", "Requital", "tank", None), ("ranged", "Cataclysm", "melee", CATACLYSM_T0)):
        v = g0["variants"][like]
        t0["variants"][kind] = {"label": label, "profile": v["profile"], "pieces": _renamed(v["pieces"], "Lastwall", T0_WORD, words), "bonuses": copy.deepcopy(v["bonuses"])}
    t1 = {"name": T1_NAME, "class": "Legionnaire", **{k: copy.deepcopy(g1[k]) for k in ("tier", "rarity", "armor_type", "slots")}, "variants": {}}
    for kind, (label, like, words, bonuses) in T1.items():
        v = g1["variants"][like]
        t1["variants"][kind] = {"label": label, "profile": v["profile"], "pieces": _renamed(v["pieces"], "Last Stand", T1_WORD, words),
                                "bonuses": {"2": copy.deepcopy(v["bonuses"]["2"]), **bonuses}}
    return t0, t1


def main():
    doc = json.loads(PATH.read_text(encoding="utf-8"))
    t0, t1 = build(doc["sets"])
    doc["sets"]["t0_legionnaire"], doc["sets"]["t1_legionnaire"] = t0, t1
    PATH.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    if "--icons" in sys.argv:
        for tier, slots, hue, sat, val in (("t0", T0_SLOTS, 24, 0.55, 0.95), ("t1", T1_SLOTS, 32, 1.05, 1.08)):
            for slot in slots:
                _tint(ICONS / f"{tier}_warrior_{slot}.png", ICONS / f"{tier}_legionnaire_{slot}.png", hue, sat, val)
    print(f"t0_legionnaire: {len(t0['variants'])} versions; t1_legionnaire: {len(t1['variants'])} versions")


if __name__ == "__main__":
    main()
