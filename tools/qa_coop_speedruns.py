"""Speed runs (world/speedruns.py, coop/speedruns.py, the Leaderboard's Speed runs view).

Kyle, 20 Dec 2026: dungeon clears, raids and Unmapped checkpoints; real time; solo and group apart; compared with all
friends.

Checks: a clear starts at a dungeon's way in from outside and not from inside it; it's done when every boss is down,
in any order, and not before; leaving calls it off; heroic and normal are timed apart; a faster go is a new best and a
slower one isn't; a raid starts only from a fresh week and ends with its last boss; the Unmapped times five depths
checkpoint to checkpoint and depths 25, 50 and 100 from the gate; a time with a group mate in the dungeon is a group
time; bests survive a save; a new best is told to your group mates in chat; bests ride on profile stats and are
checked on the way in; a hidden dungeon you haven't found isn't named. Then the view: you and a friend with times,
every label inside the list, the title clear of the headings, names clear of the columns, the list scrolls, and the
empty view. Screenshots in /tmp/shots.

Run: python tools/qa_coop_speedruns.py
"""
import os
import sys
import tempfile
import time
import types
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame  # noqa: E402

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def main():
    os.makedirs("/tmp/shots", exist_ok=True)
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    from world import speedruns as S
    from world.atlas import catalogue, bosses_for, record
    from world import raid as R

    S.reset()
    rfc = next(d for d in catalogue() if d["run"] == "Ragefire Chasm")
    normal, heroic = bosses_for(rfc, "normal"), bosses_for(rfc, "heroic")

    # ---------------------------------------------------------------- a dungeon clear
    S.on_zone(rfc["parts"][0], "Orgrimmar")
    check(S.attempt() is not None and S.attempt()["id"] == "Ragefire Chasm", "walking in from outside starts a clear")
    S.tick(30.0)
    check(S.on_boss_killed(normal[-1]) is None, "the last boss first doesn't end it (every boss counts)")
    for b in normal[:-2]:
        S.on_boss_killed(b)
    S.tick(70.0)
    check(S.attempt() is not None, "still going with one boss left")
    line = S.on_boss_killed(normal[-2])
    check(S.attempt() is None and S.bests().get("dungeon|Ragefire Chasm|normal") == {"solo": 100.0},
          f"every boss down ends it, timed solo ({S.bests()})")
    check(line == "Ragefire Chasm in 1:40. That's your first time on the board.", f"its line reads ({line})")
    check(S.pop_notice() == line and S.pop_notice() is None, "the line is queued once for the overworld")

    S.on_zone(rfc["parts"][0], "Orgrimmar")
    S.tick(120.0)
    for b in normal:
        line = S.on_boss_killed(b) or line
    check(S.bests()["dungeon|Ragefire Chasm|normal"]["solo"] == 100.0 and "Your best is 1:40" in line,
          f"a slower go isn't a best ({line})")
    S.on_zone(rfc["parts"][0], "Orgrimmar")
    S.tick(80.0)
    for b in normal:
        line = S.on_boss_killed(b) or line
    check(S.bests()["dungeon|Ragefire Chasm|normal"]["solo"] == 80.0 and "your best, by 0:20" in line,
          f"a faster go is a new best ({line})")

    S.on_zone(rfc["parts"][0], "Orgrimmar")
    S.tick(10.0)
    S.on_zone("Orgrimmar", rfc["parts"][0])
    check(S.attempt() is None, "leaving calls it off")
    S.on_zone(rfc["parts"][0], rfc["parts"][0])
    check(S.attempt() is None, "coming back from inside doesn't start one")
    S.on_zone(rfc["parts"][0], "Orgrimmar")
    S.tick(200.0)
    for b in normal:
        S.on_boss_killed(b, heroic=True)
    check(S.attempt() is not None, "a heroic clear needs its heroic-only boss too")
    S.on_boss_killed(heroic[-1], heroic=True)
    check(S.bests().get("dungeon|Ragefire Chasm|heroic") == {"solo": 200.0}, "heroic is timed apart from normal")

    multi = next((d for d in catalogue() if len(d["parts"]) > 1 and not d["hidden"]), None)
    if multi:
        S.on_zone(multi["parts"][0], "Orgrimmar")
        S.on_zone(multi["parts"][1], multi["parts"][0])
        check(S.attempt() is not None and S.attempt()["id"] == multi["run"],
              f"walking deeper into {multi['run']} keeps the clear going")
        S.on_zone("Orgrimmar", multi["parts"][1])

    # ---------------------------------------------------------------- a raid
    tm = types.SimpleNamespace(raid_saves={})
    import world.travel_manager as TM
    real_get = TM.get_travel_manager
    TM.get_travel_manager = lambda: tm
    rid = "underforge"
    rmaps = R.get(rid)["maps"]
    rbosses = R.get(rid)["bosses"]
    S.on_zone(rmaps[0], "Orgrimmar")
    check(S.attempt() is not None and S.attempt()["kind"] == "raid", "a fresh week's raid starts at its way in")
    S.tick(1800.0)
    S.on_zone(rmaps[1], rmaps[0])
    for b in rbosses[:-1]:
        check(S.on_boss_killed(b) is None, f"{b} down isn't the end")
    S.tick(600.0)
    line = S.on_boss_killed(rbosses[-1])
    check(S.bests().get(f"raid|{rid}") == {"solo": 2400.0} and "40:00" in line, f"its last boss ends it ({line})")
    R.save(rid, tm)["killed"].append(f"boss|{rbosses[0]}")
    S.on_zone(rmaps[0], "Orgrimmar")
    check(S.attempt() is None, "a raid with a boss down this week doesn't start one")
    TM.get_travel_manager = real_get

    # ---------------------------------------------------------------- the Unmapped
    while S.pop_notice():
        pass
    run = types.SimpleNamespace(depth=1, start_depth=1, track="levelling", speed_clock=0.0, speed_group=False)
    said = []
    for d in range(1, 26):
        run.depth = d
        run.speed_clock += 60.0 if d <= 5 else 50.0
        said += S.on_unmapped_depth(run)
    b = S.bests()
    check(b.get("unmapped|five|levelling") == {"solo": 250.0}, f"the fastest five depths ({b.get('unmapped|five|levelling')})")
    check(b.get("unmapped|25|levelling") == {"solo": 1300.0}, "depth 25 from the gate")
    check(len(said) == 6 and S.pop_notice() is None, f"each says so once, in the depth's own lines ({len(said)})")
    run2 = types.SimpleNamespace(depth=10, start_depth=10, track="60", speed_clock=0.0, speed_group=True)
    run2.speed_clock = 40.0
    S.on_unmapped_depth(run2)
    check("unmapped|five|60" not in S.bests(), "a run started at a checkpoint replays it before its first stretch")
    for d in range(11, 16):
        run2.depth = d
        run2.speed_clock += 30.0
        S.on_unmapped_depth(run2)
    check(S.bests().get("unmapped|five|60") == {"group": 150.0} and "unmapped|25|60" not in S.bests(),
          "then times five depths, as a group, and no milestone from a checkpoint")

    # ---------------------------------------------------------------- save and load
    saved = S.to_dict()
    S.reset()
    S.load_dict(saved)
    check(S.bests() == saved["bests"], "bests survive a save")
    S.load_dict({"bests": {"x": {"solo": "bad"}, "y": "no"}})
    check(S.bests() == {"x": {}} or S.bests() == {}, "a bad save is shrugged off")
    S.load_dict(saved)

    # ---------------------------------------------------------------- with a friend
    from coop.session import Session, get_session
    from coop.group import Groups, get_groups
    from coop.speedruns import SpeedChat, get_speed_chat, clean
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47713, bind="127.0.0.1") is None, "host starts")
    kg = get_groups()
    get_speed_chat()
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    SpeedChat(ms, mg)
    ms.join("127.0.0.1:47713")
    zone = {"Marco": "Orgrimmar"}

    def pump(secs=0.5):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            for s, nm in ((co, "Kyle"), (ms, "Marco")):
                s.tick(1 / 30, {"name": nm, "level": 30, "cls": "x", "race": "orc", "gender": "male", "variant": 1,
                                "zone": zone.get(nm, "Orgrimmar"), "x": 50, "y": 50, "f": "down", "busy": None})
            time.sleep(0.005)

    pump(1.2)
    marco = next(p for p in co.peers.values() if p.name == "Marco")
    kyle = next(p for p in ms.peers.values() if p.name == "Kyle")
    kg.groups = {"g1": {"leader": co.id, "members": [co.id, marco.id]}}
    mg.groups = {"g1": {"leader": kyle.id, "members": [kyle.id, ms.id]}}

    S.on_zone(rfc["parts"][0], "Orgrimmar")
    zone["Marco"] = rfc["parts"][0]
    pump(0.6)
    S.tick(1.0)
    check(S.attempt()["group"], "a group mate in the dungeon makes it a group time")
    zone["Marco"] = "Orgrimmar"
    pump(0.4)
    S.tick(64.0)
    before = len(ms.chat)
    for bname in normal:
        S.on_boss_killed(bname)
    pump(0.6)
    check(S.bests()["dungeon|Ragefire Chasm|normal"] == {"solo": 80.0, "group": 65.0},
          "it stays a group time when they step out, apart from your solo best")
    lines = [str(c[2]) if isinstance(c, (list, tuple)) and len(c) > 2 else str(c) for c in list(ms.chat)[before:]]
    check(any(ln.startswith("Kyle set a new best on Ragefire Chasm with a group: 1:05.") for ln in lines),
          f"your group mate hears about a new best ({lines[-1:]})")
    S.pop_notice()

    from coop.profile import _clean_stats
    st = _clean_stats({"speed": {"dungeon|Ragefire Chasm|normal": {"solo": 90, "group": "x"},
                                 "raid|underforge": {"solo": -5}, "nonsense": {"solo": 1},
                                 "unmapped|five|60": {"group": 300.04}}})
    check(st["speed"] == {"dungeon|Ragefire Chasm|normal": {"solo": 90.0}, "unmapped|five|60": {"group": 300.0}},
          f"bests ride on stats, checked on the way in ({st['speed']})")
    check(clean("nope") == {}, "anything else is dropped")

    hidden = next((d for d in catalogue() if d["hidden"]), None)
    if hidden:
        rec = record()
        was = set(rec.discovered)
        rec.discovered.difference_update([hidden["run"]] + list(hidden["parts"]))
        check(S.label(f"dungeon|{hidden['run']}|normal") == "A hidden dungeon",
              "a hidden dungeon you haven't found isn't named")
        rec.discovered.clear()
        rec.discovered.update(was)

    # ---------------------------------------------------------------- the view
    from ui.coop_panel import CoopPanel
    from ui.renderer import Renderer
    from coop.profile import get_profiles
    rend = Renderer()
    f = rend._get_font("small")
    sm = types.SimpleNamespace(player=types.SimpleNamespace(name="Kyle"), get_party=lambda: None)
    get_profiles().stats["Marco"] = _clean_stats({"cls": "Warrior", "speed": {
        "dungeon|Ragefire Chasm|normal": {"solo": 72.0, "group": 65.0}, "raid|underforge": {"group": 2100.0}}})
    panel = CoopPanel(rend, sm)
    panel.tab = "board"
    panel.board_view = "speed"
    screen.fill((10, 12, 26))
    panel.render(screen)
    panel.speed_run = "dungeon|Ragefire Chasm|normal"
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_speedruns_board.png")
    list_box, box = panel.speed_layout
    check(list_box.right < box.x and box.right <= 1280 and list_box.bottom <= 720, "the list and the times sit apart")
    rows = panel.speed_rows(co)
    check(sorted(n for n, *_ in rows) == ["Kyle", "Marco"], f"you and your friend are on it ({[n for n, *_ in rows]})")
    # the longest label any run could have, every one found
    rec = record()
    was = set(rec.discovered)
    rec.discovered.update(d["run"] for d in catalogue())
    labels = [S.label(f"dungeon|{d['run']}|{x}") for d in catalogue() for x in ("normal", "heroic", "timewalking")]
    labels += [S.label(f"raid|{k}") for k in R.raids()]
    labels += [S.label(f"unmapped|{w}|{t}") for w in ("five", "25", "50", "100") for t in ("levelling", "60")]
    rec.discovered.clear()
    rec.discovered.update(was)
    from ui.coop_panel import _fit                 # what the panel draws: a long wing name is cut to fit
    widest = max(f.size(_fit(f, t, list_box.width - 36))[0] for t in labels)
    check(12 + widest <= list_box.width - 16 - 8, f"every run's name fits the list ({widest} px in {list_box.width - 36})")
    name_w = max(210, box.width - 2 * 150 - 30)
    fn = rend._get_font("normal")
    widest_n = max(fn.size(_fit(fn, t, box.width - 32))[0] for t in labels)
    check(16 + widest_n <= box.width - 16, f"the run's name fits on its own line ({16 + widest_n} in {box.width - 16})")
    names_w = max(f.size(n + "  (you)")[0] for n, *_ in rows)
    check(52 + names_w < name_w, "names stay left of the columns")
    check(f.size("offline, last known times")[0] + 52 < name_w, "the offline note stays left of the columns")
    colw = (box.width - name_w - 30) // 2
    check(f.size("9:59:59")[0] < colw - 10, "a long time fits its column")
    check(any(a == "speedrun" for _r, a, _g in panel.hits) and any(a == "srank" for _r, a, _g in panel.hits)
          and any(a == "bview" and g == "speed" for _r, a, g in panel.hits), "the view, its runs and headings click")
    panel.speed_by = "group"
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_speedruns_group.png")
    # a long list scrolls
    real = S._STATE["bests"]
    S._STATE["bests"] = {f"dungeon|{d['run']}|normal": {"solo": 100.0 + i} for i, d in enumerate(catalogue())
                         if not d["hidden"]}
    panel.speed_scroll = 0
    screen.fill((10, 12, 26))
    panel.render(screen)
    first = [g for _r, a, g in panel.hits if a == "speedrun"]
    real_pos = pygame.mouse.get_pos
    pygame.mouse.get_pos = lambda: list_box.center
    panel.handle_event(pygame.event.Event(pygame.MOUSEWHEEL, x=0, y=-3))
    pygame.mouse.get_pos = real_pos
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_speedruns_long.png")
    after = [g for _r, a, g in panel.hits if a == "speedrun"]
    check(all(rr.bottom <= list_box.bottom - 24 for rr, a, _g in panel.hits if a == "speedrun"),
          "the rows stop above the count line")
    check(panel.speed_scroll == 3 and after != first and after[0] == first[3], f"the list scrolls ({panel.speed_scroll})")
    # empty
    S._STATE["bests"] = {}
    get_profiles().stats.clear()
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_speedruns_empty.png")
    S._STATE["bests"] = real

    co.stop(quiet=True)
    ms.stop(quiet=True)
    S.reset()
    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
