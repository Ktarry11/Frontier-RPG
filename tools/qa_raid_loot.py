#!/usr/bin/env python3
"""Every raid's loot table, held to Kyle's rules (claude/raid_tier1_design.md).

    PYTHONPATH=. python3 tools/qa_raid_loot.py

Kyle, 13 Dec 2026: "About 12 drops per boss. About 1 trash epic per boss", "I don't want the same generic weapon or
armor over and over and over bro. We have over 90 specs", and "Keep in mind raids should feel rewarding and special."

For each data/loot/raid_*_loot.json:
  * each boss has 10 to 14 pieces, and the trash has about one epic a boss and a material
  * every name is its own, in the file and in the whole game's loot, and so is every flavour line
  * every piece is an epic on the item level curve (entities/item_budget, 0.9 to 1.1), with no stat under its floor
    (tools/build_epic_drops.drip_floor) and armour where its slot carries it
  * every one of the 11 gear niches (world/spec_gear_needs.niches) has a piece of its own armour and stat line
  * every proc names a chance and a cooldown and says what it does, with no flat number in its effect
  * the T1 tokens (Kyle, 13 Dec 2026): only each raid's last boss drops one, guaranteed, for one slot of its own, and no
    two raids share a slot ("One token drops from Tethys, one drops from final boss in celestial raid, one drops from
    last boss in underdark, then last 3 from fallen bluffs"); every other raid boss drops none
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def _all_names(skip):
    names = {}
    for path in (ROOT / "data/loot").glob("*.json"):
        if path == skip:
            continue
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        rows = doc.get("bosses", doc) if isinstance(doc, dict) else {}
        for _b, defs in rows.items():
            if isinstance(defs, list):
                for d in defs:
                    if isinstance(d, dict) and d.get("name"):
                        names[d["name"]] = path.name
    return names


def check(path):
    from entities.item_budget import budget_ratio
    from tools.build_epic_drops import drip_floor
    from world.spec_gear_needs import niches, wanted_stats
    bad = []
    doc = json.loads(path.read_text(encoding="utf-8"))
    bosses = {k: v for k, v in doc.items() if isinstance(v, list) and not k.startswith("_")}
    trash = doc.get("_trash_epics") or []
    if not bosses:
        return [f"{path.name}: no bosses"]
    two = _tier(path) == 2                       # tier 2's raids have fewer bosses, so each has more on it (tools/build_himmelhval_loot.py)
    low, high = (9, 14) if two and len(bosses) > 10 else (14, 26 if len(bosses) < 5 else 22) if two else (10, 14)          # the small one's four have more each, and the large one has a boss for each king
    for boss, defs in bosses.items():
        if not low <= len(defs) <= high:
            bad.append(f"{path.name}: {boss} has {len(defs)} pieces (about {(low + high) // 2})")
    if not 1 <= len(trash) <= len(bosses) * (2 if two else 1) + 1:
        bad.append(f"{path.name}: {len(trash)} trash epics for {len(bosses)} bosses (about one a boss)")
    if not (doc.get("_material") or {}).get("item_id"):
        bad.append(f"{path.name}: no raid material")
    items = [d for v in bosses.values() for d in v] + trash
    elsewhere = _all_names(path)
    seen, lines = set(), set()
    for d in items:
        n = d.get("name", "?")
        if n in seen:
            bad.append(f"{path.name}: two pieces named {n}")
        if n in elsewhere:
            bad.append(f"{path.name}: {n} is already in {elsewhere[n]}")
        seen.add(n)
        fl = d.get("flavor_text", "")
        if not fl or fl in lines:
            bad.append(f"{path.name}: {n} has no flavour line of its own")
        lines.add(fl)
        if d.get("rarity") != "epic":
            bad.append(f"{path.name}: {n} isn't an epic")
        r = budget_ratio(d)
        if r is None or not 0.9 <= r <= 1.1:
            bad.append(f"{path.name}: {n} is off the item curve ({r})")
        for g in ("primary_stats", "secondary_stats"):
            for st, v in (d.get(g) or {}).items():
                if 0 < v < drip_floor(st, d.get("item_level", 0)):
                    bad.append(f"{path.name}: {n} has a drip of {v} {st}")
        if d.get("armor_type") not in (None, "accessory") and d.get("slot") != "back" and not d.get("armor_value"):
            bad.append(f"{path.name}: {n} has no armour")
        proc = d.get("proc")
        if proc:
            eff = proc.get("apply_effect") or {}
            if not proc.get("chance") or not proc.get("icd") or not proc.get("describe"):
                bad.append(f"{path.name}: {n}'s proc needs a chance, a cooldown and a description")
            # Grows with gear (Kyle: "236 arcane on ilvl 69 is basically the same shit wow fell into"): a percentage
            # buff, or an effect that scales with the blow, the heal, the health or the caster's power (a shield, a
            # splash, a free attack, a leech, mana back, a damage or heal over time that grows with power). Never a
            # flat number of damage, healing or a stat.
            mods = eff.get("stat_mods") or {}
            scaling = any(proc.get(k) for k in ("shield_pct", "splash_damage", "splash_heal", "extra_attack",
                                                 "leech_pct", "smart_heal_pct")) \
                or (proc.get("grant_resource") or {}).get("pct_max") \
                or eff.get("absorb_pct_max_health") or eff.get("power_coef") or eff.get("heal_power_coef")
            if proc.get("damage_flat") or proc.get("heal_flat") or eff.get("potency") or eff.get("heal_total") \
                    or any(not k.endswith("_pct") for k in mods) or not (mods or scaling):
                bad.append(f"{path.name}: {n}'s proc should grow with gear, not be a flat number")
            txt = proc.get("describe") or ""
            if "%" not in txt or "turn" not in txt:
                bad.append(f"{path.name}: {n}'s proc text should give its chance and its cooldown")
    boss_items = [d for v in bosses.values() for d in v]
    for (arm, tpl), _specs in niches().items():
        if not any(d.get("armor_type") == arm and d.get("stat_template") == tpl and d.get("slot") != "back"
                   for d in boss_items):
            bad.append(f"{path.name}: nothing for the {arm} {tpl} specs ({wanted_stats(tpl)[0]})")
    tok = json.loads((ROOT / "data/items/set_tokens.json").read_text(encoding="utf-8"))["bosses"]
    last = _token_bosses(path)
    for boss in bosses:
        spec = tok.get(boss) or {}
        if boss in last:
            if spec.get("tier") != f"T{_tier(path)}" or len(spec.get("slots") or []) != 1 or not spec.get("guaranteed"):
                bad.append(f"{path.name}: {boss}, the last boss, should carry one guaranteed token slot of its own tier")
        elif spec:
            bad.append(f"{path.name}: {boss} carries a token, and only the raid's last boss should")
    return bad


def _tier(path):
    from world import raid
    return next((r.get("tier", 1) for r in raid.raids().values() if str(r.get("loot", "")).endswith(path.name)), 1)


def _token_bosses(path):
    """Who carries this raid's T1 tokens: its last boss, or the ones raids.json names (the Fallen Bluff has three)."""
    raids = json.loads((ROOT / "data/raids/raids.json").read_text(encoding="utf-8"))["raids"]
    for r in raids.values():
        if Path(r.get("loot", "")).name == path.name and r.get("bosses"):
            return r.get("token_bosses") or r["bosses"][-1:]
    return []


def findings():
    bad = []
    files = sorted((ROOT / "data/loot").glob("raid_*_loot.json"))
    for path in files:
        bad += check(path)
    # each raid's last boss drops a T1 token every kill, and nobody else in a raid drops one
    from world import set_tokens
    import random
    slots_seen = {}
    tok = json.loads((ROOT / "data/items/set_tokens.json").read_text(encoding="utf-8"))["bosses"]
    for path in files:
        doc = json.loads(path.read_text(encoding="utf-8"))
        last = _token_bosses(path)
        for boss in (k for k, v in doc.items() if isinstance(v, list) and not k.startswith("_")):
            for seed in range(6):
                got = set_tokens.roll(boss, random.Random(seed))
                if boss in last and (len(got) != 1 or not got[0]["item_id"].startswith(f"t{_tier(path)}_token_")):
                    bad.append(f"{boss} rolled {got and got[0]['item_id']}, not a token of its own tier")
                    break
                if boss not in last and got:
                    bad.append(f"{boss} dropped {got[0]['item_id']}, and only the raid's last boss should")
                    break
            if boss in last:
                for sl in (f"T{_tier(path)} {x}" for x in (tok.get(boss) or {}).get("slots") or []):
                    if sl in slots_seen:
                        bad.append(f"{boss} and {slots_seen[sl]} both carry the {sl} token")
                    slots_seen[sl] = boss
    return bad


if __name__ == "__main__":
    out = findings()
    for b in out:
        print("FAIL", b)
    print("raid loot:", "OK" if not out else f"{len(out)} problems")
    sys.exit(1 if out else 0)
