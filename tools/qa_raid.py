"""The raid system (world/raid.py; Kyle, 13 Dec 2026). Run on a stand-in raid made of a real dungeon's map, since no
raid is built yet: the way in is sealed until unlocked, the week's kills stay dead across visits and a wipe, the week
resets them, the final boss drops the account's key until it's learned, learning it opens the raid for every character, the trash
has its own drops, and the saves survive a save and load.
"""
import json
import os
import random
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

MAP = "Ragefire Chasm"


def findings():
    """For the full gate: runs in its own process, since it loads the world and the gate already holds a lot."""
    import subprocess
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env = dict(os.environ, SDL_VIDEODRIVER="dummy", PYTHONPATH=root)
    try:
        out = subprocess.run([sys.executable, os.path.abspath(__file__)], cwd=root, env=env, capture_output=True,
                             text=True, timeout=900).stdout
    except subprocess.TimeoutExpired:
        return ["the raid QA took longer than 15 minutes"]
    bad = [ln[5:] for ln in out.splitlines() if ln.startswith("FAIL ")]
    if "raid: OK" not in out and not bad:
        bad.append("the raid QA didn't finish: " + (out.strip().splitlines() or ["no output"])[-1][:200])
    return bad


def _findings_here():
    import pygame
    pygame.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((1280, 720))
    from world import raid as R
    from world.travel_manager import TravelManager
    from world.zone_manager import ZoneManager
    from world.zone_gates import refusal
    from entities.character import Character
    bad = []
    zm = ZoneManager()
    tm = TravelManager()
    zm.transition_to_zone(MAP, *_start(zm), via_portal=False)
    bosses = [sp.creature_name for sp in zm.cave_spawns.spawns if sp.is_boss]
    if len(bosses) < 2:
        return [f"the stand-in raid needs two bosses, {MAP} has {len(bosses)}"]
    loot = tempfile.mktemp(suffix=".json")
    with open(loot, "w", encoding="utf-8") as f:
        json.dump({"_trash_epics": [{"name": "Test Trash Epic", "slot": "finger", "item_level": 75, "rarity": "epic",
                                     "primary_stats": {"stamina": 10}}],
                   "_material": {"item_id": "zero_glass", "name": "Zero-Glass"}}, f)
    R._EXTRA["qa_raid"] = {"name": "The Test Raid", "maps": [MAP], "bosses": bosses, "sealed": "Sealed for the test.",
                           "loot": loot, "trash_epic_chance": 1.0, "material_chance": 1.0}
    try:
        import world.travel_manager as TMmod
        old_tm = TMmod._travel_manager
        TMmod._travel_manager = tm
        hero = Character("Raider", "Warrior", level=60)
        # sealed until unlocked, and level 60 first
        if refusal(MAP, hero) != "Sealed for the test.":
            bad.append(f"the way in isn't sealed: {refusal(MAP, hero)!r}")
        if "level 60" not in (refusal(MAP, Character("Low", "Warrior", level=50)) or ""):
            bad.append("a character under 60 isn't turned away from a raid")
        R.unlock("qa_raid", tm)
        if refusal(MAP, hero) is not None:
            bad.append("an unlocked raid still turns you away")
        # kills this week stay dead across a fresh entry (a wipe goes out and back in)
        zm.transition_to_zone(MAP, *_start(zm), via_portal=False)
        first = next(sp for sp in zm.cave_spawns.spawns if sp.is_boss and sp.creature_name == bosses[0])
        group = next((sp for sp in zm.cave_spawns.spawns if not sp.is_boss), None)
        R.record_kill(zm, first, tm)
        if group is not None:
            R.record_kill(zm, group, tm)
        zm.transition_to_zone(MAP, *_start(zm), via_portal=False)
        again = next(sp for sp in zm.cave_spawns.spawns if sp.is_boss and sp.creature_name == bosses[0])
        if not again.defeated:
            bad.append("a boss killed this week came back on the next visit")
        if group is not None:
            g2 = [sp for sp in zm.cave_spawns.spawns if not sp.is_boss and (sp.x, sp.y) == (group.x, group.y)]
            if g2 and not g2[0].defeated:
                bad.append("enemies killed this week came back on the next visit")
        if R.bosses_down("qa_raid", tm) != [bosses[0]]:
            bad.append(f"bosses down reads {R.bosses_down('qa_raid', tm)}")
        # THE KEY IS THE ACCOUNT'S (Kyle, 14 Dec 2026): the final boss drops a Collection item until the account has
        # learned it; learning it opens the raid for every character, quests or no quests
        from entities import account_collection as AC
        import world.collection as COL
        col_file = tempfile.mktemp(suffix=".json")
        old_col = AC.use_path(col_file)
        COL._DATA = None
        try:
            cid = R.collection_id("qa_raid")
            if COL.get_entry(cid) is None:
                bad.append("the raid's key isn't in the Collection")
            fresh = TravelManager()
            if R.unlocked("qa_raid", fresh):
                bad.append("a character who hasn't done the quests had the raid open before the key was learned")
            last = next(sp for sp in zm.cave_spawns.spawns if sp.is_boss and sp.creature_name == bosses[-1])
            got = R.record_kill(zm, last, tm)
            keys = [i for k, i in got if k == "key"]
            if len(keys) != 1 or getattr(keys[0], "collection_id", None) != cid:
                bad.append("the final boss didn't drop the account's key")
            tm.raid_saves["qa_raid"]["killed"].remove("boss|" + bosses[-1])
            if not any(k == "key" for k, _i in R.record_kill(zm, last, tm)):
                bad.append("the final boss stopped dropping the key before the account learned it")
            if keys:
                bag = [keys[0]]
                ok, msg = AC.get_collection().learn_from_bag(keys[0], bag)
                if not ok or bag:
                    bad.append(f"the key couldn't be learned from the bags: {msg}")
            if not R.unlocked("qa_raid", fresh) or R.refusal(MAP, hero, tm=fresh) is not None:
                bad.append("learning the key didn't open the raid for another character")
            tm.raid_saves["qa_raid"]["killed"].remove("boss|" + bosses[-1])
            if any(k == "key" for k, _i in R.record_kill(zm, last, tm)):
                bad.append("the final boss still dropped the key after the account had learned it")
            # an old bag key from before still works, and teaches the account
            AC.use_path(tempfile.mktemp(suffix=".json"))
            used, _msg = R.use_key(R.make_bag_key("qa_raid"), TravelManager())
            if not used or not R.account_has_key("qa_raid"):
                bad.append("an old bag key didn't teach the account the raid's key")
        finally:
            AC.use_path(old_col)
            COL._DATA = None
            try:
                os.remove(col_file)
            except OSError:
                pass
        # a new week resets the raid
        tm.raid_saves["qa_raid"]["week"] = R.week() - 1
        if R.killed_this_week("qa_raid", tm):
            bad.append("last week's kills still count")
        # the trash's own drops
        trash = type("T", (), {"is_boss": False, "is_summoned": False})()
        drops = R.trash_drops(trash, MAP, random.Random(1))
        names = sorted(getattr(d, "name", "") for d in drops)
        if names != ["Test Trash Epic", "Zero-Glass"]:
            bad.append(f"raid trash dropped {names}")
        boss = type("B", (), {"is_boss": True, "is_summoned": False})()
        if R.trash_drops(boss, MAP, random.Random(1)):
            bad.append("a raid boss rolled the trash's drops")
        # saved with the character
        R.record_kill(zm, first, tm)
        back = TravelManager()
        back.load_from_dict(tm.to_dict())
        if "qa_raid" not in back.raid_unlocks or "qa_raid" not in back.raid_first_kills \
                or "boss|" + bosses[0] not in back.raid_saves.get("qa_raid", {}).get("killed", []):
            bad.append("the raid's unlock, kills or first kill didn't survive a save and load")
        TMmod._travel_manager = old_tm
    finally:
        R._EXTRA.pop("qa_raid", None)
        try:
            os.remove(loot)
        except OSError:
            pass
    return bad


def _start(zm):
    z = zm.get_zone_by_name(MAP)
    for y in range(z.height):
        for x in range(z.width):
            if z.is_walkable(x, y):
                return x, y
    return 1, 1


if __name__ == "__main__":
    out = _findings_here()
    for x in out:
        print("FAIL", x)
    print("raid: OK" if not out else f"raid: {len(out)} FAILED")
