#!/usr/bin/env python3
"""Crafted gear sets, 20-60: three or four pieces from one material, never for one class.

    PYTHONPATH=. python3 tools/build_crafted_sets.py

Kyle, 11 Dec 2026: "we can have set bonuses up to 3 or 4 crafted. That's actually fine. But not class specific
ever", after "one cloth type will favor, for example, healing but not 100% pigeon hole it", then "You can work in
older crafting too across the 20-60 bro".

NO NEW ITEMS. Crafting already makes each material into pieces for several roles (a bolt of mageweave makes a
healer's robe and a caster's gloves). A set is three or four pieces that share an ARMOUR TYPE, a MATERIAL and a
ROLE, in different slots, made within a few levels of each other: a crafter who levels through one material can
dress in its set. The role is a direction for the bonus, not a class: a healer's set suits a priest, a druid, a
shaman or a paladin in that armour, and its proc fires on any heal.

Bonuses scale with the set's level:
  2 pieces   a stat in the set's lean
  3 pieces   a proc (3-piece sets) / a second stat (4-piece sets)
  4 pieces   a proc
The procs are the shapes the Frontier jewellery sets already run (data/items/heroic_rewards.json "sets"), with
smaller numbers: a crafted set is a step under a heroic one.

Writes data/items/crafted_sets.json (read by world/gear_sets.py beside the jewellery sets) and stamps "set_id" on
each piece's recipe output (world/crafted_items.build puts it on the item).
"""
import glob
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
OUT = ROOT / "data/items/crafted_sets.json"
LO, HI = 20, 60
WINDOW = 8            # the pieces of one set are made within this many levels of each other
BAND = 10             # at most one set per material, armour type and role in each ten levels
JEWEL = {"neck", "ring", "finger", "trinket", "back"}
TANK = {"tank", "tank_any", "shield_tank", "bulwark", "warden", "tank_weapon", "bear", "bear_weapon"}

SUFFIX = {"caster": "Regalia", "healer": "Raiment", "agility": "Harness", "strength": "Battlegear",
          "tank": "Bulwark", "agi_hybrid": "Garb", "str_hybrid": "Warplate"}


def role_of(ident, template):
    if ident in TANK:
        return "tank"
    return {"int_caster": "caster", "spi_healer": "healer", "agi_physical": "agility", "agi_int_hybrid": "agi_hybrid",
            "str_physical": "strength", "str_int_hybrid": "str_hybrid"}.get(template)


def stats_bonus(role, lvl, second=False):
    k = lvl / 60.0
    if role == "caster":
        return {"crit_chance_spell": round(14 * k)} if second else {"spell_power": round(32 * k)}
    if role == "healer":
        return {"mp5": max(2, round(6 * k))} if second else {"healing_power": round(56 * k)}
    if role in ("agility", "strength"):
        return {"hit_rating": round(12 * k)} if second else {"attack_power": round(56 * k)}
    if role == "tank":
        return {"defense_rating": round(12 * k)} if second else {"stamina": round(24 * k)}
    if role == "agi_hybrid":
        return {"intellect": round(12 * k)} if second else {"attack_power": round(40 * k)}
    return {"intellect": round(12 * k)} if second else {"attack_power": round(40 * k)}


def proc(role, lvl, sid, name):
    k = lvl / 60.0
    eff = f"cs_{sid}"
    if role == "caster":
        n = round(60 * k)
        return {"trigger": "on_damage_cast", "chance": 8, "icd": 4, "damage_flat": n, "school": "arcane",
                "describe": f"Your damaging spells have a chance to loose a spark of {name} for {n} arcane damage."}
    if role == "healer":
        return {"trigger": "on_heal_cast", "chance": 10, "icd": 3, "splash_heal": {"pct": 0.2, "max_targets": 1},
                "describe": "Your heals have a chance to wash over one other ally for 20% as much."}
    if role == "agility":
        return {"trigger": "on_crit", "chance": 10, "icd": 5, "extra_attack": True,
                "describe": "Your critical strikes have a chance to grant a free attack at once."}
    if role == "strength":
        p = round(16 * k)
        return {"trigger": "on_weapon_swing", "chance": 10, "icd": 3,
                "apply_effect": {"effect_id": eff, "name": "Deep Cut", "effect_type": "dot", "duration": 3,
                                 "potency": p, "damage_school": "physical", "power_coef": 0.2, "on_target": True},
                "describe": "Your attacks have a chance to open a wound that bleeds for 3 turns."}
    if role == "tank":
        h = round(44 * k)
        return {"trigger": "on_dodge", "chance": 25, "icd": 3, "heal_flat": h,
                "describe": f"When you dodge, you have a chance to shake it off and heal for {h}."}
    return {"trigger": "on_damage_cast", "chance": 10, "icd": 3, "smart_heal_pct": 20,
            "describe": "Your attacks have a chance to heal your most wounded ally for 20% of the damage they deal."}


def mat_word(mid, mats):
    base = re.sub(r"^(bolt|bar|leather|cloth|plank|hide)_", "", mid)
    return " ".join(w.capitalize() for w in base.split("_"))


def recipes():
    import build_crafted_gear as C
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    docs, rows = {}, []
    for p in sorted(glob.glob(str(ROOT / "data/**/recipes.json"), recursive=True)):
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        docs[p] = d
        profs = d["professions"] if "professions" in d else {Path(p).parent.name: d}
        for trade, book in profs.items():
            for rid, r in (book.get("recipes") or {}).items():
                o = r.get("output") or {}
                it = o.get("item") or {}
                if o.get("kind") != "armor" or not o.get("armor_type") or o.get("slot") in JEWEL or not it:
                    continue
                lvl = it.get("required_level") or o.get("required_level") or 0
                if not LO <= lvl <= HI:
                    continue
                ins = r.get("inputs") or {}
                base = [m for m in ins if m.startswith(("bolt_", "bar_", "leather_", "cloth_"))]
                if not base:
                    continue
                mat = max(base, key=lambda m: ins[m])
                ident = it.get("identity") or o.get("identity")      # the item it makes, not the label
                role = role_of(ident, (C.IDENTITIES.get(ident) or (0, it.get("stat_template") or ""))[1])
                name = r.get("name") or it.get("name") or ""
                # one look: the pieces share a name ("Duskfang Boots", "Duskfang Pants"), one rarity, and a crafter
                # can learn them (a heroic-only pattern is a reward, not a path)
                if role and r.get("source") != "heroic" and (it.get("item_level") or 0) <= 70:
                    rows.append(dict(p=p, trade=trade, rid=rid, r=r, name=name, stem=name.split()[0].replace("'s", ""),
                                     rarity=it.get("rarity"),
                                     slot=o["slot"], arm=o["armor_type"], lvl=lvl, mat=mat, role=role))
    return docs, rows, mats


# caster and healer never share a set (Kyle, 11 Dec 2026, on a shadow robe in a healing set: "Bro....")
FAMILY = {"caster": "caster", "healer": "healer", "agility": "agility", "agi_hybrid": "agility",
          "strength": "strength", "str_hybrid": "strength", "tank": "tank"}
#: the other side of a family, for a mixed set's second bonus (Kyle: "favor... but not 100% pigeon hole it")
OTHER = {"caster": "healer", "healer": "caster", "agility": "agi_hybrid", "agi_hybrid": "agility",
         "strength": "str_hybrid", "str_hybrid": "strength"}


def pick(group):
    """The best three or four pieces in distinct slots within WINDOW levels: four beats three, then the
    tighter level spread."""
    best = None
    for start in sorted({g["lvl"] for g in group}):
        win = [g for g in group if start <= g["lvl"] < start + WINDOW]
        by_slot = {}
        for g in sorted(win, key=lambda g: (g["lvl"], g["rid"])):
            if g["slot"] not in by_slot and g["name"] not in {x["name"] for x in by_slot.values()}:
                by_slot[g["slot"]] = g
        pieces = list(by_slot.values())[:4]
        if len(pieces) < 3:
            continue
        spread = max(x["lvl"] for x in pieces) - min(x["lvl"] for x in pieces)
        score = (len(pieces), -spread, -start)
        if best is None or score > best[0]:
            best = (score, pieces)
    return best[1] if best else None


def main():
    docs, rows, mats = recipes()
    # take every crafted set off every recipe first, so a rerun picks afresh
    for d in docs.values():
        profs = d["professions"] if "professions" in d else {"_": d}
        for book in profs.values():
            for r in (book.get("recipes") or {}).values():
                o = r.get("output") or {}
                o.pop("set_id", None)
                (o.get("item") or {}).pop("set_id", None)
    groups = defaultdict(list)
    for g in rows:
        groups[(g["arm"], g["stem"], FAMILY[g["role"]], g["rarity"], g["stem"])].append(g)
    sets, names = {}, set()
    chosen = []
    for (arm, mat, fam, _rar, stem), group in sorted(groups.items()):
        left = list(group)
        while True:
            pieces = pick(left)
            if not pieces:
                break
            chosen.append((arm, mat, stem, pieces))
            ids = {x["rid"] for x in pieces}
            left = [x for x in left if x["rid"] not in ids]
    for arm, mat, stem, pieces in chosen:
        roles = [x["role"] for x in pieces]
        role = max(set(roles), key=roles.count)
        mixed = len(set(roles)) > 1
        band = max(x["lvl"] for x in pieces) // BAND
        lvl = max(x["lvl"] for x in pieces)
        sid = re.sub(r"[^a-z0-9]+", "_", f"craft_{stem}_{role}_{band}".lower()).strip("_")
        base_sid, k = sid, 2
        while sid in sets:
            sid, k = f"{base_sid}_{k}", k + 1
        # named for the word its pieces share ("Moonshadow Robe", "Moonshadow Circlet" -> Moonshadow), else the material
        split = [x["name"].split() for x in pieces]
        common = []
        for ws in zip(*split):
            if len(set(ws)) != 1:
                break
            common.append(ws[0])
        lead = " ".join(common) or stem
        name = f"{lead} {SUFFIX[role]}"
        if name in names:        # a second set of the same look takes the other word for it
            alt = {"Regalia": "Vestments", "Raiment": "Vestments", "Harness": "Gear", "Battlegear": "Warplate",
                   "Bulwark": "Wardplate", "Garb": "Gear", "Warplate": "Battlegear"}[SUFFIX[role]]
            name = f"{lead} {alt}"
        k = 2
        while name in names:
            name, k = f"{lead} {alt} {'II III IV V'.split()[k - 2]}", k + 1
        names.add(name)
        n = len(pieces)
        bonuses = {"2": {"stats": stats_bonus(role, lvl)}}
        if n == 4:
            # a mixed set's middle bonus leans the other way: a healer's set that also feeds a caster
            bonuses["3"] = {"stats": stats_bonus(OTHER[role], lvl) if mixed and role in ("caster", "healer")
                            else stats_bonus(role, lvl, second=True)}
        elif mixed and role in ("caster", "healer"):
            bonuses["2"]["stats"].update(stats_bonus(OTHER[role], lvl // 2))
        bonuses[str(n)] = {"proc": proc(role, lvl, sid, mat_word(mat, mats))}
        sets[sid] = {"name": name, "crafted": True, "armor_type": arm, "material": mat, "lean": role,
                     "required_level": lvl, "pieces": {x["slot"]: x["name"] for x in pieces}, "bonuses": bonuses,
                     "recipes": {x["slot"]: x["rid"] for x in pieces},
                     "roles": {x["slot"]: x["role"] for x in pieces}}
        for x in pieces:
            o = x["r"]["output"]
            o["set_id"] = sid
            o["item"]["set_id"] = sid
    for p, d in docs.items():
        Path(p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    OUT.write_text(json.dumps({"_doc": __doc__.strip().splitlines()[0] + " Built by tools/build_crafted_sets.py.",
                               "sets": sets}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    by = defaultdict(int)
    for s in sets.values():
        by[s["armor_type"]] += 1
    print(f"{len(sets)} crafted sets ({dict(by)}), "
          f"{sum(len(s['pieces']) for s in sets.values())} pieces; "
          f"4-piece {sum(1 for s in sets.values() if len(s['pieces']) == 4)}")


if __name__ == "__main__":
    main()
