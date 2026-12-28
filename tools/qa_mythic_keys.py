#!/usr/bin/env python3
"""Mythic +1 to +10 (world/mythic.py) and raising mythic gear with Frontier Crowns (world/mythic_raise.py): what opens what, what it pays, what a save keeps, and that the door and the Upgrade tab draw it.

    PYTHONPATH=. python3 tools/qa_mythic_keys.py
"""
import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
BAD = []


def check(ok, what):
    if not ok:
        BAD.append(what)
    return ok


def main():
    from world import atlas, mythic as M, mythic_raise as MR
    from world.difficulty import table
    from world.heroic import prestige_of
    from world.travel_manager import TravelManager, get_travel_manager
    atlas.use_path(os.path.join(tempfile.mkdtemp(), "atlas.json"))
    tm = get_travel_manager()
    runs = [d for d in atlas.catalogue() if d.get("mythic")]
    plain = next(d for d in runs if not prestige_of(d["run"]))
    late = next(d for d in runs if prestige_of(d["run"]))
    check([M.PLUS_ITEM_LEVEL[k] for k in range(1, 11)] == list(range(76, 95, 2)), "the keys' item levels aren't 76 to 94, two at a time")
    # past +4 waits for the Fallen Bluff on Unbound (Kyle, 28 Dec 2026)
    from world import raid_tiers as T
    from world.zone_gates import _THUNVALD
    check(M.max_key(plain["run"]) == M.max_key(late["run"]) == 4 and "Unbound" in M.what_opens_more(), "the keys past +4 are open before the raid's been beaten")
    tm.mythic_keys = {plain["run"]: 4}
    check(M.open_keys(plain["run"])[-1] == 4, "a +5's on offer before the raid's been beaten")
    tm.mythic_locks, tm.heroic_run, tm.mythic_run = {}, None, None
    atlas.record().note_killed(M.final_boss(plain["run"]), heroic=True)
    ok, _m = M.start(plain["run"], 0, key=4)
    said = M.beaten(plain["mythic"][-1], M.WINGS[plain["run"]]["zone"])
    check(ok and said and "Unbound" in said, f"beating the last early key doesn't say what opens more: {said}")
    T.note_beaten(*_THUNVALD)
    check(M.open_keys(plain["run"])[-1] == 5 and M.max_key(late["run"]) == 10, "beating the raid didn't open +5")
    tm.heroic_run = tm.mythic_run = None
    row, last = table().get("mythic_plus") or {}, (1.0, 1.0)
    for k in range(1, M.MAX_KEY + 1):
        b = (row.get(str(k)) or {}).get("boss") or {}
        now = (b.get("health", 0), b.get("damage", 0))
        check(now[0] >= last[0] and now[1] >= last[1] and "trash" in (row.get(str(k)) or {}), f"+{k} isn't harder than the one below it, or it has no numbers: {now}")
        last = now
    for d, base in ((plain, 0), (late, 1)):
        run = d["run"]
        tm.mythic_locks, tm.heroic_locks, tm.mythic_keys, tm.heroic_run, tm.mythic_run, tm.mythic_key = {}, {}, {}, None, None, 0
        atlas.record().note_killed(M.final_boss(run), heroic=True)
        check(M.open_keys(run) == [base], f"{run}: a first mythic offers {M.open_keys(run)}")
        ok, _msg = M.start(run, 0, key=base + 1)
        check(not ok and not tm.mythic_locks, f"{run}: a key that isn't open could be started, or it used up the day")
        for k in range(base, M.MAX_KEY + 1):
            tm.mythic_locks = {}
            ok, msg = M.start(run, 0, key=k)
            check(ok and M.key_level(run) == k and M.label(run) in msg, f"{run}: +{k} didn't start as +{k}: {msg}")
            want = {0: 73, **M.PLUS_ITEM_LEVEL}[k]
            check(M.item_level_for(run) == want and M.item_level_for(M.WINGS[run]["zone"]) == want, f"{run} +{k} drops {M.item_level_for(run)}, not {want}")
            check(M.crowns().quantity == 5 + k, f"{run} +{k} pays {M.crowns().quantity} Crowns")
            check(M.beaten(d["bosses"][0], run) is None, f"{run}: an ordinary boss counted as clearing the wing")
            said = M.beaten(d["mythic"][-1], M.WINGS[run]["zone"])
            check(said and M.cleared(run) == k and M.open_keys(run)[-1] == min(M.MAX_KEY, k + 1), f"{run}: beating +{k} didn't open the next: {said}")
        saved = tm.to_dict() if hasattr(tm, "to_dict") else tm.save_data()
        check(saved.get("mythic_keys", {}).get(run) == M.MAX_KEY and saved.get("mythic_key") == M.MAX_KEY, f"{run}: a save forgets the keys")
        tm.mythic_locks = {}
        M.start(run, 0, key=base)
        check(M.beaten(d["mythic"][-1], run) and M.cleared(run) == M.MAX_KEY, f"{run}: an easier key took the best one away")
        tm.heroic_run = tm.mythic_run = None
        check(M.key_level(run) == base, f"{run}: the key outlived the run")
    # the player picks: a key that's been beaten anywhere is on offer everywhere, and nothing past it
    tm.mythic_keys = {plain["run"]: 3}
    check(M.open_keys(late["run"]) == [1, 2, 3] and M.open_keys(plain["run"]) == [0, 1, 2, 3, 4], f"after a +3 the doors offer {M.open_keys(late['run'])} and {M.open_keys(plain['run'])}")
    # a friend's key
    tm.mythic_keys, tm.mythic_locks = {}, {}
    check(M.start(plain["run"], 0, key=3, joining=True)[0], "you can't join a friend's +3")
    tm.heroic_run = tm.mythic_run = None
    # a clear from before there were keys
    tm.mythic_keys = {}
    atlas.record().killed.setdefault(plain["mythic"][-1], {})["mythic"] = 1
    check(M.open_keys(plain["run"]) == [0, 1], "a dungeon whose mythic was beaten before there were keys doesn't offer +1")

    # ---- Crowns
    from entities.boss_loot import get_fixed_boss_loot_all
    from entities.character import Character
    c = Character("Key", "Warrior", 60)
    boss = next(b for d in runs for b in d["bosses"] if get_fixed_boss_loot_all(b, heroic_ilvl=73))
    item = next(i for i in get_fixed_boss_loot_all(boss, heroic_ilvl=73) if getattr(i, "is_gear", False))
    item.heroic = "mythic"
    fresh = get_fixed_boss_loot_all(boss, heroic_ilvl=M.PLUS_ITEM_LEVEL[M.MAX_KEY])
    tm.mythic_keys = {}
    check(MR.can_be_raised(item) and "Mythic +1" in (MR.why_not(c, item) or ""), "a 73 could be raised with no key beaten")
    tm.mythic_keys = {plain["run"]: M.MAX_KEY}
    check("Frontier Crowns" in (MR.why_not(c, item) or ""), "it could be raised with no Crowns")
    from world.gathering_manager import get_gathering_node_manager
    pay = get_gathering_node_manager().make_material_instance(M.CROWN)
    pay.quantity = 900
    c.add_material(pay)
    before, levels = dict(item.primary_stats), []
    while MR.can_be_raised(item):
        ok, msg = MR.raise_piece(c, item)
        if not check(ok, f"raising it failed: {msg}"):
            break
        levels.append(item.item_level)
    check(levels == list(range(76, 95, 2)), f"it went {levels}")
    check(all(item.primary_stats[k] >= v for k, v in before.items()) and (not before or sum(item.primary_stats.values()) > sum(before.values())), "its numbers didn't grow")
    twin = next((i for i in fresh if i.name == item.name), None)
    if twin is not None:
        for k, v in twin.primary_stats.items():
            check(abs(item.primary_stats.get(k, 0) - v) <= max(2, v * .06), f"{item.name} raised to the top has {item.primary_stats.get(k)} {k}, and one that drops there has {v}")
    check(c.get_material_quantity(M.CROWN) < 900, "it was free")

    screens(tm, plain, item, c)


def screens(tm, d, item, c):
    """The door with two keys to pick from, and the Upgrade tab with a mythic piece picked."""
    import pygame
    from config import SCREEN_HEIGHT, SCREEN_WIDTH
    from entities.party import Party
    import shot_world
    from ui.screens.overworld_screen import OverworldScreen
    from ui.screens.professions_screen import ProfessionsScreen
    from world import mythic as M
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    run = d["run"]
    tm.mythic_locks, tm.heroic_locks, tm.mythic_keys = {}, {}, {run: 2}
    sm = shot_world._state(screen, "Warrior", 60)
    sm.player = c
    sm.party = Party(c)
    ow = OverworldScreen(sm)
    ow._travel_manager = lambda: tm
    ow.heroic_door = (run, 5, 5)
    tm.mythic_key = 1
    ow._render_heroic_door(screen)
    picks = [p for _r, p in ow.heroic_door_rects]
    check(("key", -1) in picks and ("key", 1) in picks and ow._key_picked(run, tm) == 1, f"the door doesn't start at the key that you last ran: {picks}, {ow._key_picked(run, tm)}")
    ow._turn_key(1)
    check(ow._key_picked(run, tm) == 2, "the door's key doesn't turn")
    ow._turn_key(-9)
    check(ow._key_picked(run, tm) == M.base_key(run), "the door's key goes below the lowest")
    ow._turn_key(9)
    ow._render_heroic_door(screen)
    out = os.environ.get("SHOTS")
    if out:
        pygame.image.save(screen, os.path.join(out, "key_door.png"))
    ps = ProfessionsScreen(sm)
    ps.active_tab, ps.selected_upgrade_item = "upgrade", item
    from entities.boss_loot import get_fixed_boss_loot_all
    from world import mythic_raise as MR
    low = next(i for b in d["bosses"] for i in get_fixed_boss_loot_all(b, heroic_ilvl=73) if getattr(i, "is_gear", False))
    low.heroic = "mythic"
    c.inventory.append(low)
    ps.selected_upgrade_item = low
    ps.render(screen)
    if out:
        pygame.image.save(screen, os.path.join(out, "key_raise.png"))
    if check(getattr(ps, "raise_button", None) is not None, "the Upgrade tab has no button for a mythic piece"):
        before = MR.level_of(low)
        ps._attempt_raise()
        check(MR.level_of(low) > before, "the Upgrade tab's button doesn't raise it")


if __name__ == "__main__":
    main()
    print("\n".join(["FAIL  Mythic keys", *(f"  - {b}" for b in BAD)]) if BAD else "Mythic keys: OK")
    sys.exit(1 if BAD else 0)
