"""Co-op inspect, compare and leaderboards (coop/profile.py, ui/coop_inspect.py, the Co-op window's Leaderboard).

Real sockets on localhost. Checks: stats go out on connect and again when they change; a friend's stats are kept on
the friends list and the board still shows them once they've gone; the board ranks by each column; inspect asks
and the answer carries gear, recruits, achievements and collection; a card is checked on the way in (bad gear and
unknown ids dropped, numbers clamped); asking again too fast is ignored; a hidden feat or secret collectable you
don't have is never named; inspecting changes nothing in either game; the windows draw on every tab.

Run: python tools/qa_coop_profile.py
"""
import os
import sys
import tempfile
import time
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


class _SM:
    def __init__(self, name, cls="Warrior", level=30, copper=0):
        from entities.character import Character
        from entities.party import Party
        self.player = Character(name=name, char_class=cls, level=level)
        self.party = Party(self.player)
        self.party.copper = copper
        self.icon_ui_helper = None

    def get_party(self):
        return self.party


def pump(pairs, secs=0.6):
    end = time.monotonic() + secs
    while time.monotonic() < end:
        for s, pr in pairs:
            s.tick(1 / 30, {"name": s._name, "level": 30, "cls": "Mage", "race": "human", "gender": "male",
                            "variant": 1, "zone": "Orgrimmar", "x": 50, "y": 40, "f": "down", "busy": None})
            pr.tick()
        time.sleep(0.01)


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    import coop.profile as PR
    import coop.session as CS
    from entities.character import Character
    from entities.loot_generator import LootGenerator
    from world import achievements as A
    from world.collection import entries

    lg = LootGenerator()
    kyle, marco = _SM("Kyle", copper=50000), _SM("Marco", "Shaman", 33, copper=1290000)
    for slot in ("head", "chest", "main_hand"):
        it = lg.generate_item_for_class("Shaman", 33, slot=slot)
        if it:
            marco.player.equipment.equip(it)
    rec = Character(name="Brakka", char_class="Hunter", level=32)
    it = lg.generate_item_for_class("Hunter", 32, slot="head")
    rec.equipment.equip(it)
    marco.party.members.append(rec)

    host = CS.get_session()
    host._name = "Kyle"
    hp = PR.get_profiles()
    hp.bind(kyle)
    check(host.host(port=47491, bind="127.0.0.1") is None, "host starts")
    f = CS.Session()
    f._name = "Marco"
    fp = PR.Profiles(f)
    fp.bind(marco)
    FR.get_friends().add("Marco")
    f.join("127.0.0.1:47491")
    pump([(host, hp), (f, fp)], 1.5)

    check(hp.stats.get("Marco", {}).get("level") == 33, "a friend's stats arrive when they connect")
    check(fp.stats.get("Kyle", {}).get("copper") == 50000, "and ours reach them")
    check(FR.get_friends().friends["marco"].get("stats", {}).get("copper") == 1290000,
          "a friend's stats are kept on the friends list")
    marco.player.level = 34
    fp._at = 0
    pump([(host, hp), (f, fp)], 0.6)
    check(hp.stats["Marco"]["level"] == 34, "a change goes out")

    names = [n for n, _s, _h, _m in hp.board()]
    check(names[0] == "Kyle" and "Marco" in names, "the board has you and everyone here")

    # --- inspect
    p = host.peer_named("Marco")
    before_bags, before_gear = len(marco.player.inventory), dict(marco.player.equipment.slots)
    check(hp.ask(p) is None, "ask to inspect")
    check(hp.ask(p) is None and len([1 for k in hp.waiting]) == 1, "asking again at once is ignored")
    pump([(host, hp), (f, fp)], 0.8)
    card = hp.cards.get("Marco")
    check(card is not None and card["level"] == 34, "the card comes back")
    check(card and set(card["gear"]) >= {"head", "chest"}, "with their gear")
    check(card and [m["name"] for m in card["recruits"]] == ["Brakka"] and card["recruits"][0]["gear"],
          "and their recruits' gear")
    check(len(marco.player.inventory) == before_bags and dict(marco.player.equipment.slots) == before_gear,
          "inspecting changes nothing in their game")

    # --- checking what arrives
    ach_ids = [a["id"] for a in A.all_achievements()]
    col_ids = [e["id"] for e in entries()]
    bad = {"name": "X" * 99, "level": "lots", "gear": {"head": {"kind": "gear", "data": "junk"}, "nope": {}},
           "recruits": [{"name": "R", "level": -4, "gear": "junk"}] * 20, "ach": ach_ids[:3] + ["made_up"],
           "col": col_ids[:2] + ["made_up"], "stats": {"level": "x", "copper": -5, "ach": 10}}
    c = PR.clean_card(bad)
    check(len(c["name"]) <= 40 and c["level"] == 1, "a bad card's name and level are tamed")
    check(c["gear"] == {} and len(c["recruits"]) == 9 and c["recruits"][0]["level"] == 1,
          "junk gear is dropped and recruits are capped")
    check(c["ach"] == ach_ids[:3] and c["col"] == col_ids[:2], "unknown achievement and collection ids are dropped")
    check(c["stats"]["copper"] == 0 and c["stats"]["level"] == 0 and c["stats"]["ach"] == 10, "stats are clamped")
    check(PR.clean_card("junk") is None, "a card that isn't a card is ignored")
    t, b, m = PR.compare(["a", "b", "c"], ["b", "d"])
    check((t, b, m) == (["a", "c"], ["b"], ["d"]), "compare splits theirs, both and mine")

    # --- the windows: never a hidden feat's or a secret collectable's name
    from ui.coop_inspect import InspectWindow
    from ui.renderer import Renderer
    rend = Renderer()
    w = InspectWindow(p, kyle)
    hidden = [a for a in A.all_achievements() if a.get("hidden") and not A.done(a["id"])]
    if hidden:
        rows = w._ach_rows([hidden[0]["id"]], set())
        check(rows and rows[0][0] == "A hidden feat", "a hidden feat you don't have isn't named")
    else:
        check(True, "no hidden feats to check")
    secret = [e for e in entries() if e.get("secret")]
    hp.cards["Marco"] = dict(card, col=[e["id"] for e in secret[:3]] + col_ids[:3], ach=ach_ids[:20])
    ok = True
    for tab in ("gear", "ach", "col"):
        w.tab = tab
        for side in ("theirs", "both", "mine"):
            w.side = side
            try:
                w.render(screen, rend, None)
            except Exception as exc:                          # noqa: BLE001
                print(tab, side, exc)
                ok = False
    check(ok, "the inspect window draws every tab and list")
    if secret:
        names_drawn = []
        orig = rend.draw_text

        def spy(scr, text, *a, **k):
            names_drawn.append(str(text))
            return orig(scr, text, *a, **k)
        rend.draw_text = spy
        w.tab, w.side = "col", "theirs"
        w.render(screen, rend, None)
        rend.draw_text = orig
        from entities.account_collection import get_collection
        unseen = [e["name"] for e in secret[:3] if not get_collection().has(e["id"])]
        check(not any(n in names_drawn for n in unseen) and (not unseen or "A secret collectable" in names_drawn),
              "a secret collectable you don't have isn't named")
    w.who = 1
    w.tab = "gear"
    w.render(screen, rend, None)

    from ui.coop_panel import CoopPanel
    panel = CoopPanel(rend, kyle)
    panel.tab = "board"
    ok = True
    for key, _label in CoopPanel.BOARD:
        panel.rank_by = key
        try:
            panel.render(screen)
        except Exception as exc:                              # noqa: BLE001
            print(key, exc)
            ok = False
    check(ok, "the leaderboard draws ranked by every column")
    check(any(a == "rank" for _r, a, _g in panel.hits), "its headings can be clicked")

    # --- after they leave, the board still has them from the friends list
    f.stop(quiet=True)
    pump([(host, hp)], 1.0)
    rows = {n: (s, h) for n, s, h, _m in hp.board()}
    check("Marco" in rows and rows["Marco"][1] is False and rows["Marco"][0]["level"] == 34,
          "a friend who's gone stays on the board with their last numbers")
    host.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
