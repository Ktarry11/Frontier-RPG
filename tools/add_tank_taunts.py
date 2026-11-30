#!/usr/bin/env python3
"""Give every tank spec a taunt.

    PYTHONPATH=. python3 tools/add_tank_taunts.py [--apply]

Found 29 Nov 2026 by tools/sim_endgame.py (Kyle: "a game that is a challenge but not frustrating"). Sticky aggro
(Kyle, 27 Nov 2026) moves a boss once somebody passes its target's threat by 110% from the front row, and physical
damage dealers out-threatened a tank in its x3 posture by the boss's eighth turn (a Rogue at a median 1.16x, a Hunter
at 1.69x). A tank whose boss walks off has one answer, the taunt, and nine of the sixteen tank specs had none: the
Warrior, the Paladin and the Druid among them. The CoA tank classes that had one (Cultist, Felsworn, Primalist's
Wildwalker, Starcaller, Sun Cleric, Venomancer, Witch Hunter) keep theirs.

Each new taunt is the shape the existing ones use (combat/abilities.py, stat_mods "taunt": the taunter's threat jumps
past the sticky bar, so the enemy turns on them): single target, a debuff of one turn, learned at 10, a 4-turn
cooldown, paid in the class's own resource, and only for the tank spec, so a damage dealer doesn't pull by accident.
Guardian's Shield Challenge was described as "single-target taunt" but built as a threat buff on the Guardian; it
becomes the taunt it says it is.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: class file -> (ability id, name, tank spec, description, extra fields)
TAUNTS = {
    "warrior": ("warrior_taunt", "Taunt", "warrior_protection",
                "Taunts the target to attack you.", {}),
    "paladin": ("paladin_hand_of_reckoning", "Hand of Reckoning", "paladin_protection",
                "Commands the target to attack you, and strikes it with holy light.", {}),
    "druid": ("druid_growl", "Growl", "druid_feral",
              "Taunts the target to attack you. Bear Form only.",
              {"requires_form": ["bear", "dire_bear"], "resource_type": "rage"}),
    "bloodmage": ("bloodmage_blood_summons", "Blood Summons", "bloodmage_eternal",
                  "Calls to the blood in the target's veins, and it can think of nothing but you.", {}),
    "knight_of_xoroth": ("knight_of_xoroth_dread_challenge", "Dread Challenge", "knight_of_xoroth_defiance",
                         "A challenge in the voice of the pit. The target turns on you.", {}),
    "primalist": ("primalist_mountains_challenge", "Mountain's Challenge", "primalist_mountain_king",
                  "Plant your feet like a mountain and dare the target to move you.", {}),
    "reaper": ("reaper_marked_for_the_harvest", "Marked for the Harvest", "reaper_domination",
               "Marks the target as yours. It turns on you.", {}),
    "templar": ("templar_oath_of_challenge", "Oath of Challenge", "templar_oathkeeper",
                "Swears an oath against the target, and it answers by attacking you.", {}),
}
COOLDOWN, LEVEL = 4, 10


def resource_of(abilities):
    """The class's own resource: the most common one across its abilities."""
    c = Counter(a.get("resource_type") for a in abilities if a.get("resource_type"))
    return c.most_common(1)[0][0] if c else "mana"


def cost_for(resource):
    return {"rage": 0, "energy": 15, "mana": 30}.get(resource, 0)


def main():
    apply = "--apply" in sys.argv
    changed = []
    for cls, (aid, name, spec, desc, extra) in TAUNTS.items():
        path = ROOT / f"data/abilities/{cls}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        abilities = data["abilities"]
        if any(a.get("ability_id") == aid for a in abilities):
            continue
        res = resource_of(abilities)
        entry = {
            "ability_id": aid, "name": name, "resource_type": res, "cooldown": COOLDOWN,
            "effect_type": "debuff", "duration": 1, "stat_mods": {"taunt": 1}, "description": desc,
            "ranks": [{"rank": 1, "level_req": LEVEL, "cost": cost_for(res), "effect_value": 100}],
            "icon_id": None, "target_type": "enemy", "buff_scope": "combat", "cast_speed": "fast",
            "is_instant": True, "specs": [spec],
            "_source": "29 Nov 2026, tools/add_tank_taunts.py: every tank spec gets a taunt (sim_endgame found nine "
                       "without one, and sticky aggro gave a tank no way to take a boss back).",
        }
        entry.update(extra)
        entry["ranks"][0]["cost"] = cost_for(entry["resource_type"])
        abilities.append(entry)
        changed.append((path, data, aid))
    g = ROOT / "data/abilities/guardian.json"
    gd = json.loads(g.read_text(encoding="utf-8"))
    for a in gd["abilities"]:
        if a.get("ability_id") == "guardian_shield_challenge" and not (a.get("stat_mods") or {}).get("taunt"):
            a.update(effect_type="debuff", target_type="enemy", duration=1,
                     stat_mods={"taunt": 1, "threat_generation_pct": 150})
            a["_fix"] = ("29 Nov 2026, tools/add_tank_taunts.py: described as a single-target taunt, built as a threat "
                         "buff on the Guardian that pulled nothing. Now the taunt it says it is.")
            changed.append((g, gd, "guardian_shield_challenge"))
            break
    for path, data, aid in changed:
        print(("wrote " if apply else "would write ") + f"{aid} -> {path.relative_to(ROOT)}")
        if apply:
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
