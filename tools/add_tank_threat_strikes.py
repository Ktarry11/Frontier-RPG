#!/usr/bin/env python3
"""Give every tank a high-threat strike (idempotent).

    PYTHONPATH=. python3 tools/add_tank_threat_strikes.py

Kyle, 2 Dec 2026: "dont forget that tanks should have higher threat abilities like sunder armor, or earth shock etc.
Each class in wow gets a high threat tank ability". Each tank's pick is an ability its kit already has, learnable early,
and it carries one of two fields (CombatEngine._generate_threat_from_ability), counted only while the caster is in
their tank posture (combat/tank_stance.in_tank_posture), so a damage dealer of the same class never pulls with it:

    threat_mult   its damage counts double (Earth Shock's 2x in Classic)
    bonus_threat  flat threat per enemy level on its target, for a strike whose worth is the threat rather than the
                  damage (Sunder Armor); 10 a level, so 600 at 60, x3 in the posture

The description gains one plain line saying so. Existing icons, no new art.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: class file -> (ability id, field, value)
STRIKES = {
    "warrior": ("warrior_sunder_armor", "bonus_threat", 10),
    "paladin": ("paladin_judgement", "threat_mult", 2.0),
    "druid": ("druid_maul", "threat_mult", 2.0),
    "shaman": ("shaman_earth_shock", "threat_mult", 2.0),
    "bloodmage": ("bloodmage_bloodfang_bite", "threat_mult", 2.0),
    "cultist": ("cultist_hammer_of_twilight", "threat_mult", 2.0),
    "felsworn": ("felsworn_sunder", "threat_mult", 2.0),
    "guardian": ("guardian_heavy_blow", "threat_mult", 2.0),
    "knight_of_xoroth": ("knight_of_xoroth_shieldgore", "threat_mult", 2.0),
    "primalist": ("primalist_mountain_hammer", "bonus_threat", 10),
    "reaper": ("reaper_wraithblade", "threat_mult", 2.0),
    "starcaller": ("starcaller_starburst", "threat_mult", 2.0),
    "sun_cleric": ("sun_cleric_gavel_of_light", "threat_mult", 2.0),
    "templar": ("templar_reckoning", "threat_mult", 2.0),
    "venomancer": ("venomancer_carapace_crash", "threat_mult", 2.0),
    "witch_hunter": ("witch_hunter_noctis_blade", "threat_mult", 2.0),
}

LINE = {"threat_mult": "Double threat while you're tanking.",
        "bonus_threat": "Generates a large amount of extra threat while you're tanking."}


def main():
    changed = 0
    for cls, (aid, field, value) in STRIKES.items():
        path = ROOT / f"data/abilities/{cls}.json"
        raw = path.read_text(encoding="utf-8")
        doc = json.loads(raw)
        ab = next((a for a in doc["abilities"] if a["ability_id"] == aid), None)
        if ab is None:
            sys.exit(f"{cls}: no {aid}")
        if ab.get(field) == value and LINE[field] in ab.get("description", ""):
            continue
        ab.pop("threat_mult", None)
        ab.pop("bonus_threat", None)
        ab[field] = value
        desc = ab.get("description", "").rstrip()
        for l in LINE.values():
            desc = desc.replace(" " + l, "")
        ab["description"] = f"{desc} {LINE[field]}".strip()
        indent = 2 if raw.startswith('{\n  "') else None
        path.write_text(json.dumps(doc, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")
        changed += 1
    print(f"{changed} tank strikes written ({len(STRIKES)} tank classes)")


if __name__ == "__main__":
    main()
