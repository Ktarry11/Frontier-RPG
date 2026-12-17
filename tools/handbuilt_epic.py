"""
One hand-built epic from a row: its own stat mix (shares of the budget, each stat bought at its own price), an
optional proc, flat flavour resistances, fitted to the item curve. Shared by tools/build_leviathan_raids.py and
tools/build_world_epics.py.

A row is (name, slot, kind, type, identity for the base, flavour, mix, proc or None). The identity only gives the
base (armour, weapon damage, icon); the mix replaces its stat line. A resistance in the mix is a flat number charged
RES_PRICE a point out of the item's other stats (the curve itself doesn't price resistances).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

A, W = "armor", "weapon"
#: an item with a proc keeps this share of its stat line (the proc is the rest)
PROC_TAKES = 0.9
#: what a flat point of resistance costs a piece out of the rest of its stats
RES_PRICE = 1.5


def buff(eid, name, trig, chance, icd, stats, turns=3):
    """A proc that puts a buff on the wearer."""
    return {"trigger": trig, "chance": chance, "icd": icd,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns,
                             "stat_mods": stats, "on_target": False}}


def template(mix):
    """The stat family a piece's own mix leans toward, so its sockets and socket bonus suit it: healing first, then
    hybrids, caster, agility, strength; a stamina piece with no main stat takes the stamina bonus."""
    g = mix.get
    if g("healing_power") or g("mp5") or g("spirit", 0) >= .2 and not g("strength"):
        return "spi_healer"
    caster = g("intellect", 0) + sum(v for k, v in mix.items() if k.endswith("spell_power"))
    if g("strength") and g("intellect"):
        return "str_int_hybrid"
    if g("agility") and g("intellect", 0) >= .2:
        return "agi_int_hybrid"
    if caster >= max(g("agility", 0), g("strength", 0), .01):
        return "int_caster"
    if g("agility"):
        return "agi_physical"
    if g("strength"):
        return "str_physical"
    return "str_int_hybrid" if g("stamina") else "str_physical"


_READY = []


def _ready():
    if not _READY:
        import build_crafted_gear as C
        from crafted_icon_palette import Picker
        C.PICKER = Picker()
        _READY.append(True)


def make(row, ilvl, prefix, bad, names, required_level=None):
    """The item dict for one row, or None (with the reason in `bad`)."""
    import build_faction_rewards as BFR
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve, PRIMARY
    from tools.build_return_voyage_content import kit_slug
    from world import jewelcrafting as J
    _ready()
    name, slot, kind, typ, ident, flavour, mix, proc = row
    if name in names:
        bad.append(f"{name}: twice")
    names.add(name)
    iid = prefix + kit_slug(name)
    d, b = BFR.author_unique(iid, name, slot, kind, typ, ident, ilvl, "epic", flavour, 0)
    bad += [f"{name}: {x}" for x in b]
    for k in ("price", "faction"):
        d.pop(k, None)
    d["item_id"] = iid
    d["flavor_text"] = flavour
    d["sell_price"] = max(d.get("sell_price", 0), ilvl * 80)
    if required_level:
        d["required_level"] = required_level
    costs = J.stat_costs()
    res = {k: v for k, v in mix.items() if k.endswith("_resistance")}
    shares = {k: v for k, v in mix.items() if k not in res}
    bad += [f"{name}: no price for {k}" for k in shares if k not in costs]
    if abs(sum(shares.values()) - 1.0) > 0.01:
        bad.append(f"{name}: the mix comes to {sum(shares.values()):.2f}")
    d["primary_stats"] = {k: 100 * v / costs[k] for k, v in shares.items() if k in PRIMARY}
    d["secondary_stats"] = {k: 100 * v / costs[k] for k, v in shares.items() if k not in PRIMARY}
    if proc:
        d["proc"] = dict(proc)
    d["stat_template"] = template(shares)
    unclash(d)
    fit_to_curve(d, PROC_TAKES if proc else 1.0)
    full = sum(v * costs.get(k, 1.0) for g in ("primary_stats", "secondary_stats") for k, v in d[g].items())
    taken = sum(n * RES_PRICE for n in res.values())
    if taken > 0.3 * full:
        bad.append(f"{name}: its resistances take {taken / full:.0%} of the budget")
    f = (full - taken) / full
    for grp in ("primary_stats", "secondary_stats"):
        d[grp] = {k: v * f for k, v in d[grp].items()}
    d["secondary_stats"].update(res)
    for grp in ("primary_stats", "secondary_stats"):
        d[grp] = {k: int(round(v)) for k, v in d[grp].items()}
    return d


# ---- icons (Kyle, 11 Dec 2026: "epics dont need unique icons....too many icons", "just minimize overlap")

def _icon_key(o):
    """What an icon has to fit: a weapon's type in any hand, armour's slot and type, an accessory's slot."""
    if o.get("weapon_type"):
        return ("weapon", o["weapon_type"])
    return (o.get("slot"), o.get("armor_type") or "accessory")


def assign_icons(items, own_prefix, keep=None):
    """Give each built item the least-used icon among those the game already draws for its slot and type, none twice
    in this batch. Usage is counted over every item in data/ except this builder's own (`own_prefix`), so the other
    hand-built epics count too. Deterministic: ties go by a hash of the item's name.

    `keep` (name -> icon): an item keeps the icon it already has while at most one other item draws it. Without this, every new
    item anywhere moved some of these onto another icon on the next rebuild (17 Dec 2026: ten world epics drifted
    onto crafted epics' art and undid a QA sweep's picks)."""
    import collections
    import json
    import zlib
    use = collections.Counter()
    pool = collections.defaultdict(set)

    def walk(o):
        if isinstance(o, dict):
            ic = o.get("icon_id")
            if isinstance(ic, str) and ic.startswith("gear_") and o.get("name") and o.get("slot"):
                pool[_icon_key(o)].add(ic)
                if not str(o.get("item_id", "")).startswith(own_prefix):
                    use[ic] += 1
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in sorted((ROOT / "data").rglob("*.json")):
        try:
            walk(json.loads(f.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            pass
    taken = set()
    for it in items:
        mine = (keep or {}).get(it["name"])
        if mine and use[mine] <= 1 and mine not in taken:      # two may share, never three (qa_epic_drops)
            it["icon_id"] = mine
            taken.add(mine)
            use[mine] += 1
            continue
        cands = [c for c in pool.get(_icon_key(it), ()) if c not in taken] or [it.get("icon_id")]
        best = min(cands, key=lambda c: (use[c], zlib.crc32(f"{it['name']}|{c}".encode())))
        it["icon_id"] = best
        taken.add(best)
        use[best] += 1
    return items
