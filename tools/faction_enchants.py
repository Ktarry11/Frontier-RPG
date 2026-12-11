"""
Every faction's shoulder inscriptions and leg wraps. Kyle, 11 Dec 2026: "Shoulder enchants and legs can be from rep,
one use items. All around similar strength. Blue at revered and purple at exhaulted", then "For ALL factions".

Each quartermaster sells ten scrolls at Revered (blue) and ten at Exalted (purple): five roles, on the shoulders and on
the legs. A scroll is used up when it's read onto the gear (world/enchanting.apply), and it needs the standing it's
sold at (world/rep_items.py).

ROLES, the same five for every faction, so no faction's are better and nobody is pigeonholed:
    Vengeance   attack power and stamina (every fighter, strength or agility)
    Discipline  spell power and intellect (casters)
    Faith       healing and mana per turn (healers)
    Warding     stamina and defense (tanks)
    Concord     attack power, spell power and stamina (the hybrids)
Only the name changes from faction to faction.

NUMBERS. The formula every enchantment is held to (tools/qa_enchanting.py): level 60 x 0.36 x 1.3 x the slot's share.
Shoulders keep their share of 0.5 (14 points); legs take 0.65 (18 points). The Exalted purple is 1.3 times the
Revered blue. Each role splits its points evenly over its stats.

The Argent Dawn's four classic inscriptions (tools/plaguelands_inscriptions.py) are its Revered Vengeance, Discipline,
Faith and Warding shoulders, restatted here to the same numbers. The Pale Flame keeps its four hybrids beside these.

    PYTHONPATH=. python3 tools/faction_enchants.py

install() is idempotent. plaguelands_inscriptions.install() calls it, so tools/build_enchanting.py and
tools/build_plaguelands_rewards.py keep these. The shelves are written by many builders; tools/qa_faction_enchants.py
(in the gate) fails if a rebuild drops them, and rerunning this puts them back.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENCH = ROOT / "data/enchanting/enchants.json"
MATS = ROOT / "data/gathering/materials.json"
FACS = ROOT / "data/factions/factions.json"

LEVEL = 60
SHARES = {"shoulder": 0.5, "legs": 0.65}
EPIC = 1.3
#: (slot, quality) -> price in copper. Legs carry more points than shoulders, so they cost a step more.
PRICE = {("shoulder", "rare"): 200000, ("shoulder", "epic"): 400000,     # 20 gold, 40 gold
         ("legs", "rare"): 250000, ("legs", "epic"): 500000}             # 25 gold, 50 gold
SELL = {"rare": 2500, "epic": 5000}

#: role -> (title word, {stat: share of the points}, hybrid)
ROLES = {
    "vengeance": ("Vengeance", {"attack_power": 0.5, "stamina": 0.5}, False),
    "discipline": ("Discipline", {"spell_power": 0.6, "intellect": 0.4}, False),
    "faith": ("Faith", {"healing_power": 0.6, "mp5": 0.4}, False),
    "warding": ("Warding", {"stamina": 0.5, "defense_rating": 0.5}, False),
    "concord": ("Concord", {"attack_power": 0.35, "spell_power": 0.35, "stamina": 0.3}, True),
}
#: faction -> the word its scrolls carry
WORDS = {
    "crimson_codex": "Crimson", "orgrimmar": "Orgrimmar", "darkspear_tribe": "Darkspear", "the_forsaken": "Forsaken",
    "steamwheedle_cartel": "Cartel", "thunder_bluff": "Earthmother", "booty_bay_authority": "Harbour",
    "the_ashclaim": "Ashclaim", "emerald_reclamation": "Emerald", "pale_flame": "Pale", "argent_dawn": "Argent",
    "timbermaw_hold": "Timbermaw", "sunreach_conclave": "Sunreach", "the_liquidators": "Liquidator",
    "cenarion_circle": "Cenarion", "the_wakened": "Wakened", "feathermoon_sentinels": "Feathermoon",
    "highbough_tribes": "Highbough", "aetherians": "Aetherian", "everlook": "Everlook", "unbroken_horn": "Unbroken",
    "thorium_brotherhood": "Thorium", "nine_banners": "Banner", "deepcallers": "Deepcaller", "oaren": "Oaren",
}
#: the Argent Dawn's existing scrolls stand in for these
ARGENT = {"vengeance": "inscription_argent_vengeance", "discipline": "inscription_argent_discipline",
          "faith": "inscription_argent_faith", "warding": "inscription_argent_warding"}
#: (slot, role) -> scroll icon (scrolls share icons, picked so the roles read apart)
ICONS = {
    ("shoulder", "vengeance"): "enchant_scroll_bracer_str_greater",
    ("shoulder", "discipline"): "enchant_scroll_bracer_int_greater",
    ("shoulder", "faith"): "enchant_scroll_bracer_heal_greater",
    ("shoulder", "warding"): "enchant_scroll_bracer_sta_greater",
    ("shoulder", "concord"): "enchant_scroll_bracer_valor_greater",
    ("legs", "vengeance"): "enchant_scroll_gloves_str_greater",
    ("legs", "discipline"): "enchant_scroll_gloves_sp_greater",
    ("legs", "faith"): "enchant_scroll_gloves_heal_greater",
    ("legs", "warding"): "enchant_scroll_boots_sta_greater",
    ("legs", "concord"): "enchant_scroll_gloves_battlemage_greater",
}


def _costs():
    import sys
    sys.path.insert(0, str(ROOT))
    from world.jewelcrafting import stat_costs
    return dict(stat_costs())


def stats_for(slot, role, quality, costs=None):
    """Whole-number stats worth the slot's points, split by the role's shares."""
    costs = costs or _costs()
    pts = LEVEL * 0.36 * 1.3 * SHARES[slot] * (EPIC if quality == "epic" else 1.0)
    return {k: max(1, round(pts * share / costs.get(k, 1.0))) for k, share in ROLES[role][1].items()}


def scroll_id(fid, slot, role, quality):
    if fid == "argent_dawn" and slot == "shoulder" and quality == "rare" and role in ARGENT:
        return ARGENT[role]
    base = "inscription" if slot == "shoulder" else "legwrap"
    return f"{base}_{fid}_{role}" + ("_greater" if quality == "epic" else "")


def scroll_name(fid, slot, role, quality):
    what = f"{WORDS[fid]} {ROLES[role][0]}"
    greater = "Greater " if quality == "epic" else ""
    return f"{greater}Inscription of {what}" if slot == "shoulder" else f"{greater}Runic Legwrap of {what}"


def rows():
    """[(faction, slot, role, quality, id)] for every scroll."""
    return [(fid, slot, role, q, scroll_id(fid, slot, role, q))
            for fid in WORDS for q in ("rare", "epic") for slot in SHARES for role in ROLES]


def shelf_ids(fid, tier):
    q = "rare" if tier == "revered" else "epic"
    return [scroll_id(fid, s, r, q) for s in SHARES for r in ROLES]


def install():
    """Upsert the groups, every faction's scrolls and their shelf entries. -> number of scrolls."""
    costs = _costs()
    d = json.loads(ENCH.read_text(encoding="utf-8"))
    d["groups"]["shoulder"] = {"label": "Shoulder", "share": SHARES["shoulder"]}
    d["groups"]["legs"] = {"label": "Legs", "share": SHARES["legs"]}
    md = json.loads(MATS.read_text(encoding="utf-8"))
    mats = md["materials"]
    fd = json.loads(FACS.read_text(encoding="utf-8"))
    n = 0
    for (fid, slot, role, q, sid) in rows():
        name = scroll_name(fid, slot, role, q)
        title, _shares, hybrid = ROLES[role]
        old = d["enchants"].get(sid) or {}
        d["enchants"][sid] = {
            "name": old.get("name") or name, "title": old.get("title") or f"{WORDS[fid]} {title}",
            "group": slot, "family": f"rep_{fid}_{slot}_{role}", "tier": 6 if q == "epic" else 5,
            "rank": 2 if q == "epic" else 1, "level": LEVEL, "skill": 1, "stats": stats_for(slot, role, q, costs),
            "hybrid": hybrid, "faction": fid, "quality": q}
        tier = "exalted" if q == "epic" else "revered"
        where = "shoulders" if slot == "shoulder" else "legs"
        f = fd["factions"][fid]
        mats[sid] = {"name": d["enchants"][sid]["name"], "material_type": "enchant_scroll",
                     "profession": "enchanting", "tier": "endgame", "rarity": q,
                     "description": f"{f['name']} sells this to those it holds {tier.title()}. Read it onto your "
                                    f"{where} with the Enchant button in your bags; the scroll is used up.",
                     "stack_limit": 20, "sell_price": SELL[q], "vendor_price": PRICE[(slot, q)],
                     "icon_id": ICONS[(slot, role)]}
        n += 1
    for fid in WORDS:
        stock = fd["factions"][fid].setdefault("rewards", {}).setdefault("vendor_stock", {})
        qm = next(iter(stock))
        for tier in ("revered", "exalted"):
            shelf = stock[qm].setdefault(tier, [])
            shelf += [i for i in shelf_ids(fid, tier) if i not in shelf]
    ENCH.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    MATS.write_text(json.dumps(md, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    FACS.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return n


if __name__ == "__main__":
    print(f"faction enchants: {install()} scrolls across {len(WORDS)} factions")
