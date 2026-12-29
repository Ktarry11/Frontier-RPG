#!/usr/bin/env python3
"""One more thing to pick from on quests that already give a choice, where a kind of player had next to nothing to pick.

    PYTHONPATH=. python3 tools/extra_quest_rewards.py          # idempotent; tools/levelling_zone.py runs it on a zone that it's just rebuilt

SHIELDS (29 Dec 2026): counting what's there for a friend's tank, quests gave 22 strength shields between item level 10 and 19, 12 between 30 and 39, and 6 in between.
Eight more, in eight different zones, all of them made for tanking.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
#: quest file -> {quest: (name, strength, stamina, {the rest}, icon)}. The item level is the rest of that quest's rewards'.
SHIELDS = {
    "open_cage": {"oc_nobodys_egg": ("Hen-Wife's Shield", 0, 6, {"defense_rating": 5}, "gear_inv_shield_04")},
    "lenswold": {"lzx_the_last_astronomer": ("Venn's Shield", 0, 6, {"block_rating": 5}, "gear_inv_shield_05")},
    "backwater": {"bkw_see_pump": ("Cogwright Shield", 0, 8, {"block_rating": 5}, "gear_inv_shield_06")},
    "arrebol": {"arr_it_didnt_make_a_sound": ("Seam-Finder's Shield", 3, 7, {"defense_rating": 5}, "gear_inv_shield_07")},
    "wishing_well": {"wsh_still_lit": ("Cake-Watcher's Shield", 0, 7, {"dodge_rating": 6}, "gear_inv_shield_09")},
    "round_road": {"rnd_hundredth_try": ("Undecided Walker's Shield", 3, 8, {"parry_rating": 5}, "gear_inv_shield_10")},
    "tilting_fields": {"tfx_the_pale_shoot": ("Seedvault Shield", 0, 8, {"defense_rating": 5, "block_rating": 5}, "gear_inv_shield_11")},
    "undelivered": {"un_red_ink": ("Fingertip Shield", 4, 7, {"defense_rating": 7}, "gear_inv_shield_12")},
}


def apply(only=None):
    done = 0
    for key, rows in SHIELDS.items():
        p = ROOT / f"data/quests/{key}.json"
        if only and key != only:
            continue
        raw = p.read_text(encoding="utf-8")
        doc = json.loads(raw)
        quests = doc["quests"] if isinstance(doc["quests"], list) else list(doc["quests"].values())
        for q in quests:
            if q["quest_id"] not in rows:
                continue
            name, st, sta, rest, icon = rows[q["quest_id"]]
            defs = q["unique_item_defs"]
            if any(d["name"] == name for d in defs):
                continue
            like = max(defs, key=lambda d: d["item_level"])
            defs.append({"name": name, "slot": "off_hand", "item_level": like["item_level"], "rarity": like["rarity"], "armor_type": None, "weapon_type": "shield",
                         "stat_template": "str_physical", "primary_stats": {k: v for k, v in (("strength", st), ("stamina", sta)) if v}, "secondary_stats": rest, "armor_value": 10 * like["item_level"],
                         "required_level": like["required_level"], "sell_price": like["sell_price"], "identity": "tank", "icon_id": icon,
                         "weapon_damage_min": 0, "weapon_damage_max": 0, "attack_speed": 0.0, "block_value": round(1.17 * like["item_level"])})
            done += 1
        p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if done:
        subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL, cwd=ROOT)       # armor and block for the item level
    return done


if __name__ == "__main__":
    print(f"{apply()} shields added")
