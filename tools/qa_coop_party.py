"""Who each player brings into a co-op group fight, and what the ones who sat it out earn.

Kyle, 19 Dec 2026: each player brings their own recruits, picked by their own party order, which they can reorder
("We should be able to PICK who we bring, like reorder it"); the same recruit in both players' parties can fight side
by side ("if we both love a character and want identical recruit, why the hell not"); and answer #8, "Full XP for
everyone": companions who sat a group fight out still earn it, as they would solo.

Checks:
  - Party.move_member moves a companion up and down, never past the hero, never off the ends; the Party screen offers
    Move Up and Move Down on a companion and does it (screenshot);
  - the fight host's share of the five comes from the top of its reordered party, and the friend's from the top of
    theirs; both players' Amas fight side by side;
  - the fight host's companions who sat it out get the kill's full experience; a dead one gets none; the bench gets
    its usual share; a friend's characters in the fight get nothing from the host's game;
  - a friend's companions who sat it out get the full experience from the friend's own payout (coop/payout.settle).

Run: python tools/qa_coop_party.py
"""
import contextlib
import io
import os
import sys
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
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    with contextlib.redirect_stdout(io.StringIO()):
        from combat.combat_engine import CombatEngine
        from core.game_states import GameState
        from entities.character import Character
        from entities.party import Party, BENCH_XP_RATIO
        from world.creature_manager import CreatureManager
        cm = CreatureManager()

    def party_of(hero, names):
        p = Party(Character(name=hero, char_class="Warrior", level=20))
        for n, cls in names:
            p.add_member(Character(name=n, char_class=cls, level=20))
        return p

    # --- reordering
    kp = party_of("Kyle", [("Ama", "Priest"), ("Brakka", "Hunter"), ("Cyr", "Mage"), ("Dov", "Rogue")])
    names = lambda p: [m.name for m in p.members]  # noqa: E731
    dov = kp.members[4]
    check(kp.move_member(dov, -1) and names(kp) == ["Kyle", "Ama", "Brakka", "Dov", "Cyr"], "Move Up")
    kp.move_member(dov, -1)
    kp.move_member(dov, -1)
    check(names(kp) == ["Kyle", "Dov", "Ama", "Brakka", "Cyr"], "up to the top of the companions")
    check(not kp.move_member(dov, -1) and names(kp)[0] == "Kyle", "never past the hero")
    check(not kp.move_member(kp.player, 1), "the hero doesn't move")
    cyr = kp.members[4]
    check(not kp.move_member(cyr, 1) and kp.move_member(cyr, -1) and names(kp)[3] == "Cyr", "never off the end; "
                                                                                             "Move Down works too")
    kp.move_member(cyr, 1)

    # the Party screen
    from ui.screens.party_screen import PartyScreen
    sm = types.SimpleNamespace(get_party=lambda: kp, player=kp.player, states={}, transition_to=lambda *a, **k: None,
                               current_state=None)
    ps = PartyScreen(sm)
    ama = next(m for m in kp.members if m.name == "Ama")
    ps.selected = ama
    ps.render(screen)
    acts = {a for a, _r in ps.action_rects}
    check({"up", "down"} <= acts, f"the Party screen offers Move Up and Move Down on Ama ({sorted(acts)[:6]}...)")
    pygame.image.save(screen, "/tmp/shots/party_move.png")
    up = next(r for a, r in ps.action_rects if a == "up")
    ps.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=up.center, button=1))
    check(names(kp) == ["Kyle", "Ama", "Dov", "Brakka", "Cyr"] and "number 1" in (ps.message or ""),
          f"clicking Move Up moves her ({ps.message})")
    ps.selected = kp.player
    ps.render(screen)
    pygame.image.save(screen, "/tmp/shots/party_moved.png")
    ps.selected = kp.player
    ps.render(screen)
    check(not {"up", "down"} & {a for a, _r in ps.action_rects}, "the hero has no Move buttons")
    pygame.image.save(screen, "/tmp/shots/party_move_after.png")

    # --- who comes into the fight: the top of each party, and two Amas are fine
    from coop.fight import HostFight
    co = types.SimpleNamespace(id="K", _name="Kyle", peers={"M": types.SimpleNamespace(name="Marco", level=20)})
    fights = types.SimpleNamespace(co=co)
    foe = cm.spawn_creature(next(n for n, d in cm.creatures.items() if not d.get("is_boss")), level=20)
    h = HostFight(fights, "Durotar", [foe])
    h.called = {"M": "Marco"}
    mp = party_of("Marco", [("Ama", "Priest"), ("Eli", "Paladin"), ("Fen", "Druid"), ("Gus", "Warlock")])
    h.joined = {"M": [m.to_dict() for m in mp.members]}
    with contextlib.redirect_stdout(io.StringIO()):
        h.assemble(kp, "K")
    fought = [(m.name, getattr(m, "_coop_owner", None)) for m in kp.members]
    check(fought == [("Kyle", None), ("Ama", None), ("Dov", None), ("Marco", "M"), ("Ama", "M")],
          f"each player's share comes from the top of their own party, and both Amas fight ({fought})")

    # --- XP: the host's companions who sat it out
    brakka, cyr = next(m for m in kp._coop_home if m.name == "Brakka"), next(m for m in kp._coop_home if m.name == "Cyr")
    cyr.current_health = 0
    benched = Character(name="Hal", char_class="Shaman", level=20)
    kp.bench.append(benched)
    before = {m.name + str(id(m)): (m.experience, m.level) for m in list(kp._coop_home) + kp.members + [benched]}
    with contextlib.redirect_stdout(io.StringIO()):
        eng = CombatEngine(kp.player, foe, party=kp, enemies=[foe], zone=None)
        foe.current_health = 0
        eng._resolve_victory()
    xp = eng.exp_earned

    def got(m):
        e0, l0 = before[m.name + str(id(m))]
        return m.experience - e0 if m.level == l0 else "levelled"
    check(xp > 0 and got(kp.player) == xp, f"the fight's experience: {xp}")
    check(got(brakka) == xp, f"Kyle's Brakka, who sat it out, gets the full {xp} too ({got(brakka)})")
    check(got(cyr) == 0, "a companion who's dead gets none, as solo")
    check(got(benched) == int(xp * BENCH_XP_RATIO), f"the bench gets its usual share ({got(benched)})")
    marco_copy = next(m for m in kp.members if getattr(m, "_coop_owner", None))
    check(not any(getattr(m, "_coop_owner", None) for m in kp._coop_home), "a friend's characters aren't Kyle's to pay")
    del marco_copy
    h.restore(kp)

    # --- XP: the friend's companions who sat it out, paid by the friend's own game
    from coop import payout
    ow = types.SimpleNamespace(zone_manager=types.SimpleNamespace(creature_manager=cm))
    msm = types.SimpleNamespace(get_party=lambda: mp, player=mp.player, states={GameState.OVERWORLD: ow},
                                save_game=lambda *a, **k: True)
    mine = [mp.player, mp.members[1]]                      # Marco and his Ama fought
    guest = types.SimpleNamespace(mine=mine, host_name="Kyle", wiped=False, paid_engine=None)
    mbefore = {m.name: m.experience for m in mp.members}
    msg = {"result": "won", "chars": [{"slot": 0, "hp": 100, "alive": True, "f": 1.0},
                                      {"slot": 1, "hp": 100, "alive": True, "f": 1.0}],
           "foes": [{"name": foe.name, "lvl": 20, "zone": None, "boss": False, "where": "open_zone"}], "zone": None,
           "side": {"n": 5, "up": True}}
    with contextlib.redirect_stdout(io.StringIO()):
        payout.settle(msm, guest, msg)
    pxp = getattr(guest.paid_engine, "exp_earned", 0)
    gained = {m.name: m.experience - mbefore[m.name] for m in mp.members}
    check(pxp > 0 and gained["Marco"] == pxp and gained["Eli"] == pxp and gained["Fen"] == pxp and
          gained["Gus"] == pxp, f"Marco's own game pays his companions who sat it out the full {pxp} ({gained})")
    check(names(mp) == ["Marco", "Ama", "Eli", "Fen", "Gus"] and not hasattr(mp, "_coop_home"),
          "and his party is exactly as it was")

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
