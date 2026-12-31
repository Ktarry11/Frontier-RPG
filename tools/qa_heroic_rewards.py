#!/usr/bin/env python3
"""Heroic stage 2: the Frontier Mark, the Frontier Quartermasters' shelf, and one heroic-only item per dungeon.

    PYTHONPATH=. python3 tools/qa_heroic_rewards.py

Kyle, 21 Nov 2026: "Yeah build stage 2", "organize it by armor slot and type and weapon slot", "Make the more
expensive blues higher ilvl", "Don't call them badge of honor. We are Frontier RPG", "quartermaster to sell will be in
capital cities only. Org, UC, and Auerlion", "we should have an icon for them on the map". Checks, through the real code:
  1. the mark is a material with its own icon, and world/heroic.frontier_mark hands one out
  2. a quartermaster stands in Orgrimmar, the Undercity and Aurelion and nowhere else, on a walkable tile, trading
     for marks; every item on the shelf resolves, has a whole positive price in marks and lands in one of the shelf's
     tabs, and no tab is empty
  3. the Frontier line (4 Dec 2026) is all item level 69 epics worn at 60, priced by slot (a two-hander costs a
     one-hander plus an off-hand), each with its own epic picture; every trinket does something, and every proc
     has a chance and an internal cooldown; none of them is in a loot table, a chest or another seller's stock
  4. every dungeon's last boss (the last floor of every dungeon chain) has a heroic-only item at the level its heroic pays, and the roll
     gives it at its chance and never to a boss that isn't a last boss
  5. nothing the quartermasters sell and no heroic-only item can go on the auction house or in the mail
  6. combat drops the mark and rolls the heroic-only item on a heroic boss; the map shows the quartermasters
     with the mark's glyph; the word "badge" appears nowhere a player reads
"""
import contextlib
import io
import json
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

FAILS = []
CR = {}


def check(ok, msg):
    if not ok:
        FAILS.append(msg)


#: a dungeon chain: the floors that make one heroic run, the last of them holding its last boss. Floors are grouped
#: by the name before the colon, except the Scarlet Monastery's wings (four dungeons) and Stratholme, whose Scarlet
#: side is its own dungeon apart from the Scourge side's two floors.
#: floors whose name doesn't start with their dungeon's
SAME_RUN = {"The Raider's Hold": "The Bloodsail Raider", "The Galleon's Hold": "The Galleon's Weather Deck",
            "The Captain's Cabin": "The Galleon's Weather Deck", "The Eldest's Crown": "The Eldest Sequoia"}


def chains():
    from world.zone_classification import DUNGEONS
    out = {}
    from world.mythic import WING_ZONES
    for d in DUNGEONS:
        if d in WING_ZONES:             # only there on a mythic run
            continue
        if d in SAME_RUN:
            key = SAME_RUN[d]
        elif d.startswith(("Scarlet Monastery", "Maraudon:", "Dire Maul:")) or d == "Stratholme":     # wings: each its own run
            key = d
        elif d.startswith("Stratholme:"):
            key = "Stratholme (the Scourge side)"
        else:
            key = d.split(":")[0]
        out.setdefault(key, []).append(d)
    # the front door's map first, then its floors in the order they're listed;
    return {k: sorted(v, key=lambda d: d != k) for k, v in out.items()}


def main():
    import pygame
    pygame.init()
    pygame.display.set_mode((1280, 720))
    from world import heroic as HR
    from world.zone_keys import zone_key
    rw = HR.rewards()
    items = rw.get("items") or {}
    check(items, "data/items/heroic_rewards.json is missing or empty")

    # 1. the mark
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    md = mats.get(rw.get("mark"))
    check(md is not None and md["name"] == "Frontier Mark", "the Frontier Mark isn't a material")
    check((ROOT / "assets/gathering_nodes/reagents/frontier_mark.png").exists(), "the mark has no material icon")
    check((ROOT / "assets/icons/ui/frontier_mark.png").exists(), "the mark has no UI icon")
    m = HR.frontier_mark()
    check(m is not None and m.quantity == 1 and m.material_id == "frontier_mark", "frontier_mark() gave no mark")
    check(HR.MARKS_PER_BOSS == 5 and HR.frontier_mark(HR.MARKS_PER_BOSS).quantity == 5,
          "a heroic boss doesn't drop five marks (Kyle, 4 Dec 2026: one a head for a party of five)")

    # 2. the quartermasters and their shelf
    vendors = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    fq = [v for v in vendors if v.get("shelf") == "frontier" and (v.get("barter") or {}).get("currency") == "frontier_mark"]
    # the Crafters' Guild's quartermasters once wore the Frontier shelf too, and so the Frontier glyph on the map
    check(not [v["vendor_id"] for v in vendors if v.get("shelf") == "frontier" and v not in fq],
          "a shelf tagged Frontier that doesn't trade for marks")
    check(sorted(zone_key(v["zone"]) for v in fq) == sorted(zone_key(z) for z in ("Orgrimmar", "Undercity",
                                                                                  "Aurelion")),
          f"quartermasters stand in {sorted(v['zone'] for v in fq)}, not the three capitals")
    with contextlib.redirect_stdout(io.StringIO()):
        from world.zone_generator import create_all_zones
        Z = {zone_key(k): v for k, v in create_all_zones().items()}
    for v in fq:
        z = Z.get(zone_key(v["zone"]))
        check(z is not None and z.is_walkable(v["x"], v["y"]), f"{v['name']} stands on an unwalkable tile")
        check((v.get("barter") or {}).get("currency") == "frontier_mark", f"{v['name']} doesn't trade for marks")
        check("badge" not in (v["name"] + v.get("greeting", "")).lower(), f"{v['name']} says badge")
    from ui.screens.vendor_screen import VendorScreen
    from world.vendor_manager import VendorManager
    from entities.character import Character
    from entities.party import Party

    class SM:
        def __init__(self):
            self.player = Character(name="QA", char_class="Warrior", level=60)
            self._party = Party(self.player)

        def get_party(self):
            return self._party

    vm = VendorManager()
    for v in fq:
        vend = vm.get_vendor(v["vendor_id"])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            scr = VendorScreen(SM(), vend)
        check("WARNING" not in out.getvalue(), f"{v['name']}'s shelf has an id nothing answers to")
        from world.vendor_stock import not_yet
        due = [i for i in v["sells"] if not not_yet(i, scr.state_manager.player)]          # what's from somewhere shut isn't on it yet
        check(len(scr.vendor_inventory) == len(due) > 5000, f"{v['name']}: {len(scr.vendor_inventory)} of {len(due)} items resolved")
        keys = [k for k, _l in scr.BUY_FILTERS]
        counts = {k: 0 for k in keys}
        for it in scr.vendor_inventory:
            cat = scr._vendor_category(it)
            check(cat in keys, f"{it.name} lands in no tab ({cat})")
            counts[cat] = counts.get(cat, 0) + 1
            p = scr._unit_price(it)
            check(isinstance(p, int) and p > 0, f"{it.name} costs {p!r} marks")
        check(all(n for k, n in counts.items() if k != "all"), f"{v['name']} has an empty tab: {counts}")
        check(scr.vendor_inventory == sorted(scr.vendor_inventory, key=scr._shelf_key),
              f"{v['name']}'s shelf isn't sorted by tab and slot")

    # 3. the Frontier line
    fr = [d for d in items.values() if d.get("frontier_line")]
    check(fr and all(d["item_level"] == 69 and d["rarity"] == "epic" for d in fr), "a Frontier piece isn't a 69 epic")
    check(all(d.get("required_level") == 60 for d in fr), "a Frontier piece isn't worn at 60")
    sys.path.insert(0, str(ROOT / "tools"))
    import build_heroic_rewards as BH
    for d in fr:
        key = "two_hand" if d.get("weapon_type") in BH.TWO_HANDED else d["slot"]
        check(d["frontier_price"] == BH.FRONTIER_PRICE[key], f"{d['name']} isn't priced by its slot")
        check(str(d.get("icon_id", "")).startswith("gear_epic_fq_")
              and (ROOT / f"assets/icons/gear/{d['icon_id']}.png").exists(), f"{d['name']} has no picture of its own")
        if d["slot"] == "trinket":
            check(d.get("proc") or d.get("use"), f"{d['name']} is a trinket that does nothing")
        if d.get("proc"):
            check(d["proc"].get("chance") and d["proc"].get("icd"), f"{d['name']}'s proc has no chance or cooldown")
    check(BH.FRONTIER_PRICE["two_hand"] == BH.FRONTIER_PRICE["main_hand"] + BH.FRONTIER_PRICE["off_hand"],
          "a two-hander doesn't cost a one-hander plus an off-hand")
    check(len({d["icon_id"] for d in fr}) == len(fr), "two Frontier pieces share a picture")
    # bought, never dropped (Kyle, 4 Dec 2026: "These should not be dropable. Only bought")
    names = {d["name"] for d in fr}
    ids = {iid for iid, d in items.items() if d.get("frontier_line")}
    for path in list((ROOT / "data").rglob("*.json")):
        if path.name in ("heroic_rewards.json", "renamed.json"):          # (renamed.json only says what things used to be called)
            continue
        txt = path.read_text(encoding="utf-8", errors="ignore")
        if path.name == "vendors.json":
            vd = json.loads(txt)
            for vv in vd["vendors"]:
                if not str(vv.get("vendor_id", "")).startswith("fq_"):
                    hit = [x for x in vv.get("sells") or [] if str(x).partition(":")[2] in ids]
                    check(not hit, f"{vv['vendor_id']} sells Frontier pieces: {hit[:3]}")
            continue
        hit = [n for n in names if f'"{n}"' in txt] + [i for i in ids if f'"{i}"' in txt or f'unique:{i}"' in txt]
        check(not hit, f"{path.relative_to(ROOT)} holds Frontier pieces, so they could drop: {hit[:3]}")
    check(not any("badge" in d["name"].lower() for d in items.values()), "an item is called a badge")

    # 4. heroic-only items, one per dungeon's last boss
    # the hidden places' heroic-only epics (68 and 69) have their own check, tools/qa_hidden_heroics.py
    only = {b: i for b, i in (rw.get("heroic_only") or {}).items()
            if not ((rw.get("items") or {}).get(i) or {}).get("hidden_heroic")}
    global CR
    CR = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    finals = {}
    for key, floors in chains().items():
        # the last boss is the highest-level boss on the last floor; on a tie, the one the map names
        # (tools/build_fast_exits.last_boss, the same rule the fast exits use)
        last = Z.get(zone_key(floors[-1]))
        from tools.build_fast_exits import last_boss
        pos = last_boss(last, CR)
        name = next((b[2] for b in (getattr(last, "boss_positions", None) or []) if tuple(b[:2]) == pos), None)
        finals[key] = name
        # a dungeon that only runs on heroic has all its loot at that level already, so it can go without
        from world.heroic import heroic_only
        check(name in only or heroic_only(key), f"{key}: its last boss {name} has no heroic-only item")
    extra = set(only) - set(finals.values())
    check(not extra, f"heroic-only items for bosses that aren't a dungeon's last: {sorted(extra)}")
    sys.path.insert(0, str(ROOT / "tools"))
    from build_heroic_rewards import SEA_HEROIC_ONLY as SEA_ONLY
    for boss, iid in only.items():
        d = items.get(iid) or {}
        # the sea's five heroic-only dungeons give an epic at their own level, 69 (build_heroic_rewards.SEA_HEROIC_ONLY)
        from world.atlas import run_of_boss
        lvl = 69 if boss in SEA_ONLY else HR.item_level_for(run_of_boss(boss))          # what the dungeon's own heroic pays
        check(d.get("item_level") == lvl and d.get("heroic_only") == boss, f"{iid} isn't a {lvl} heroic-only for {boss}")
    rng = random.Random(4)
    boss = next(iter(only))
    got = sum(HR.roll_heroic_only(boss, rng) is not None for _ in range(4000)) / 4000
    want = float(rw.get("heroic_only_chance", 0))
    check(abs(got - want) < 0.03, f"the heroic-only roll lands {got:.0%} of the time, wanted {want:.0%}")
    check(HR.roll_heroic_only("Hogger", random.Random(1)) is None, "a boss with no heroic-only item rolled one")

    # 5. bound to whoever earned them
    from world.market.goods import can_trade
    from world.vendor_stock import make_unique
    for iid in list(items)[:: max(1, len(items) // 12)]:
        it = make_unique(iid)
        check(it is not None and not can_trade(it)[0], f"{iid} could go on the auction house")

    # 6. the hooks
    src = (ROOT / "combat/combat_engine.py").read_text(encoding="utf-8")
    check("frontier_mark(MARKS_PER_BOSS)" in src and "roll_heroic_only(enemy.name)" in src, "combat doesn't drop marks or roll the "
                                                                              "heroic-only item")
    ms = (ROOT / "ui/screens/map_screen.py").read_text(encoding="utf-8")
    check('"frontier"' in ms and "frontier_mark.png" in ms, "the map has no glyph for the quartermasters")

    # 7. no two read the same (Kyle, 4 Dec 2026: "then make sure things are different bro"): among the Frontier line,
    #    the dungeons' heroic-only items and the hidden places' epics, two pieces for the same slot and type never
    #    carry the same stats unless one of them has a proc that sets it apart
    seen = {}
    for iid, d in items.items():
        if d.get("proc"):
            continue
        key = json.dumps([d.get("slot"), d.get("weapon_type"), d.get("armor_type"), d.get("primary_stats"),
                          d.get("secondary_stats")], sort_keys=True)
        check(key not in seen, f"{d.get('name')} has the same stats as {seen.get(key)}")
        seen.setdefault(key, d.get("name"))

    print(f"{len(fq)} Frontier Quartermasters; {len(fr)} Frontier epics (69); "
          f"{len(only)} heroic-only items for {len(finals)} dungeons")
    if FAILS:
        print(f"FAIL ({len(FAILS)})")
        for f in FAILS:
            print("  -", f)
        return 1
    print("heroic rewards OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
