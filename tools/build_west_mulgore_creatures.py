#!/usr/bin/env python3
"""Western Mulgore's creatures (Mulgore Act 6, docs/mulgore_act6_plan.md), and Eclipse Scrap.

    PYTHONPATH=. python3 tools/build_west_mulgore_creatures.py

REUSE FIRST (Kyle, 5 Dec 2026: "lets try to reuse demons and props when possible"). The plains, the caravan and Kodo
Rock are the Quillboar Ground's and Narache's own creatures, with their own kits and fits; the dig is the pit-born's.
New here:
  * the Windfury harpies, warped (Windfury Carrion, Windfury Shrieker), wearing harpy sprites we already have;
  * the Windfury Matriarch (Kyle's WM3), the ridge's rare and Keiko's quest boss (mq6_the_matriarch);
  * the Thing Under Bael'dun (Kyle's WM4): Dr. Joost Vos, the last name in Gazzik's ledger, the act's big fight
    (mq6_the_thing_under_baeldun), and One of the Paid, the other names, remade smaller, that it calls up;
  * Gazzik Sparkvein and his Venture Enforcers: the kill path's fight in his office (mq6_kill_gazzik). Nothing rolls
    them; they exist only for that fight (quest_only).

ECLIPSE SCRAP (docs/mulgore_act6_plan.md, the first choice): what Gazzik sold the demons for three years, and what both
barter shelves take. Every creature in Western Mulgore drops it, so the west stays farmable whichever way you chose
(Kyle: "I want to have mulgore hold all its farming potential even with the phased building / choices").

Writes data/creatures/creatures.json, ability_kits.json, encounters.json and quest_drops.json (its own entries only),
and Eclipse Scrap into data/gathering/materials.json.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_mulgore_creatures import A, enrage, summon  # noqa: E402

ZONE = "Western Mulgore"
MINE = "The Venture Co. Mine"


def shriek(name, cd=4):
    """The harpies scream at casters: a silence for a turn (the Choir's Hush)."""
    return A(name, "debuff", 0, cd, school="nature", duration=1, stat_mods={"silenced": 1})


#: name -> (template, levels, kit id, kit, extra)
CREATURES = {
    # ---- Windfury Ridge: the harpies, half carrion now
    "Windfury Carrion": ("beast_fast", [60, 61], "wm_windfury_carrion", [
        A("Talon Rake", "damage", 230),
        A("Pick the Bones", "dot", 60, 3, duration=3, authored_mechanic="bleed"),
        A("Dive", "damage", 270, 4),
    ], {}),
    "Windfury Shrieker": ("humanoid_caster", [60, 61], "wm_windfury_shrieker", [
        A("Wind Lash", "damage", 225, school="nature"),
        shriek("Shriek"),
        A("Gale", "damage", 170, 4, school="nature", is_aoe=True),
    ], {}),
    "The Windfury Matriarch": ("humanoid_caster", [61, 61], "wm_boss_windfury_matriarch", [
        A("Hooked Talons", "damage", 300),
        A("Call the Flock", "damage", 220, 3, school="nature", is_aoe=True),
        shriek("Queen's Scream", 4),
        summon("Down From the Aeries", "Windfury Carrion", "beast_fast", "wm_windfury_carrion", 1, cd=5, max_alive=2),
        enrage("Carrion Fury", 24),
    ], {"is_boss": True, "boss_multiplier": 2.2, "rare_in": [[ZONE, "Windfury Ridge"]]}),
    # ---- Bael'dun: what the demons made of the people Gazzik paid them
    "One of the Paid": ("undead_basic", [60, 60], "wm_one_of_the_paid", [
        A("Grasping Hands", "damage", 210),
        A("Remember Me", "debuff", 0, 4, duration=2, stat_mods={"armor": -140}),
    ], {}),
    "The Thing Under Bael'dun": ("elemental_bruiser", [62, 62], "wm_boss_the_thing_under_baeldun", [
        A("Rock Hammer", "damage", 330),
        A("Fault Line", "damage", 230, 3, is_aoe=True),
        A("The Pick", "dot", 80, 3, duration=3, authored_mechanic="bleed"),
        summon("The Ledger's Names", "One of the Paid", "undead_basic", "wm_one_of_the_paid", 1, cd=5, max_alive=2),
        enrage("What He Was", 28),
    ], {"is_boss": True, "boss_multiplier": 3.0, "quest_only": True}),
    # ---- the kill path: Gazzik in his office, and the two goblins who stand with him
    "Gazzik Sparkvein": ("humanoid_rogue", [61, 61], "wm_gazzik_sparkvein", [
        A("Knife Under the Desk", "damage", 280),
        A("Sapper Charge", "damage", 210, 3, school="fire", is_aoe=True),
        A("Bought Time", "buff", 0, 5, duration=2, self_only=True, absorb=420, stat_mods={}),
        enrage("Every Last Copper", 24),
    ], {"is_boss": True, "boss_multiplier": 2.2, "quest_only": True}),
    "Venture Enforcer": ("humanoid_warrior", [60, 60], "wm_venture_enforcer", [
        A("Wrench", "damage", 220),
        A("Blasting Cap", "damage", 160, 4, school="fire", is_aoe=True),
    ], {"quest_only": True}),
}

#: the harpies sit with the Quillboar Ground's plains beasts (h66 pairs about 0.3 deaths); the bosses are fitted with
#: their quest fights (tools/sim_quest_fight.py) and the Matriarch with the rare fit (tools/tune_mulgore.py --act6)
TUNE = {"Windfury Carrion": {"health": 1.6, "damage": 14.13}, "Windfury Shrieker": {"health": 1.6, "damage": 6.69},
        # the Matriarch: tune_mulgore --act6 fitted 9.26 at 75% for an item level 66 party; eased to the rares' ~82%
        "The Windfury Matriarch": {"health": 1.0, "damage": 8.7},
        # mq6_the_thing_under_baeldun (sim_quest_fight, 16 fights a point, 6 Dec 2026): at 16 and 20 an item level 66
        # party won 100% and fresh 60s 75%, at 22 and 26 they won 69% and 38%; at 19 and 23, 94% and 44%
        "The Thing Under Bael'dun": {"health": 1.1, "damage": 19.0}, "One of the Paid": {"health": 1.2, "damage": 23.0},
        # mq6_kill_gazzik: a choice's fight stays easy (Act 5's were 95%+); at 3 and 3, 100% and 90% fresh
        "Gazzik Sparkvein": {"health": 1.0, "damage": 3.0}, "Venture Enforcer": {"health": 1.2, "damage": 3.0}}

#: subzone -> creature weights
ENCOUNTERS = {
    "open_zone": {"Seam Hound": 2, "Penitent Brave": 2, "Patchwork Kodo": 2, "Boneknit Kodo": 2,
                  "Hollowed Plainstrider": 2, "Thornback Prairie Wolf": 2, "Splithorn Kodo": 1},
    "The East Road": {"Seam Hound": 2, "Penitent Brave": 2, "Hollowed Plainstrider": 2},
    "Windfury Ridge": {"Windfury Carrion": 4, "Windfury Shrieker": 3, "The Windfury Matriarch": 0},
    "Bael'dun Digsite": {"Pitborn Wretch": 3, "Pitborn Crawler": 3, "Unfinished Hulk": 1, "One of the Paid": 2},
    "The Ravaged Caravan": {"Seam Hound": 3, "Stitched Brute": 2},
    "Kodo Rock": {"Boneknit Kodo": 3, "Patchwork Kodo": 2, "Splithorn Kodo": 2},
    "Wildmane Water Well": {"Penitent Brave": 3, "Seam Hound": 1},
}
#: the goblins' yard and their mine are Gazzik's: nothing rolls there
SAFE = ("The Venture Co. Mine",)
#: the well is safe once the dead are cleared off it (mq6_wildmane_well)
SAFE_AFTER = {"Wildmane Water Well": "mq6_wildmane_well"}

#: ECLIPSE SCRAP: the barter shelves' currency (docs/mulgore_act6_plan.md)
SCRAP = {
    "name": "Eclipse Scrap", "material_type": "reagent", "profession": "trade_goods", "tier": "endgame",
    "description": "Twisted metal grown through with the eclipse's crimson, and a chip of pale crystal in it somewhere. "
                   "Gazzik sold it to the demons for three years. Now somebody in Bloodhoof buys it for something "
                   "better than safe passage.",
    "stack_limit": 500, "vendor_price": 0, "sell_price": 0, "icon_id": "eclipse_scrap",
}
SCRAP_CHANCE = 0.3
SCRAP_BOSS = 6


def _scrap(amount=1, chance=SCRAP_CHANCE):
    return {"item_id": "eclipse_scrap", "name": "Eclipse Scrap", "category": "material",
            "description": SCRAP["description"], "chance": chance, "amount": amount, "icon_id": "eclipse_scrap",
            "sell_price": 0}


def build():
    cpath = ROOT / "data/creatures/creatures.json"
    kpath = ROOT / "data/creatures/ability_kits.json"
    epath = ROOT / "data/creatures/encounters.json"
    dpath = ROOT / "data/creatures/quest_drops.json"
    mpath = ROOT / "data/gathering/materials.json"
    C = json.loads(cpath.read_text(encoding="utf-8"))
    K = json.loads(kpath.read_text(encoding="utf-8"))
    E = json.loads(epath.read_text(encoding="utf-8"))
    D = json.loads(dpath.read_text(encoding="utf-8"))
    Mt = json.loads(mpath.read_text(encoding="utf-8"))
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
    for sub in SAFE:
        t["subzones"][sub] = {"name": sub, "creatures": {}, "safe": True}
    E["zones"][ZONE] = t
    # the mine is a safe map: the goblins' and the miners'
    E["zones"][MINE] = {"name": MINE, "open_zone": {"name": MINE, "creatures": {}},
                        "subzones": {MINE: {"name": MINE, "creatures": {}, "safe": True}}}
    # every creature that walks Western Mulgore drops scrap; the bosses a handful
    walkers = {n for wts in ENCOUNTERS.values() for n in wts}
    drops = D["drops"]
    for n in walkers | set(CREATURES):
        rows = [r for r in drops.get(n, []) if r.get("item_id") != "eclipse_scrap"]
        is_boss = CREATURES.get(n, (None, None, None, None, {}))[4].get("is_boss")
        rows.append(_scrap(SCRAP_BOSS, 1.0) if is_boss else _scrap())
        drops[n] = rows
    Mt["materials"]["eclipse_scrap"] = SCRAP
    for p, d in ((cpath, C), (kpath, K), (epath, E), (dpath, D), (mpath, Mt)):
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(CREATURES)} creatures, {len(ENCOUNTERS) - 1} subzones -> {ZONE}; scrap on {len(walkers | set(CREATURES))}")


if __name__ == "__main__":
    sys.exit(build())
