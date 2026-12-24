#!/usr/bin/env python3
"""Something to craft for every spec, in every slot, at every level. Idempotent.

    PYTHONPATH=. python3 tools/build_crafting_fill.py            # check
    PYTHONPATH=. python3 tools/build_crafting_fill.py --write

Kyle, 23 Dec 2026: "I think we need to flesh out crafting from 1-325", on top of the standing vision that crafting is "a full
gearing path from 1 to 60 just like dungeons and the open world". tools/audit_crafting_path.py counts it: for each kind of
armour and each job, can a crafter make a piece for that slot in that stretch of levels. Before this a leather healer could
fill 64% of their slots and a Paladin 55%. There were no necks, rings or cloaks for half the game, no fist weapons or two-handed
maces a smith could make below 40, and hardly a tank's piece before 50.

The pieces are in tools/crafting_fill/rows_*.txt, every name and line written by hand, a line a piece under a heading:

    @ 21-30 leather spi_healer            the levels, what it's made of ("any" for necks, rings, cloaks, trinkets), whose it is
    chest healer | Grove-Tender's Coat | It has inside pockets for seedlings.
    trinket hunter ^zap | ...              ^ is the kind of proc it has, PROCS below

What a piece costs and the skill it takes come from its neighbours in the same trade: the recipe nearest in skill, made of the
metal, cloth or stone its name says. About half are taught by the trainer and the rest are found (Kyle, 12 Dec 2026:
"patterns spread across sources"). Up to 20 they're green, from 31 they're blue, and between the two it's both.
"""
import json
import os
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import build_sea_recipes as SR  # noqa: E402

PREFIX = "fill_"
BANDS = {"1-10": (4, 6, 8, 9), "11-20": (12, 14, 16, 18, 19), "21-30": (22, 24, 26, 28, 29), "31-40": (32, 34, 36, 38, 39),
         "41-50": (42, 44, 46, 48, 49), "51-59": (52, 54, 56, 57, 58), "60-60": (60,)}
WEAPONS = {"axe_1h", "axe_2h", "sword_1h", "sword_2h", "mace_1h", "mace_2h", "dagger", "fist_weapon", "polearm", "idol", "totem", "libram"}
#: a word in a name -> what its recipe has to have in it
SAYS = {"Copper": "copper", "Bronze": "bronze", "Iron": "iron", "Steel": "steel", "Mithril": "mithril", "Thorium": "thorium", "Silver": "silver",
        "Gold": "gold", "Golden": "gold", "Goldlink": "gold", "Linen": "linen", "Woollen": "wool", "Silk": "silk", "Silkweft": "silk",
        "Mageweave": "mageweave", "Runecloth": "runecloth"}


def stuff(want):
    """The material itself, by the word in the name: a bolt for a weave, a bar for a metal."""
    return f"{'bolt' if want in ('linen', 'wool', 'silk', 'mageweave', 'runecloth') else 'bar'}_{want}"


def procs(kind, n, name):
    """The proc a trinket or a relic has at level n. The numbers follow the ones crafted trinkets already carry."""
    eid = PREFIX + re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")

    def buff(trigger, chance, icd, mods, words, **extra):
        return {"trigger": trigger, "chance": chance, "icd": icd,
                "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": 3, "stat_mods": mods, "on_target": False, **extra},
                "describe": f"{words} Can't happen again for {icd} turns."}
    hit = max(8, round(n * 2.3))
    if kind == "zap":
        return {"trigger": "on_weapon_swing", "chance": 12, "icd": 3, "damage_flat": hit, "school": "nature", "power": "attack",
                "describe": f"Your attacks have a 12% chance to strike for {hit} Nature damage. Can't happen again for 3 turns."}
    if kind == "smite":
        return {"trigger": "on_weapon_swing", "chance": 12, "icd": 3, "damage_flat": hit, "school": "holy", "power": "attack",
                "describe": f"Your attacks have a 12% chance to strike for {hit} Holy damage. Can't happen again for 3 turns."}
    if kind in ("spark", "bolt"):
        school = "arcane" if kind == "spark" else "nature"
        return {"trigger": "on_damage_cast", "chance": 10, "icd": 4, "damage_flat": hit, "school": school,
                "describe": f"Your damaging spells have a 10% chance to strike for {hit} {school.title()} damage. Can't happen again for 4 turns."}
    if kind in ("mend", "mana"):
        back = max(8, round(n * 1.5))
        heal = kind == "mend"
        return {"trigger": "on_heal_cast" if heal else "on_weapon_swing", "chance": 12, "icd": 4, "grant_resource": {"resource": "mana", "amount": back},
                "describe": f"Your {'heals' if heal else 'attacks'} have a 12% chance to restore {back} Mana. Can't happen again for 4 turns."}
    if kind == "bloom":
        v = max(5, round(n * .9))
        return buff("on_heal_cast", 12, 4, {"healing_power": v}, f"Your heals have a 12% chance to raise your Healing Power by {v} for 3 turns.")
    if kind == "power":
        v = max(5, round(n * .7))
        return buff("on_damage_cast", 10, 5, {"spell_power": v}, f"Your damaging spells have a 10% chance to raise your Spell Power by {v} for 3 turns.")
    if kind == "fury":
        v = max(6, round(n * 1.1))
        return buff("on_crit", 15, 4, {"attack_power": v}, f"Your critical strikes have a 15% chance to raise your Attack Power by {v} for 3 turns.")
    if kind == "eye":
        return buff("on_crit", 15, 5, {"damage_dealt_pct": 5}, "Your critical strikes have a 15% chance to raise your damage by 5% for 3 turns.")
    if kind in ("ward", "guard"):
        pct = 5 if kind == "ward" else 6
        return buff("on_damage_taken", 10, 5, {}, f"When you're struck you have a 10% chance to absorb {pct}% of your maximum health for 3 turns.",
                    absorb_pct_max_health=pct / 100)
    raise SystemExit(f"no proc called {kind}")


def rows():
    """(band, made of, slot, weapon type, identity, proc, name, flavour, its place in its heading)"""
    out = []
    for p in sorted((ROOT / "tools/crafting_fill").glob("rows_*.txt")):
        band = made = None
        for ln in p.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            if ln.startswith("@"):
                bits = ln[1:].split()
                band, made, n = bits[0], bits[1], 0
                continue
            what, name, flavour = (x.strip() for x in ln.split("|"))
            bits = what.split()
            proc = bits.pop()[1:] if bits[-1].startswith("^") else None
            if made == "weapon":
                typ, ident = bits
                slot = "ranged" if typ in ("idol", "totem", "libram") else "main_hand"
                out.append((band, None, slot, typ, ident, proc, name, flavour, n))
            elif made == "armour":
                out.append((band, bits[0], bits[1], None, bits[2], proc, name, flavour, n))
            else:
                slot = "ring" if bits[0] == "finger" else bits[0]
                arm = {"back": "cloth", "neck": None, "ring": None, "trinket": None}.get(slot, made)
                out.append((band, arm, slot, None, bits[1], proc, name, flavour, n))
            n += 1
    return out


def trade_of(slot, arm, typ, ident, name):
    if typ in ("idol", "totem", "libram"):
        return "woodworking"
    if typ:
        return "blacksmithing"
    if slot in ("neck", "ring"):
        return "jewelcrafting"
    if slot == "trinket":
        clock = ("Static", "Fork", "Clockwork", "Spyglass", "Dice", "Storm", "Horseshoe", "Spearhead", "Shoe", "Shield-Boss", "Lodestone", "Bell")
        return "engineering" if any(w in name for w in clock) else ("jewelcrafting" if any(w in name for w in ("Stone", "Agate", "Shard", "Ember")) else "woodworking")
    if arm == "cloth":
        return "tailoring"
    if arm == "leather":
        return "leatherworking"
    if arm == "plate":
        return "blacksmithing"
    # mail: a smith's if it's named for a metal or it's a tank's or a fighter's, a leatherworker's otherwise
    from build_crafted_gear import IDENTITIES
    metal = any(re.search(rf"\b{w}\b", name) for w in SAYS)
    return "blacksmithing" if metal or IDENTITIES[ident][1] in ("str_physical",) else "leatherworking"


def neighbours():
    """trade -> [(skill, recipe)] of the gear every trade already makes, this tool's own left out"""
    out = {}
    docs = {}
    for p in sorted((ROOT / "data").glob("*/recipes.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        docs[p] = d
        for trade, book in (d["professions"].items() if "professions" in d else [(p.parent.name, d)]):
            for rid, r in (book.get("recipes") or {}).items():
                it = (r.get("output") or {}).get("item")
                if isinstance(it, dict) and it.get("slot") and not rid.startswith((PREFIX, "secret_", "rep_", "fb_")) and not r.get("sea") \
                        and r.get("source", "trainer") in ("trainer", "vendor", "drop"):
                    out.setdefault(trade, []).append((int(r.get("skill_required") or 0), r))
    return docs, out


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from curve_pass import fix_armour
    from entities.item_budget import fit_to_curve
    from entities.boss_loot import resolve_icon
    from tools.reward_icons import own_icon, unclash
    C.PICKER = Picker()
    docs, near = neighbours()
    picks = SR.load("data/items/crafted_icons.json")
    taken, lines, drawn = set(), {}, {}
    for p, d in docs.items():
        for book in (d["professions"].values() if "professions" in d else [d]):
            for rid in [r for r in (book.get("recipes") or {}) if r.startswith(PREFIX)]:
                del book["recipes"][rid]
            for rid, r in (book.get("recipes") or {}).items():
                taken.add(r.get("name"))
                it = (r.get("output") or {}).get("item")
                if isinstance(it, dict) and it.get("slot"):
                    lines.setdefault(sig(it), it["name"])
                    drawn.setdefault(it["name"].split()[0].lower(), set()).add(it.get("icon_id"))
    for p in list((ROOT / "data/loot").glob("*.json")) + [ROOT / "data/items/faction_rewards.json"]:
        taken |= set(re.findall(r'"name": "([^"]+)"', p.read_text(encoding="utf-8")))
    bad, n, by, clash = [], 0, {}, []
    for (band, arm, slot, typ, ident, proc, name, flavour, k) in rows():
        if name in taken:
            bad.append(f"{name}: there's one of those already")
        taken.add(name)
        seed = zlib.crc32(name.encode())
        spread = BANDS[band]
        trade = trade_of(slot, arm, typ, ident, name)
        rid = PREFIX + re.sub(r"[^a-z0-9]+", "_", name.lower().replace("'", "")).strip("_")
        if (slot == "trinket" or typ in ("idol", "totem", "libram")) and not proc:
            bad.append(f"{name}: a trinket or a relic has to do something")
        made = None
        for turn in range(len(spread) * 2):                       # nobody else's stat line: move a level if it is
            lv = spread[(k + seed + turn) % len(spread)]
            rare = lv >= 31 or (lv >= 21 and seed % 2 == 0)
            out = {"kind": "weapon" if typ else "armor", "slot": slot, "stat_template": C.IDENTITIES[ident][1], "item_level": 66 if lv == 60 else lv + 2,
                   "rarity": "rare" if rare else "uncommon", "identity": ident, "flavor": flavour, "fixed_item_level": True, "required_level": lv}
            gid = ident
            if typ:
                out["weapon_type"], gid = typ, C.weapon_identity(typ, ident) if typ not in ("idol", "totem", "libram") else ident
            else:
                out["armor_type"] = arm
            item = C.author(rid, {"name": name, "output": dict(out)}, gid, flavour)
            item["required_level"] = lv
            fit_to_curve(item)
            # a stat too small to feel goes, and what it cost goes to the rest (Kyle: "No drip stats")
            for g in ("primary_stats", "secondary_stats"):
                for st in [st for st, v in item[g].items() if lv >= 8 and v < C.floor_for(st, item["item_level"])]:
                    if len(item["primary_stats"]) + len(item["secondary_stats"]) > 1:
                        del item[g][st]
            fit_to_curve(item)
            for g in ("primary_stats", "secondary_stats"):
                item[g] = {st: int(round(v)) for st, v in item[g].items()}
            fix_armour(item)
            made = (lv, out, item)
            if sig(item) not in lines:
                break
        lv, out, item = made
        if sig(item) in lines:
            clash.append(f"{name} = {lines[sig(item)]}")
        lines[sig(item)] = name
        bad += C.audit_item(trade if proc is None else "fill", rid, item)
        unclash(item)
        coll = name.split()[0].lower()
        if typ in ("idol", "totem", "libram"):                      # there are more relics now than pictures of one
            own_icon(item, rid, (seed % 100) / 100, 0.8, prefix="gear_craft_")
        else:
            for i in range(60):
                if item["icon_id"] not in drawn.setdefault(coll, set()):
                    break
                item["icon_id"] = resolve_icon(slot=slot, armor_type=arm, weapon_type=typ, rarity=item["rarity"], seed=f"fill{i}:{name}", explicit=None) \
                    or item["icon_id"]
                unclash(item)
        drawn.setdefault(coll, set()).add(item["icon_id"])
        if proc:
            item["proc"] = procs(proc, lv, name)
        skill = 305 if lv == 60 else min(300, round(lv * 5.05))
        if trade == "jewelcrafting" and lv < 20:
            skill = round(lv * 4.2)
        # its neighbours: the nearest recipe in skill that's made of what the name says
        want = next((m for w, m in SAYS.items() if re.search(rf"\b{w}\b", name)), None)
        def far(pair):
            """How unlike this piece a recipe is: its skill, and a jeweller's ring isn't a jeweller's necklace."""
            s_, r_ = pair
            other = r_["output"]["item"]["slot"] != slot
            return abs(s_ - skill) + (60 if other and trade == "jewelcrafting" and slot in ("neck", "ring") else 6 if other else 0), s_, r_["name"]
        same = [t for t in near[trade] if want is None or any(i.split("_", 1)[-1] == want for i in t[1]["inputs"])]
        s, like = min(same or near[trade], key=far)
        inputs = dict(like["inputs"])
        if want and (not same or abs(s - skill) > 30):            # the right metal's only used far away: a near recipe, in this one's metal
            s, like = min(near[trade], key=far)
            inputs = dict(like["inputs"])
            most = max(inputs, key=lambda i: inputs[i] if i.startswith(("bar_", "bolt_", "cloth_", "leather_")) else 0)
            inputs = {(stuff(want) if i == most else i): c for i, c in inputs.items()}
        if lv <= 20:                                                 # a beginner's piece asks for nothing off a monster
            inputs = {i: c for i, c in inputs.items() if not i.startswith("mob_")} or inputs
        out["material_tier"] = like["output"].get("material_tier") or min(
            ((abs(s2 - skill), r2["output"]["material_tier"]) for s2, r2 in near[trade] if r2["output"].get("material_tier")), default=(0, None))[1]
        out["item"] = item
        found = seed % 100 < 45 and lv > 8
        rec = {"name": name, "inputs": inputs, "skill_required": skill, "output": out,
               "skill_range": [skill, skill + 12, skill + 24, skill + 36], "source": "drop" if found else "trainer"}
        if trade == "jewelcrafting":
            rec["tool"] = "jewelers_kit"
        SR._book(docs_by(docs), trade)[rid] = rec if trade else rec
        picks["icons"][name] = item.get("icon_id")
        by[trade] = by.get(trade, 0) + 1
        n += 1
    print(f"{n} pieces: " + ", ".join(f"{t} {c}" for t, c in sorted(by.items())))
    if clash:
        print(f"  {len(clash)} share a stat line with another crafted piece: {clash[:6]}")
    if bad:
        print(f"FAILED ({len(bad)}):\n  - " + "\n  - ".join(bad[:40]))
        return 1
    if "--write" in sys.argv:
        for p, d in docs.items():
            t = p.read_text(encoding="utf-8")
            two = t.split("\n", 2)[1]
            new = json.dumps(d, indent=len(two) - len(two.lstrip(" ")), ensure_ascii=False) + ("\n" if t.endswith("\n") else "")
            if new != t:
                p.write_text(new, encoding="utf-8")
        SR.save("data/items/crafted_icons.json", picks)
        print("written")
    return 0


def sig(i):
    return (i["slot"], i.get("armor_type") if i["slot"] not in ("neck", "ring", "trinket") else None, i.get("weapon_type"), i["item_level"], i["rarity"],
            tuple(sorted((k, v) for g in ("primary_stats", "secondary_stats") for k, v in (i.get(g) or {}).items() if v)))


def docs_by(docs):
    return docs


if __name__ == "__main__":
    sys.exit(main())
