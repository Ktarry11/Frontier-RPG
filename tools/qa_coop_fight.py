"""Co-op group fights and Need/Greed (coop/fight.py, coop/payout.py, coop/rolls.py, ui/coop_fight.py,
ui/coop_rolls.py, the combat screen's co-op hooks).

Two games over real sockets on localhost: Kyle hosts a full game; Marco is a second session with his own party.
Checks: the recruit split; a friend's characters join the fight, and a save mid-fight never holds them; the host
can't play a friend's turn; a friend's ability that needs a target asks for one and lands on it; full XP in both
games for a win; the host's party comes back afterwards; a loss is a wipe in both games; Need beats Greed, a tie
rolls again, all-pass returns the item, the time limit counts as a pass, a friend's win goes by co-op mail and the
host's loot list loses it; a friend who drops mid-fight hands their characters to the host; a fight whose host
drops ends cleanly for the friend; the friend's game mirrors the whole fight (with their own characters as their own
objects) for the real combat screen to draw; the roll frames draw.

Run: python tools/qa_coop_fight.py
"""
import contextlib
import io
import os
import random
import sys
import tempfile
import time
import types
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pygame  # noqa: E402

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.exchange as X
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    X.LEDGER_DIR = Path(tempfile.mkdtemp())
    from coop.fight import allot

    # --- the recruit split
    check(allot(["K", "M"], {"K": 1, "M": 1}, "K") == {"K": 1, "M": 1}, "two players, one recruit each")
    check(allot(["K", "M"], {"K": 4, "M": 4}, "K") == {"K": 2, "M": 1}, "the leader commands the odd one")
    check(allot(["K", "M"], {"K": 4, "M": 4}, "M") == {"K": 1, "M": 2}, "whoever leads")
    check(allot(["K", "M", "J"], {"K": 4, "M": 4, "J": 4}, "J") == {"K": 1, "M": 0, "J": 1}, "three players")
    check(allot(["K", "M"], {"K": 0, "M": 4}, "K") == {"K": 0, "M": 3}, "a player short of recruits leaves the spare")
    check(allot(list("ABCDE"), {c: 4 for c in "ABCDE"}, "A") == {c: 0 for c in "ABCDE"}, "five players: no recruits")

    # --- two games
    from core.game_state import GameStateManager
    from core.game_states import GameState
    from entities.character import Character
    from entities.party import Party
    from world.zone_keys import zone_key
    with contextlib.redirect_stdout(io.StringIO()):
        sm = GameStateManager(screen)
        sm.player = Character(name="Kyle", char_class="Warrior", level=24)
        zm = sm._live_zone_manager()
        name = next(n for n in zm.zones if zone_key(n) == "durotar")
        zm.transition_to_zone(name, via_portal=False)
    sm.save_game = lambda *a, **k: None
    sm.get_party().add_member(Character(name="Selene", char_class="Priest", level=24))
    zm.player_x, zm.player_y = 60, 120
    sm.current_state = GameState.OVERWORLD
    from coop.fight import Fights, get_fights
    from coop.group import Groups, get_groups
    from coop.rolls import Rolls, get_rolls
    from coop.session import Session, get_session
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47591, bind="127.0.0.1") is None, "host starts")

    def guest_game():
        ms = Session()
        ms._name = "Marco"
        mg = Groups(ms)
        mf = Fights(ms, mg)
        mr = Rolls(ms)
        mp = Character(name="Marco", char_class="Shaman", level=24)
        mparty = Party(mp)
        mparty.add_member(Character(name="Brakka", char_class="Hunter", level=24))
        gsm = types.SimpleNamespace(current_state=GameState.OVERWORLD,
                                    states={GameState.OVERWORLD: types.SimpleNamespace(zone_manager=zm)},
                                    player=mp, get_party=lambda: mparty, save_game=lambda: None, wipes=0,
                                    transition_to=lambda st: None, last_combat=None)
        gsm.resolve_wipe = lambda: setattr(gsm, "wipes", gsm.wipes + 1)
        mf.bind(gsm)
        mr.bind(gsm)
        ms.join("127.0.0.1:47591")
        return types.SimpleNamespace(s=ms, g=mg, f=mf, r=mr, p=mp, party=mparty, sm=gsm, alive=True)

    M = guest_game()

    def frame(n=1):
        for _ in range(n):
            if M.alive:
                M.s.tick(1 / 30, {"name": "Marco", "level": 20, "cls": "Shaman", "race": "tauren", "gender": "male",
                                  "variant": 4, "zone": name, "x": 62, "y": 121, "f": "left", "busy": None,
                                  "hp": M.p.current_health, "mhp": M.p.health})
                M.g.tick()
                M.f.tick()
                M.r.tick()
            sm.update(1 / 30)
            sm.render(screen)
            time.sleep(0.005)

    frame(40)
    get_groups().invite(co.peer_named("Marco"))
    frame(8)
    M.g.answer(True)
    frame(8)
    check(get_groups().mine() is not None and len(get_groups().mine()["members"]) == 2, "Kyle and Marco group up")
    cm = zm.creature_manager
    pool = sorted(n for n, d in cm.creatures.items() if not d.get("is_boss") and
                  18 <= (d.get("level_range") or [0, 0])[0] <= 22)

    def fight(level, count, play, force_gear=False, drop_guest_at=None, weak=False):
        """Run one fight to its end. play(actor, guest) chooses for Marco's turns."""
        random.seed(7)
        foes = [cm.spawn_creature(n, level=level, zone_name=None) for n in pool[:count]]
        if weak:                                   # a sure win: XP goes by level, not by how much health they had
            for f in foes:
                f.current_health = max(1, f.max_health // 4)
        sm.current_enemy, sm.current_enemies = foes[0], foes
        sm.transition_to(GameState.COMBAT)
        cs = sm.states[GameState.COMBAT]
        info = {"guest_turns": 0, "host_turns": 0, "blocked": True, "picked": False, "saved_clean": None}
        patched = False
        last = None
        for step in range(4000):
            frame(1)
            eng = cs.combat_engine
            if eng is None:
                continue
            if not patched:
                patched = True
                info["fighters"] = [(c.name, getattr(c, "_coop_owner", None) is not None) for c in eng.allies]
                d = sm.get_party().to_dict()
                info["saved_clean"] = [m["name"] for m in d["members"]]
                if force_gear:
                    from entities.loot_generator import LootGenerator
                    orig = eng._resolve_victory

                    def rv():
                        orig()
                        it = LootGenerator().generate_item_for_class("Shaman", 20, slot="chest")
                        sm.player.inventory.append(it)
                        eng.loot_gained.append(it)
                        info["gear"] = it
                    eng._resolve_victory = rv
            if not eng.is_active:
                break
            actor = eng.current_actor
            if actor is None:
                continue
            if getattr(actor, "_coop_owner", None):
                if cs._acting_member() is not None:
                    info["blocked"] = False
                g = M.f.guest
                if drop_guest_at is not None and info["guest_turns"] >= drop_guest_at and M.alive:
                    M.s.stop(quiet=True)
                    M.alive = False
                    continue
                if g and g.turn and (g.turn["turn"], bool(g.pick)) != last:
                    last = (g.turn["turn"], bool(g.pick))
                    if g.pick:
                        info["picked"] = True
                        if g.pick["kind"] == "target":
                            M.f.act(g.pick["do"], target=g.pick["valid"][0])
                        else:
                            M.f.act(g.pick["do"], hand="main")
                    else:
                        info["guest_turns"] += 1
                        play(actor, g)
            elif cs._acting_member() is actor:
                info["host_turns"] += 1
                cs._do_action("attack")
        frame(10)
        info["engine"] = cs.combat_engine
        info["screen"] = cs
        return info

    def close(cs):
        cs.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, mod=0, unicode=" ", scancode=0))
        frame(3)

    def ability_play(actor, g):
        # an enemy-targeted ability off the bar when there is one, else Attack
        for aid, ready, _cd in g.turn["bar"]:
            ab = actor.ability_book.get_ability(aid)
            if ready and getattr(ab, "target_type", "") == "enemy":
                M.f.act(aid)
                return
        M.f.act("attack")

    # --- a win
    xp0 = (sm.player.experience, M.p.experience, M.party.members[1].experience)
    w = fight(21, 2, ability_play, force_gear=True, weak=True)
    eng, cs = w["engine"], w["screen"]
    check(w["fighters"] == [("Kyle", False), ("Selene", False), ("Marco", True), ("Brakka", True)],
          "both games' characters fight, two each")
    check(w["saved_clean"] == ["Selene"], "a save in the middle of the fight holds only Kyle's own party")
    check(w["blocked"], "the host can't play a friend's turn")
    check(w["guest_turns"] > 0 and w["host_turns"] > 0, "both games took turns")
    check(w["picked"], "a friend's ability that needs a target asked for one")
    check(eng.victory, "the group won")
    gained_k = sm.player.experience - xp0[0]
    gained_m = M.p.experience - xp0[1]
    check(gained_k > 0 and gained_m == gained_k, f"full XP in both games ({gained_k} and {gained_m})")
    check(M.party.members[1].experience - xp0[2] == gained_m, "the friend's recruit who fought gets it too")
    check(M.f.guest is not None and M.f.guest.payout and "won" in M.f.guest.payout[0][0], "the friend sees the result")
    side = (M.f.guest.end or {}).get("side") if M.f.guest is not None else None
    check(side is not None and side.get("n") == len(eng.party.members) and side.get("up") ==
          all(m.is_alive() for m in eng.party.members),
          f"the result carries the whole fight's side, for the friend's challenges ({side})")
    gear = w.get("gear")
    check(gear is not None and gear not in sm.player.inventory and gear not in eng.loot_gained,
          "the dropped gear left the host's bags and loot list for the roll")
    rolls = get_rolls()
    check(rolls.mine and M.r.mine, "both games have a roll window")
    for rid in list(rolls.mine):
        rolls.pick(rid, "greed")
    for rid in list(M.r.mine):
        M.r.pick(rid, "need")
    frame(10)
    res = [m["result"] for m in M.r.mine.values()]
    check(res and res[0].startswith("You won") and "Need" in res[0], "Need beats Greed")
    out = get_exchange_out()
    check(any(o["to"] == "Marco" and gear is not None and gear.name in o["subject"] for o in out),
          "a friend's win goes by co-op mail")
    # the friend's mirror of the fight (drawn by the real combat screen) and the roll frames
    gm = M.f.guest.mirror if M.f.guest else None
    check(gm is not None and [c.name for c in gm.allies] == ["Kyle", "Selene", "Marco", "Brakka"],
          "the friend's game built a mirror of the whole fight")
    check(gm is not None and gm.allies[2] is M.p and gm.allies[3] is M.party.members[1],
          "the friend's own characters are their own objects in it")
    if gm is not None and M.f.guest.snap:
        from coop.mirror import apply
        apply(gm, M.f.guest.snap)                      # what the combat screen does with each snapshot
    check(gm is not None and all(a.current_health == b.current_health for a, b in zip(gm.allies, w["engine"].allies)),
          "the mirror's health matches the host's fight")
    check(gm is not None and getattr(gm, "_coop_mirror", False) and not getattr(gm.allies[2], "_coop_owner", None),
          "the friend's own characters aren't tagged as someone else's (so they still save)")
    from ui.coop_rolls import RollFrames
    try:
        RollFrames().draw(screen, cs.renderer, None, M.p, rolls=M.r)
        ok = True
    except Exception as exc:                                 # noqa: BLE001
        print(exc)
        ok = False
    check(ok, "the roll frames draw")
    close(cs)
    check([m.name for m in sm.get_party().members] == ["Kyle", "Selene"] and get_fights().hosting is None,
          "the host's party is back as it was")
    M.f.guest_done()

    # --- rolls on their own: a tie rolls again, everyone passing, the time running out
    from world.market import goods as G
    seq = iter([50, 50, 30, 90])
    real = random.randint
    random.randint = lambda a, b: next(seq)
    try:
        it = __import__("entities.loot_generator", fromlist=["x"]).LootGenerator().generate_item_for_class(
            "Warrior", 20, slot="head")
        rolls.start([G.pack(it)], {co.id: "Kyle", M.s.id: "Marco"})
        frame(4)
        for rid in list(rolls.open):
            rolls.pick(rid, "need")
        for rid in list(M.r.mine):
            if not M.r.mine[rid]["result"]:
                M.r.pick(rid, "need")
        frame(8)
    finally:
        random.randint = real
    last_res = [m["result"] for m in rolls.mine.values() if m["result"]]
    check(any("Marco won" in r and "90" in r for r in last_res), "a tie rolls again between the tied")
    bags = len(sm.player.inventory)
    it2 = __import__("entities.loot_generator", fromlist=["x"]).LootGenerator().generate_item_for_class(
        "Warrior", 20, slot="legs")
    rolls.start([G.pack(it2)], {co.id: "Kyle", M.s.id: "Marco"})
    frame(4)
    for rid in [r for r in rolls.open]:
        rolls.pick(rid, "pass")
    for rid in [r for r, m in M.r.mine.items() if not m["result"] and not m["pick"]]:
        M.r.pick(rid, "pass")
    frame(8)
    check(len(sm.player.inventory) == bags + 1, "when everyone passes, it goes back to the host")
    it3 = __import__("entities.loot_generator", fromlist=["x"]).LootGenerator().generate_item_for_class(
        "Warrior", 20, slot="feet")
    rolls.start([G.pack(it3)], {co.id: "Kyle", M.s.id: "Marco"})
    frame(3)
    for r in rolls.open.values():
        r.opened -= 1000
    frame(4)
    check(not rolls.open, "the time running out counts as a pass")

    # --- loot rules: gear under the rule goes round in turn, no roll
    from coop.group import get_groups as _gg
    get_groups().set_loot("rare")
    frame(6)
    check(M.g.loot_rule() == "rare", "the leader sets the loot rule to blue and up")
    from entities.loot_generator import LootGenerator as _LG
    whites = []
    for slot in ("head", "legs", "feet", "hands"):
        it = _LG().generate_item_for_class("Warrior", 20, slot=slot)
        it.rarity = "common"
        whites.append(G.pack(it))
    before_open = len(rolls.open)
    out_before = len(get_exchange_out())
    bags_before = len(sm.player.inventory)
    got = rolls.round_robin(whites, {co.id: "Kyle", M.s.id: "Marco"})
    frame(6)
    check(len(rolls.open) == before_open, "gear under the rule isn't rolled for")
    check([w for w, _i in got] in (["Kyle", "Marco", "Kyle", "Marco"], ["Marco", "Kyle", "Marco", "Kyle"]),
          "it goes round the fighters in turn")
    check(len(sm.player.inventory) == bags_before + 2 and len(get_exchange_out()) == out_before + 2,
          "each piece lands with its owner (the host's in the bags, Marco's by mail)")
    check(any("(their turn)" in t for _w, _n, t, k in M.s.chat if k == "system"), "everyone is told who got what")
    from coop.fight import RARITY_ORDER, _rarity
    check(RARITY_ORDER.index(_rarity(whites[0])) < RARITY_ORDER.index("rare"), "a white piece is under blue and up")
    get_groups().set_loot("uncommon")
    frame(6)
    # hovering a roll shows the card, the upgrade line and what's worn now
    from ui.coop_rolls import RollFrames
    rf = RollFrames(party_of=lambda p: [p])
    try:
        rf._card(screen, cs.renderer, whites[0], sm.player, (400, 200))
        ok = True
    except Exception as exc:                                 # noqa: BLE001
        print(exc)
        ok = False
    check(ok, "a roll's hover card draws")

    # --- a loss: a wipe in both games
    lost = fight(30, 3, lambda actor, g: M.f.act("attack"))
    check(not lost["engine"].victory and not getattr(lost["engine"], "fled", False), "the group lost")
    g = M.f.guest
    check(g is not None and getattr(g, "wiped", False), "the friend's game knows it's a wipe")
    M.f.guest_done()
    check(M.f.guest is None and [m.name for m in M.party.members] == ["Marco", "Brakka"],
          "closing the fight gives the friend their own party back")
    close(lost["screen"])
    check(sm.current_state == GameState.SPIRIT_REST, "and the host's too")
    sm.current_state = GameState.OVERWORLD
    for m in sm.get_party().members + M.party.members:
        m.current_health = m.health

    # --- a friend who drops mid-fight
    d = fight(21, 1, lambda actor, g: M.f.act("attack"), drop_guest_at=1, weak=True)
    eng = d["engine"]
    check(eng is not None and not eng.is_active and eng.victory, "the host finishes the fight on its own")
    check(not any(getattr(c, "_coop_owner", None) for c in eng.allies), "and played the friend's characters")
    close(d["screen"])
    check([m.name for m in sm.get_party().members] == ["Kyle", "Selene"], "the host's party is back")

    # --- a fight whose host drops, from the friend's side
    M2 = guest_game()
    from coop.fight import GuestFight
    frame(30)
    M2.f.guest = GuestFight("x:1", co.id, "Kyle", [M2.p])
    co.stop(quiet=True)
    for _ in range(40):
        M2.s.tick(1 / 30, None)
        M2.f.tick()
        time.sleep(0.01)
    check(M2.f.guest.end is not None and "lost touch" in M2.f.guest.payout[0][0], "a fight whose host drops ends "
                                                                                 "cleanly for the friend")
    M2.s.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


def get_exchange_out():
    from coop.exchange import get_exchange
    return list(get_exchange().ledger.get("out") or [])


if __name__ == "__main__":
    sys.exit(main())
