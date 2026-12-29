#!/usr/bin/env python3
"""A brand new character owns nothing of the last one's. (26 Dec 2026: Kyle's friend is about to start one.)

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/qa_new_character.py

Makes a character through the real screen on a fresh game and keeps everything that would be saved. Then somebody else plays for a while on the same
running game (a level 60 with full bags, done quests, friends, reputation, a town, letters, challenges and a prestige), and a second character's made
through the same screen. The two saves have to match, apart from names, clocks and dice.
"""
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
#: clocks, dice and names
LOOSE = ("seed", "time", "stamp", "saved", "uid", "guid", "item_id", "clock", "day", "created", "session", "born", "playtime", "icon_id", "party.rows")
#: what one player's characters share on purpose
SHARED = ("collection", "atlas", "speed")


def flat(o, at="", out=None):
    out = {} if out is None else out
    if isinstance(o, dict):
        for k, v in o.items():
            flat(v, f"{at}.{k}", out)
        if not o:
            out[at] = "{}"
    elif isinstance(o, list):
        out[at + ".#"] = len(o)
        for i, v in enumerate(o):
            flat(v, f"{at}[{i}]", out)
    else:
        out[at] = o
    return out


def main():
    from tools.monkey_play import Monkey
    from core.game_states import GameState as GS
    import tempfile
    mk = Monkey(3, tempfile.mktemp())
    mk.zm = None
    mk.start()
    sm = mk.sm
    sm.save_dir = None
    ss = sm._save_system()
    ss.save_dir = Path(tempfile.mkdtemp())
    ss.save_dir.mkdir(exist_ok=True)

    def make(name, cls):
        sm.begin_new_character()                 # what the menu's New Character does
        sm.transition_to(GS.CHARACTER_CREATION)
        mk.screen.fill((0, 0, 0))
        sm.render(mk.screen)
        scr = sm.states[GS.CHARACTER_CREATION]
        scr.selected_class = list(scr.classes).index(cls)
        scr.character_name = name
        scr._create_character()
        slot = f"qa_{name}.json"
        assert sm.save_game(slot), "it wouldn't save"
        sm.pending_new_character = False
        return json.loads((ss.save_dir / slot).read_text(encoding="utf-8"))

    a = make("First", "Druid")
    # somebody else's evening
    mk.zm = sm._live_zone_manager()
    mk.zones = sorted(mk.zm.zones)
    mk.set_up()
    p = sm.player
    p.prestige_level = 4
    sm.get_party().add_currency(999999)
    from world.quest_manager import get_quest_manager
    from world.quest import QuestStatus
    qm = get_quest_manager()
    for q in list(qm.quests.values())[::3]:
        q.status = QuestStatus.COMPLETED
        q.done_before = True
    from world.faction_manager import get_faction_manager
    fm = get_faction_manager()
    for f in list(getattr(fm, "factions", {}))[:20]:
        try:
            fm.add_reputation(f, 5000)
        except Exception:       # noqa: BLE001
            pass
    from world.travel_manager import get_travel_manager
    tr = get_travel_manager()
    for k in ("known", "flight_nodes", "discovered", "explored"):
        v = getattr(tr, k, None)
        if isinstance(v, set):
            v |= {"Orgrimmar", "Undercity", "Gadgetzan"}
    mk.zm.transition_to_zone("Orgrimmar", 60, 60, via_portal=False)
    sm.current_state = GS.OVERWORLD
    mk.run(float(os.environ.get("MINUTES", "1")))
    sm.player = sm.player or p
    # what they've found (Kyle, 29 Dec 2026: "Ensure secrets and storied items are not shared")
    from world import storied
    from world.cutscenes import get_cutscenes
    from world.roaming import data as giants, get_roaming
    from world.secrets import get_secrets
    sec, chests = get_secrets(), mk.zm.chest_manager
    caches = [k for k in sec._caches if k[0] in mk.zm.zones][:40]
    for z, cx, cy in caches:
        chests.open_secret_cache(mk.zm.zones[z]["tilemap"], cx, cy, 60)
    sec.found |= {s["id"] for s in sec.secrets[::2]}
    get_cutscenes().seen |= {"qa_scene"}
    get_roaming().down.update({n: 900.0 for n in giants()})
    old_seed = chests._seed
    for sid in list(storied.everything())[:30]:
        storied.found(sm.player)[sid] = 1
    storied.did(sm.player, "heroic")
    sm.save_game("qa_other.json")
    other = json.loads((ss.save_dir / "qa_other.json").read_text(encoding="utf-8"))
    b = make("Second", "Druid")
    x, y, o = flat(a), flat(b), flat(other)
    bad = []
    if len(other["world"]["secrets"]["found"]) < 40 or len(other["character"]["storied"]) < 30:
        bad.append("the other one's finds never reached their own save, so this proves nothing")
    if b["world"]["secrets"]["found"] or b["character"]["storied"] or b["character"]["storied_deeds"]:
        bad.append("the new character has found something already")
    if b["world"]["chests"]["seed"] == old_seed:
        bad.append("the new character has the last one's chest dice")
    gone = [k for k in caches if mk.zm.zones[k[0]]["tilemap"].get_tile(k[1], k[2], "interaction") != "chest"]
    if gone:
        bad.append(f"{len(gone)} caches that the last one opened aren't there for the new one")
    # and going back to the first of them: their finds are still theirs
    sm.load_game("qa_other.json")
    if sorted(sec.found) != other["world"]["secrets"]["found"] or len(sm.player.storied) < 30:
        bad.append("loading the other one again lost their finds")
    # a save that it had already happened to, from before it was fixed
    from core.own_world import mend
    zone_of = {s["id"]: s["zone"] for s in sec.secrets}
    own = next(s for s in sec.secrets if s["id"] not in other["world"]["secrets"]["found"])
    parent, child = json.loads(json.dumps(other)), json.loads(json.dumps(b))
    parent["travel"]["visited_zones"] = sorted(mk.zm.zones)
    child["world"]["chests"] = json.loads(json.dumps(parent["world"]["chests"]))
    child["world"]["secrets"] = {"found": sorted(parent["world"]["secrets"]["found"] + [own["id"]])}
    child["travel"]["visited_zones"] = sorted({own["zone"], zone_of[parent["world"]["secrets"]["found"][0]]})
    del parent["world"]["secrets"]["own"]
    was = json.dumps(parent, sort_keys=True)
    if mend(parent, [child]) or json.dumps(parent, sort_keys=True) != was:
        bad.append("mending took finds off the one who really found them")
    for name, d in (("parent", parent), ("child", child)):      # and the same thing through the real Load button
        (ss.save_dir / f"qa_{name}.json").write_text(json.dumps(d), encoding="utf-8")
    for left in ("qa_other", "qa_First", "qa_Second"):
        (ss.save_dir / f"{left}.json").unlink()
    sm.load_game("qa_child.json")
    if sec.found != {own["id"]}:
        bad.append(f"loading a save that it had happened to left {len(sec.found)} secrets found, not 1")
    mend(child, [parent])
    if child["world"]["secrets"]["found"] != [own["id"]] or child["world"]["chests"]["looted"]:
        bad.append(f"mending left {len(child['world']['secrets']['found'])} secrets and {len(child['world']['chests']['looted'])} chests, not the one that was theirs")
    for k in sorted(set(x) | set(y)):
        if x.get(k) != y.get(k) and not any(w in k.lower() for w in LOOSE) and not k.endswith(".name") and not any(w in k.lower() for w in SHARED):
            bad.append(f"{k}: a fresh game has {x.get(k, 'nothing')!r}, after somebody else {y.get(k, 'nothing')!r}")
    print(f"{len(x)} things in a new character's save, {len(o)} in the other one's")
    for line in bad[:40]:
        print("  -", line[:220])
    print("new character: OK" if not bad else f"FAIL: {len(bad)} things came over from the last character")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
