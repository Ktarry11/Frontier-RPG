#!/usr/bin/env python3
"""Dire Maul's class books and the Gordok's tribute, played through (world/class_books.py, world/gordok_tribute.py).

    PYTHONPATH=. python3 tools/qa_class_books.py
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path
from types import SimpleNamespace as NS

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def findings():
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.character import Character
        from entities.loot_item import add_loot_item, count_loot_items
        from entities.party import Party
        from gear_icons import icon_exists
        from world import class_books as B, gordok_tribute as G
        from world.vendor_stock import make_unique
    bad, d = [], B.data()
    if len(d["books"]) != 31:
        bad.append(f"{len(d['books'])} class books, wanted one for each of the 31 classes")
    for iid, i in {**d["items"], **G.data()["items"]}.items():
        item = make_unique(iid)
        if item is None or not icon_exists(getattr(item, "icon_id", None)):
            bad.append(f"{i['name']} can't be made, or has no picture")
            continue
        if "class_book" in i:
            own = i["class_book"].lower().replace(" ", "_") + "_"
            if not i.get("proc") or not all(a.startswith(own) for a in i["proc"].get("ability_filter") or [""]):
                bad.append(f"{i['name']} doesn't answer to its own class's abilities")
    for x in list(d["books"].values()) + list(d["pieces"].values()):
        if not icon_exists(x["icon_id"]):
            bad.append(f"{x['name']} has no picture")

    def carry(who, pid, p, n=1):
        add_loot_item(who, pid, p["name"], category="material", amount=n, icon_id=p["icon_id"], rarity="rare")

    for book, b in d["books"].items():
        with contextlib.redirect_stdout(io.StringIO()):
            hero = Character("Reader", b["class"], 60)
        party = Party(hero)
        carry(hero, book, b)
        rows = B.redeemable(hero, party)
        jobs = {i["job"] for i in d["items"].values() if i["class_book"] == b["class"]}
        if len(rows) != len(jobs) or len({r[5] for r in rows}) != len(rows):
            bad.append(f"{b['class']}: offered {[r[5] for r in rows]}")
            continue
        if B.redeem(hero, book, rows[0][2])[0]:
            bad.append(f"{b['class']}: a book was traded with nothing to bind it")
        for pid, p in d["pieces"].items():
            carry(hero, pid, p, p["count"])
        ok, msg = B.redeem(hero, book, rows[-1][2])
        if not ok or rows[-1][3] not in [getattr(x, "name", None) for x in hero.inventory]:
            bad.append(f"{b['class']}: the trade failed: {msg}")
        left = [p for p in [book, *d["pieces"]] if count_loot_items(hero, p)]
        if left:
            bad.append(f"{b['class']}: Lydros gave back {left}")
    # what kills turn up
    rng, hero = random.Random(3), NS(char_class="Druid")
    got = [x["item_id"] for _ in range(4000) for x in B.roll("Pusillin", hero, None, True, rng)]
    books = [g for g in got if g.startswith("class_book_")]
    if not 0.15 < len(books) / 4000 < 0.21 or not 0.7 < books.count("class_book_druid") / max(1, len(books)) < 0.82:
        bad.append(f"Pusillin gave {len(books)} books in 4000 kills, {books.count('class_book_druid')} of them ours")
    for pid, p in d["pieces"].items():
        if p["boss"]:
            on = [pid in [x["item_id"] for x in B.roll(p["boss"], hero, None, h, rng)] for h in (True, False)]
            if on != [True, False]:
                bad.append(f"{p['name']}: heroic and normal drops are {on}, wanted heroic only")
    # the tribute: guards standing, and what it pays
    spawns = [NS(defeated=False, members=[(0, 0, g, 60)]) for g in G.GUARDS]
    zm = NS(current_zone=NS(name=G.HALL), cave_spawns=NS(spawns=spawns))
    for down in range(6):
        for n, sp in enumerate(spawns):
            sp.defeated = n < down
        alive = G.standing(zm)
        marks, items, line = G.pay(alive, rng)
        want = (5 - down) * G.MARKS_EACH, (2 if down == 0 else 1 if down <= 2 else 0)
        if (marks, len(items)) != want or bool(line) != (down < 5):
            bad.append(f"tribute with {5 - down} guards standing paid {marks} marks and {len(items)} items, wanted {want}")
    return bad


if __name__ == "__main__":
    out = findings()
    print("\n".join("  - " + b for b in out) if out else "class books OK: 31 books, every trade made, and the tribute pays")
    sys.exit(1 if out else 0)
