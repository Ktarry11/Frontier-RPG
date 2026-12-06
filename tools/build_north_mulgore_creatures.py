#!/usr/bin/env python3
"""The Fallen Bluff Approach's creatures (Mulgore Act 7, docs/mulgore_act7_plan.md).

    PYTHONPATH=. python3 tools/build_north_mulgore_creatures.py

Kyle, 6 Dec 2026: "We can get some new demons". The bluffs are close now, so what comes down the road is the rises'
own, each new demon one of the raid's four rises showing itself early (Kyle's AD1); the raid's own sprites (fb_*) stay
the raid's.
  * Hunter-Rise Stalker (the Hunter Rise), Spirit-Rise Wailer (the Spirit Rise), Rootflesh Creeper (the Elder Rise),
    Bluff-Fallen Brave (the central rise);
  * the Hornbreaker (Kyle's AD2): the thing at the foot of the lifts that broke every earlier attempt's horn, and kills
    Grenna. Quest only here; its risen self is a bounty elite (tools/build_mulgore_bounties.py).
Thunderhorn's well-folk reuse the Unrested Braves; the road's other dead are the Penitents and Narache's demons.

Writes data/creatures/creatures.json, ability_kits.json, encounters.json, and Eclipse Scrap on the newcomers
(quest_drops.json), so the north farms like the west.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_mulgore_creatures import A, enrage, summon  # noqa: E402
from build_west_mulgore_creatures import _scrap, SCRAP_BOSS  # noqa: E402

ZONE = "The Fallen Bluff Approach"

#: name -> (template, levels, kit id, kit, extra)
CREATURES = {
    "Hunter-Rise Stalker": ("beast_fast", [60, 61], "ft_hunter_rise_stalker", [
        A("Ribbon-Hide Lunge", "damage", 240),
        A("Pinned Mask", "debuff", 0, 4, duration=2, stat_mods={"armor": -160}),
        A("Run It Down", "damage", 280, 4),
    ], {}),
    "Spirit-Rise Wailer": ("humanoid_caster", [60, 61], "ft_spirit_rise_wailer", [
        A("Mourning Wail", "damage", 230, school="shadow"),
        A("Grief", "dot", 70, 3, school="shadow", duration=3),
        A("The Open Mouth", "damage", 175, 4, school="shadow", is_aoe=True),
    ], {}),
    "Rootflesh Creeper": ("elemental_bruiser", [60, 61], "ft_rootflesh_creeper", [
        A("Grasping Root", "damage", 245),
        A("Knot", "debuff", 0, 4, duration=2, stat_mods={"armor": -150}),
        A("Swallowed Totem", "buff", 0, 5, duration=2, self_only=True, absorb=360, stat_mods={}),
    ], {}),
    "Bluff-Fallen Brave": ("humanoid_warrior", [60, 61], "ft_bluff_fallen_brave", [
        A("Fused Spear", "damage", 255),
        A("Broken Horn", "debuff", 0, 4, duration=2, stat_mods={"attack_power": -120}),
        A("Last Charge", "damage", 290, 4),
    ], {}),
    "The Hornbreaker": ("elemental_bruiser", [62, 62], "ft_boss_hornbreaker", [
        A("Counterweight", "damage", 340),
        A("Shatter the Horn", "damage", 240, 3, is_aoe=True),
        A("Every Horn Ever Blown", "debuff", 0, 4, duration=2, stat_mods={"attack_power": -160, "spell_power": -120}),
        summon("Down From the Rises", "Bluff-Fallen Brave", "humanoid_warrior", "ft_bluff_fallen_brave", 1, cd=5,
               max_alive=2),
        enrage("It Never Moved", 28),
    ], {"is_boss": True, "boss_multiplier": 3.0, "quest_only": True}),
}

#: the rises' four sit with the West's harpies for a pair; the Hornbreaker is fitted with its quest fight
#: (tools/sim_quest_fight.py mq7_taking_the_foot)
#: tune_mulgore --act7 (16 fights a point, 6 Dec 2026). The Creeper fitted at 62.97, because one hit in three is all
#: it deals; held at 24 so no single grab lands like a boss's swing (it's easier than its pair-mates, not harder)
TUNE = {"Hunter-Rise Stalker": {"health": 1.6, "damage": 12.01}, "Spirit-Rise Wailer": {"health": 1.6, "damage": 6.48},
        "Rootflesh Creeper": {"health": 1.6, "damage": 24.0}, "Bluff-Fallen Brave": {"health": 1.6, "damage": 14.59},
        "The Hornbreaker": {"health": 1.1, "damage": 19.0}}

ENCOUNTERS = {
    "open_zone": {"Hunter-Rise Stalker": 3, "Spirit-Rise Wailer": 2, "Rootflesh Creeper": 2, "Bluff-Fallen Brave": 2,
                  "Penitent Brave": 2, "Seam Hound": 1},
    "The North Bridge": {"Penitent Brave": 2, "Seam Hound": 2, "Hunter-Rise Stalker": 1},
    "Thunderhorn Water Well": {"Unrested Brave": 4},
    "Torvah's Path": {"Hunter-Rise Stalker": 2, "Rootflesh Creeper": 2},
    "The Foot": {"Bluff-Fallen Brave": 3, "Spirit-Rise Wailer": 2, "Rootflesh Creeper": 1},
}
#: the foot is the siege camp's once it holds; the well is quiet once its dead are laid down
SAFE_AFTER = {"The Foot": "mq7_the_camp_holds", "Thunderhorn Water Well": "mq7_names_at_the_well"}


def build():
    cpath = ROOT / "data/creatures/creatures.json"
    kpath = ROOT / "data/creatures/ability_kits.json"
    epath = ROOT / "data/creatures/encounters.json"
    dpath = ROOT / "data/creatures/quest_drops.json"
    C = json.loads(cpath.read_text(encoding="utf-8"))
    K = json.loads(kpath.read_text(encoding="utf-8"))
    E = json.loads(epath.read_text(encoding="utf-8"))
    D = json.loads(dpath.read_text(encoding="utf-8"))
    for name, (template, levels, kit_id, kit, extra) in CREATURES.items():
        d = {"template": template, "level_range": levels, "is_boss": bool(extra.get("is_boss")),
             "ability_kit": kit_id, "zone_tag": "mulgore"}
        for key in ("boss_multiplier", "needs_quest", "quest_only", "rare_in"):
            if extra.get(key):
                d[key] = extra[key]
        if name in TUNE:
            d["tune"] = TUNE[name]
        C["creatures"][name] = d
        K["kits"][kit_id] = kit
    for wts in ENCOUNTERS.values():
        for n in wts:
            assert n in C["creatures"], f"{n} isn't a creature"
    t = {"name": ZONE, "open_zone": {"name": ZONE, "creatures": ENCOUNTERS["open_zone"]}, "subzones": {}}
    for sub, weights in ENCOUNTERS.items():
        if sub != "open_zone":
            t["subzones"][sub] = {"name": sub, "creatures": weights}
            if sub in SAFE_AFTER:
                t["subzones"][sub]["safe_after_quest"] = SAFE_AFTER[sub]
    E["zones"][ZONE] = t
    drops = D["drops"]
    for n, (_t, _l, _k, _kit, extra) in CREATURES.items():
        rows = [r for r in drops.get(n, []) if r.get("item_id") != "eclipse_scrap"]
        rows.append(_scrap(SCRAP_BOSS, 1.0) if extra.get("is_boss") else _scrap())
        drops[n] = rows
    for p, d in ((cpath, C), (kpath, K), (epath, E), (dpath, D)):
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(CREATURES)} creatures, {len(ENCOUNTERS) - 1} subzones -> {ZONE}")


if __name__ == "__main__":
    sys.exit(build())
