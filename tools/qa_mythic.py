#!/usr/bin/env python3
"""Mythic 1, held to docs/mythic_design.md.

    PYTHONPATH=. python3 tools/qa_mythic.py

For each of the eight: it opens only after the dungeon's last boss has gone down on heroic; it's once a market day, apart from the heroic; every part of the dungeon counts as
the run and the street outside ends it; the wing's door can be walked to, says something when it's shut, and works when it's open; in the wing both bosses can be reached and
the second can't be reached past the first; nobody's stood in a wall; every boss has a new ability. Then a kill pays: item level 73, epic, tagged Mythic, with five
Crowns, and it counts for the heroic too. The affixes are the same for everybody and change with the day. The shelf takes Crowns, and nothing on it can be sold on.
"""
import os
import random
import sys
import tempfile
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
BAD = []


def check(ok, text):
    if not ok:
        BAD.append(text)
    return ok


def flood(tm, start, shut=()):
    seen, q = {tuple(start)}, deque([tuple(start)])
    while q:
        x, y = q.popleft()
        for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if p not in seen and 0 <= p[0] < tm.width and 0 <= p[1] < tm.height and tm.is_walkable(*p) and p not in shut:
                seen.add(p)
                q.append(p)
    return seen


def first_name(boss):
    """What a boss was called before 31 Dec 2026 (data/creatures/renamed.json)."""
    import json
    names = json.loads(Path("data/creatures/renamed.json").read_text(encoding="utf-8"))["creatures"]
    return next((old for old, new in names.items() if new == boss), boss)


def main():
    from world import atlas
    atlas.use_path(tempfile.mkdtemp() + "/atlas.json")
    from world import heroic as H
    from world import mythic as M
    from world.zone_gates import door_refusal
    from world.zone_manager import ZoneManager
    from world.travel_manager import get_travel_manager
    from combat.encounters.mythic_twists import TWISTS
    from tools import handbuilt_mythic_wings as D
    zm, tm = ZoneManager(), get_travel_manager()
    cat = {r["run"]: r for r in atlas.catalogue()}
    pics = []
    check(len(set(D.SLUG.values())) == len(D.SLUG), f"two wings bake to the same folder: {sorted(s for s in set(D.SLUG.values()) if list(D.SLUG.values()).count(s) > 1)}")
    for run, w in M.WINGS.items():
        r = cat.get(run)
        if not check(r and len(r.get("mythic", [])) == 2, f"{run}: its wing has {len((r or {}).get('mythic', []))} bosses, not two"):
            continue
        check(not set(r["mythic"]) & set(atlas.bosses_for(r, "heroic")), f"{run}: the wing's bosses count towards a heroic clear")
        check(w["zone"] in r["parts"], f"{run}: the wing isn't one of its parts")
        for b in atlas.bosses_for(r, "heroic"):
            check(b in TWISTS, f"{b} has no new ability")
            check(any(e["name"] == TWISTS[b].name for e in (atlas.ability_text().get(b) or {}).get("mythic", [])) if b in TWISTS else True, f"the Atlas doesn't know {b}'s new ability")
        tm.mythic_locks, tm.heroic_locks, tm.heroic_run, tm.mythic_run = {}, {}, None, None
        ok, words = M.start(run, 0, tm)
        check(not ok and M.final_boss(run) in words, f"{run}: it opened without the heroic: {words}")
        atlas.record().note_killed(M.final_boss(run), True)
        # the door on its old map
        m, door, _b = D.OUTSIDE[run]
        z = zm.get_zone_by_name(m)
        first = zm.get_zone_by_name(run)
        zm.transition_to_zone(m, door[0], door[1] + 3, via_portal=False)
        check(z.get_interaction(*door) == "portal" and z.is_walkable(*door), f"{run}: there's no door at {door}")
        bosses = [tuple(b[:2]) for b in z.boss_positions]
        check(bosses and bosses[0] in flood(z, door), f"{run}: the door's cut off from the rest of {m}")
        check(door_refusal(m, *door) == w["shut"], f"{run}: a shut door says {door_refusal(m, *door)!r}")
        ok, words = M.start(run, 0, tm)
        check(ok and M.active(m) and H.active(m), f"{run}: it didn't start: {words}")
        check(door_refusal(m, *door) is None, f"{run}: the door's still shut on a mythic run")
        check(all(M.active(p) for p in r["parts"]), f"{run}: a part of it doesn't count as the run")
        check(not M.start(run, 5, tm)[0] and M.start(run, 25, tm)[0], f"{run}: it isn't once a market day")
        check(not H.locked_today(run, 0, tm), f"{run}: a mythic used up the heroic")
        # through it
        zm.player_x, zm.player_y = door
        check(zm.try_use_portal() and zm.current_zone.name == w["zone"], f"{run}: the door leads to {zm.current_zone.name}")
        t = zm.current_zone
        here = (zm.player_x, zm.player_y)
        check(t.is_walkable(*here), f"{run}: you arrive in a wall at {here}")
        a, b = [(x, y) for (x, y, _n) in t.boss_positions]
        everywhere = flood(t, here)
        check(a in everywhere and b in everywhere, f"{w['zone']}: a boss can't be reached")
        ring = {(x, y) for x in range(a[0] - 16, a[0] + 17) for y in range(a[1] - 16, a[1] + 17) if (x - a[0]) ** 2 + (y - a[1]) ** 2 <= 256}
        if here not in ring:
            check(b not in flood(t, here, ring) or b in ring, f"{w['zone']}: you can get to the last boss round the first")
        for sp in t.trash_spawns:
            check(tuple(sp[:2]) in everywhere, f"{w['zone']}: {sp} is stood in a wall")
        zm.player_x, zm.player_y = D.DOOR[w["zone"]]
        check(zm.try_use_portal() and zm.current_zone.name == m and M.active(m) and z.is_walkable(zm.player_x, zm.player_y), f"{run}: the way back out doesn't work")
        # and home
        saved = tm.to_dict() if hasattr(tm, "to_dict") else None
        if saved:
            check(saved.get("mythic_run") == run and saved.get("mythic_affixes"), f"{run}: a save forgets the mythic run")
        zm.transition_to_zone("Orgrimmar", 68, 86, via_portal=False)
        check(not M.active() and not H.active(), f"{run}: walking out into Orgrimmar didn't end it")
        for p in w["art"]:
            pics.append(f"assets/tiles/{p}.png")
        check(first is not None, f"{run} isn't a map")
    check(all((ROOT / p).exists() for p in pics), f"door pictures missing: {[p for p in pics if not (ROOT / p).exists()]}")
    # a heroic run after a mythic one is only a heroic
    tm.mythic_locks, tm.heroic_locks = {}, {}
    M.start("Wailing Caverns", 0, tm)
    H.start("Wailing Caverns", 0, tm)
    zm.transition_to_zone("Wailing Caverns", 120, 200, via_portal=False)
    check(H.active() and not M.active(), "a heroic run started after a mythic one is still mythic")

    # ---- the affixes
    days = [tuple(M.affixes_of(d)) for d in range(60)]
    check(days == [tuple(M.affixes_of(d)) for d in range(60)], "the affixes of a day aren't the same twice")
    check(len(set(days)) > 30, f"only {len(set(days))} different days in 60")
    check(all(M.words_of(a)[1] for p in M.POOLS for a in p), "an affix has no words")

    # ---- a kill pays
    from combat.combat_engine import CombatEngine
    from entities.party import Party
    import sim_endgame  # noqa: F401  (the gear tiers)
    import sim_viability as V
    from entities.loot_generator import LootGenerator
    from world.creature_manager import CreatureManager
    cm, gen = CreatureManager(), LootGenerator()
    for run, boss in (("Ragefire Chasm", "Oggleflint"), ("Ragefire Chasm", "The Bottom Sleeper")):
        tm.mythic_locks = {}
        M.start(run, 0, tm)
        zone = M.WINGS[run]["zone"] if boss.startswith("What") else run
        zm.transition_to_zone(zone, *(D.START[zone] if zone in D.START else (120, 200)), via_portal=False)
        random.seed(4)
        hero = V.make(V.BASE_PARTY["tank"], "tank", 60, "h66", gen)
        hero.inventory.clear()
        foe = cm.spawn_creature(boss)
        check(getattr(foe, "_mythic", None) is not None and foe.level == 60, f"{boss} on a mythic run isn't a mythic one")
        tm.mythic_run = None
        plain = cm.spawn_creature(boss)
        tm.mythic_run = run
        check(foe.max_health > plain.max_health * 1.2, f"{boss} has {foe.max_health} health on mythic and {plain.max_health} on heroic")
        eng = CombatEngine(hero, foe, party=Party(hero), enemies=[foe], zone=zone)
        check(eng.mythic, "the fight doesn't know that it's a mythic one")
        check(len([s for s in eng._encounters if type(s).__name__ == "Twist"]) == (0 if first_name(boss).startswith("What") else 1), f"{boss}'s new ability isn't in the fight")
        check(set(eng._encounters[0].on) == set(M.running()), "the day's affixes aren't in the fight")
        foe.current_health = 0
        eng._resolve_victory()
        gear = [i for i in eng.loot_gained if getattr(i, "is_gear", False) and not getattr(i, "recipe_id", None)]
        check(gear and all(i.item_level >= 69 and i.rarity == "epic" and i.heroic == "mythic" for i in gear), f"{boss} dropped {[(i.name, i.item_level, i.rarity, i.heroic) for i in gear]}")
        pays = M.item_level_for(zone)
        check(any(i.item_level == pays for i in gear), f"{boss} dropped nothing at {pays}")
        check(hero.get_material_quantity(M.CROWN) == M.CROWNS_PER_BOSS, f"{boss} dropped {hero.get_material_quantity(M.CROWN)} Crowns")
        check(atlas.record().has_killed(boss, "mythic") and atlas.record().has_killed(boss, "heroic"), f"{boss}'s kill wasn't written down as both")
        from entities.item import Item
        from ui.screens.inventory_screen import card_tags
        back = Item.from_dict(gear[0].to_dict())
        check(card_tags(back) == ["Mythic"], f"after a save the card says {card_tags(back)}")

    # ---- the shelf
    from world.vendor_manager import VendorManager
    from world.vendor_stock import resolve_vendor_item as make_item
    shops = [v for v in VendorManager().vendors.values() if getattr(v, "shelf", None) == "frontier"]
    check(len(shops) == 3, f"{len(shops)} Frontier Quartermasters")
    for v in shops:
        own = (v.barter.get("by_line") or {}).get("mythic") or {}
        ids = [s for s, k in v.line_by_id.items() if k == "mythic"]
        check(own.get("currency") == M.CROWN and len(ids) > 250 and set(ids) == set(own["prices"]), f"{v.name}'s Mythic shelf is wrong: {own.get('currency')}, {len(ids)}")
    seen = {}
    for s in ids:
        it = make_item(s)
        if check(it is not None and it.item_level == M.item_level_for(atlas.run_of_boss(s[len("mythicdrop:"):].partition("|")[0])) and it.rarity == "epic", f"{s} makes {it and (it.name, it.item_level, it.rarity)}"):
            seen[it.name] = it
    from world.market import catalog as C
    check(M.CROWN not in {getattr(g, "id", g) for g in getattr(C, "goods", lambda: [])()}, "Frontier Crowns can be sold at the auction house")
    if BAD:
        print("FAIL  Mythic")
        for b in dict.fromkeys(BAD):
            print("  -", b)
        return 1
    print(f"PASS  Mythic 1: {len(M.WINGS)} dungeons, their wings, {len(seen)} pieces on the shelf at {M.ITEM_LEVEL}, or {M.PLUS_ITEM_LEVEL[1]} from a +1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
