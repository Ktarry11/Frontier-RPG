#!/usr/bin/env python3
"""One role per crafted line: a Duskfang piece is for the same kind of character as every other Duskfang piece.

    PYTHONPATH=. python3 tools/unmix_crafted_lines.py [--apply]

Kyle, 3 Dec 2026, at the leatherworking list: "lets not mix and match set pieces perhaps" (Duskfang bracers, gloves and
belt of agility beside Duskfang Pants of healing power) and "makes little sense" (Frostscale boots and spaulders of
agility, a Frostscale cloak of healing power and a Frostscale helm of spell power).

WHY THEY MIXED. tools/build_crafted_gear.plan_drift spread every material tier across its armour's whole pool so no two
pieces came out the same (agility, healer, caster and tank all in "leather"). It now drifts only inside the line's role
(build_crafted_gear.role), but that builder can't write at the moment (it fails checks of its own unrelated to this), so
this pass fixes the data it already wrote.

WHAT IT DOES. Pieces are grouped by trade, material and armour type (one line). The line's role is the one most of its
pieces have, ties going to its first piece by skill. Every piece of another role is re-authored by the builder's own
author() with an identity of the line's role from the armour's pool, rotating so the new pieces aren't twins of each
other; name, icon, flavour, recipe and price stay. The choice goes in data/items/crafted_identity_overrides.json so a
rebuild makes the same piece. Jewellery, shields, relics and melee weapons keep their own roles (drift_family None).
Without --apply it lists what would change.
"""
import argparse
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_crafted_gear as B  # noqa: E402

DEBUG = None

OVERRIDES = ROOT / "data/items/crafted_identity_overrides.json"
#: first words that name a grade of material, not a set (a "Heavy Leather Vest" and a "Heavy Leather Belt" are
#: Classic's plain grades, meant for everyone)
#: a name that says what it's for keeps it
ROLE_CUES = ("spell", "tide", "mend", "heal", "brute", "warden", "spirit", "mystic", "prayer", "holy", "bulwark",
             "guardian", "defender", "sage", "priest", "druid", "shaman", "hunter", "stalker", "prowler", "battle")
GENERIC_WORDS = {"light", "medium", "heavy", "thick", "rugged", "scrap", "linen", "wool", "silk", "cotton",
                 "copper", "bronze", "iron", "steel", "mithril", "thorium", "runecloth", "mageweave", "the", "enchanted",
                 "superior", "fine", "sturdy", "reinforced", "rough", "coarse", "simple", "plain", "lesser", "greater"}


def recipes_of(doc, trade):
    return doc["professions"][trade]["recipes"] if "professions" in doc else doc["recipes"]


def piece_role(item):
    ident = item.get("identity")
    if ident in B.IDENTITIES:
        return B.role(ident)
    return {"agi_physical": "agility", "agi_int_hybrid": "agility", "str_physical": "strength",
            "str_int_hybrid": "strength", "int_caster": "caster", "spi_healer": "healer"}.get(item.get("stat_template"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--debug")
    args = ap.parse_args()
    apply = args.apply
    global DEBUG
    DEBUG = args.debug
    from crafted_icon_palette import Picker
    B.PICKER = Picker()
    docs = {}
    groups = collections.defaultdict(list)
    for trade, path in B.FILES.items():
        if path not in docs:
            docs[path] = json.loads(path.read_text(encoding="utf-8"))
        try:
            recs = recipes_of(docs[path], trade)
        except KeyError:
            continue
        for rid, r in recs.items():
            out = r.get("output") or {}
            item = out.get("item")
            if out.get("kind") != "armor" or not isinstance(item, dict) or rid.startswith("secret_"):
                continue
            fam = B.drift_family({**out, "armor_type": item.get("armor_type") or out.get("armor_type")})
            if fam is None or not piece_role(item):
                continue
            # A SET IS PIECES THAT SHARE A LINE NAME: "Duskfang Bracers", "Duskfang Pants". A piece with a name of its
            # own ("Knapper's Mossback Gloves", "Healer's Wand", "Mistweave Robe") announces its role and keeps it.
            words = str(item.get("name", "")).split(" ")
            if len(words) < 2 or words[0].endswith("'s") or words[0].lower() in GENERIC_WORDS:
                continue
            line = " ".join(words[:-1])          # "Duskfang", "Manticore Mending", "Duskfang Leather"
            if any(cue in item["name"].lower() for cue in ROLE_CUES):
                continue                         # "Sanctum Spellhelm", "Manticore-Scale Tidemail": the name says
            groups[(trade, line)].append((rid, r, fam))
    ov = json.loads(OVERRIDES.read_text(encoding="utf-8"))
    changed = []
    for (trade, tier), es in sorted(groups.items(), key=lambda kv: str(kv[0])):
        if len(es) < 2:
            continue
        slots = [r["output"]["item"].get("slot") for _rid, r, _f in es]
        if len(set(slots)) < len(slots):
            continue                             # two of one slot: variants for different wearers, not a set
        es.sort(key=lambda e: (e[1].get("skill_required", 0), e[0]))
        roles = collections.Counter(piece_role(r["output"]["item"]) for _rid, r, _f in es)
        if DEBUG and DEBUG in str(tier):
            print("  ", tier, [(r["output"]["item"]["name"], r["output"]["item"].get("identity"),
                               piece_role(r["output"]["item"])) for _rid, r, _f in es])
        if len(roles) < 2:
            continue
        top = max(roles.values())
        first = piece_role(es[0][1]["output"]["item"])
        want = first if roles[first] == top else roles.most_common(1)[0][0]
        k = 0
        for rid, r, fam in es:
            item = r["output"]["item"]
            if piece_role(item) == want:
                continue
            pool = [i for i in B.POOLS[fam] if B.role(i) == want]
            if not pool:
                continue
            ident = pool[k % len(pool)]
            k += 1
            changed.append((trade, tier, rid, item["name"], piece_role(item), ident))
            if apply:
                ov["identities"][rid] = ident
                B._OVERRIDES = None
                new = B.author(rid, r, ident, item.get("flavor_text") or "")
                for keep in ("name", "icon_id", "flavor_text", "sell_price", "required_level", "proc"):
                    if keep in item:
                        new[keep] = item[keep]
                r["output"]["item"] = new
                r["output"]["stat_template"] = new["stat_template"]
    for c in changed:
        print(f"  {c[0]:15s} {str(c[1]):14s} {c[3]:36s} {c[4]:9s} -> {c[5]}")
    print(f"{len(changed)} pieces {'re-authored' if apply else 'would change'}")
    if apply and changed:
        OVERRIDES.write_text(json.dumps(ov, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        for path, doc in docs.items():
            path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
