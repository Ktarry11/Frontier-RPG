#!/usr/bin/env python3
"""Move crafted greens and blues off a named epic's icon when three or more items draw it. Idempotent.

    PYTHONPATH=. python3 tools/spread_crafted_off_epic_icons.py [--check]

Kyle, 11 Dec 2026, on epic icons: "epics dont need unique icons....too many icons", "just minimize overlap". An icon may
sit on two items; never three. The 11 Dec world epics took the least-used fitting icon, and some of those were already
on two or three crafted pieces, so a named epic ended up looking like a stack of greens (qa_crafted_icons, 14 Dec: 43
named epics' icons on three or more items).

For each such icon, the named epic keeps it and the crafted pieces leave until two items are left. A piece that leaves
takes the ordinary icon of its own kind (crafted_icon_palette.pool) that no named epic owns, its collection doesn't
already use, and the fewest items draw, nearest its colour. The picks go into data/items/crafted_icons.json, which
build_crafted_gear.icon_for reads, so a rebuild keeps them.
"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from assign_crafted_icons import icons_used_elsewhere  # noqa: E402
from crafted_icon_palette import distance, measure, pool, target  # noqa: E402
from qa_crafted_icons import FILES, walk  # noqa: E402

RECORD = ROOT / "data/items/crafted_icons.json"


def _load(path):
    raw = path.read_text(encoding="utf-8")
    d = json.loads(raw)
    for ind in (2, 1, 4):
        if json.dumps(d, indent=ind, ensure_ascii=False) + "\n" == raw:
            return d, ind
    raise SystemExit(f"{path} doesn't round-trip; refusing to rewrite it")


def main():
    check = "--check" in sys.argv
    items = []
    for f in FILES:
        items += list(walk(json.loads((ROOT / f).read_text(encoding="utf-8"))))
    pieces = {}
    for i in items:
        pieces.setdefault(i["name"], i)
    ep = json.loads((ROOT / "data/loot/epic_drops.json").read_text(encoding="utf-8"))
    epic_owned = {d.get("icon_id") for k in ("world", "dungeon") for d in ep.get(k, [])}
    elsewhere = icons_used_elsewhere()
    users = collections.defaultdict(set)
    for n, i in pieces.items():
        users[i["icon_id"]].add(n)
    count = collections.Counter({ic: len(n) + len(elsewhere.get(ic, ())) for ic, n in users.items()})
    for ic, names in elsewhere.items():
        count.setdefault(ic, len(names))
    by_set = collections.defaultdict(set)
    for n, i in pieces.items():
        by_set[n.split()[0].lower()].add(i["icon_id"])

    moves = {}
    for ic in sorted(epic_owned):
        crafted = sorted(n for n in users.get(ic, ()) if pieces[n].get("rarity") not in ("epic", "legendary"))
        while count[ic] > 2 and crafted:
            n = crafted.pop()
            i = pieces[n]
            col = n.split()[0].lower()
            cands = [c for c in pool(i["slot"], i.get("armor_type"), i.get("weapon_type"))
                     if c not in epic_owned and c not in by_set[col] and c != ic]
            if not cands:
                continue
            want = target(n, i.get("armor_type"))
            best = min(cands, key=lambda c: (count.get(c, 0), distance(want, measure(c)), c))
            moves[n] = best
            count[ic] -= 1
            count[best] = count.get(best, 0) + 1
            by_set[col].discard(ic)
            by_set[col].add(best)
    print(f"{len(moves)} crafted pieces move off a named epic's icon")
    if check or not moves:
        return 1 if (check and moves) else 0

    for f in FILES:
        p = ROOT / f
        d, ind = _load(p)

        def fix(o):
            if isinstance(o, dict):
                for x in [o] + ([o["item"]] if isinstance(o.get("item"), dict) else []):
                    if x.get("name") in moves and x.get("icon_id") and x.get("rarity") not in ("epic", "legendary"):
                        x["icon_id"] = moves[x["name"]]
                for v in o.values():
                    fix(v)
            elif isinstance(o, list):
                for v in o:
                    fix(v)
        fix(d)
        p.write_text(json.dumps(d, indent=ind, ensure_ascii=False) + "\n", encoding="utf-8")
    rec, ind = _load(RECORD)
    rec["icons"].update(moves)
    RECORD.write_text(json.dumps(rec, indent=ind, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
