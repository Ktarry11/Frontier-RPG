"""One real game in a process of its own, driven by another program: the co-op tests' player (tools/qa_coop_raid.py and
the rest that want truly separate games, each with its own saves, world, travel record and quest log).

    from coop_player import Player
    kyle = Player("Kyle", "Warrior", 60, recruits=[("Selene", "Priest")])
    kyle.do("print(1)")                 runs code in that game, between frames; returns what it leaves in `out`
    kyle.wait("co.peers", 10)           frames go by until the expression is true

The game runs its own loop (update, render) at 30 frames a second all the while, as it does for a player.
"""
import contextlib
import io
import json
import os
import select
import subprocess
import sys
import tempfile
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Player:
    def __init__(self, name, cls, level, recruits=()):
        env = dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy", PYTHONPATH=f"{ROOT}:{ROOT / 'tools'}",
                   PYTHONDONTWRITEBYTECODE="1")
        self.name = name
        self.err = open(tempfile.mkdtemp() + f"/{name}.log", "w+", encoding="utf-8")
        self.p = subprocess.Popen([sys.executable, __file__, name, cls, str(level), json.dumps(list(recruits))], cwd=ROOT,
                                  env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.err, text=True, bufsize=1)
        self.ready = False

    def _read(self, secs):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            if self.p.poll() is not None:
                break
            if select.select([self.p.stdout], [], [], 0.2)[0]:
                line = self.p.stdout.readline()
                if line.startswith("@@"):
                    return json.loads(line[2:])
        self.err.flush()
        self.err.seek(0)
        raise RuntimeError(f"{self.name}'s game didn't answer:\n" + self.err.read()[-1500:])

    def start(self):
        self._read(240)
        self.ready = True
        return self

    def do(self, code, secs=120):
        self.p.stdin.write(json.dumps(code) + "\n")
        self.p.stdin.flush()
        r = self._read(secs)
        if "error" in r:
            raise RuntimeError(f"in {self.name}'s game:\n{r['error']}")
        return r.get("out")

    def wait(self, expr, secs=20):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            if self.do(f"out = bool({expr})"):
                return True
            time.sleep(0.1)
        return False

    def stop(self, kill=False):
        if kill:
            self.p.kill()
        else:
            with contextlib.suppress(Exception):
                self.p.stdin.close()
                self.p.wait(5)
            self.p.kill()


def _game(name, cls, level, recruits):
    real_out = sys.stdout
    sys.stdout = sys.stderr
    os.environ.setdefault("FRONTIER_QUIET", "1")
    import pygame
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    home = Path(tempfile.mkdtemp(prefix=f"coop_{name}_"))
    import coop.exchange as X
    import coop.friends as FR
    FR.PATH = home / "friends.json"
    X.LEDGER_DIR = home / "ledger"
    X.LEDGER_DIR.mkdir()
    from entities import account_collection as AC
    for k in dir(AC):                                        # the account's own collection file, never the real one
        v = getattr(AC, k)
        if isinstance(v, Path):
            setattr(AC, k, home / v.name)
    from world import atlas as AT
    for k in dir(AT):
        v = getattr(AT, k)
        if isinstance(v, Path) and v.name == "account_atlas.json":
            setattr(AT, k, home / v.name)
    from core.game_state import GameStateManager
    from core.game_states import GameState
    from entities.character import Character
    sm = GameStateManager(screen)
    sm.player = Character(name=name, char_class=cls, level=level)
    zm = sm._live_zone_manager()
    sm.save_game = lambda *a, **k: None
    sm.saving_is_off = True  # the monkeys ask, so they don't call this a refused save
    for n, c in recruits:
        sm.get_party().add_member(Character(name=n, char_class=c, level=level))
    sm.current_state = GameState.OVERWORLD
    from coop.session import get_session
    from coop.group import get_groups
    from coop.dungeon import get_runs
    from coop.fight import get_fights
    co = get_session()
    co._name = name
    g = {"sm": sm, "zm": zm, "co": co, "groups": get_groups(), "runs": get_runs(), "fights": get_fights(), "pygame": pygame,
         "GameState": GameState, "screen": screen, "bot": None, "home": home}
    exec(BOT, g)                                             # noqa: S102

    def say(d):
        real_out.write("@@" + json.dumps(d, default=str) + "\n")
        real_out.flush()

    say({"ready": True})
    clock = pygame.time.Clock()
    while True:
        while select.select([sys.stdin], [], [], 0)[0]:
            line = sys.stdin.readline()
            if not line:
                return
            g["out"] = None
            try:
                exec(json.loads(line), g)                    # noqa: S102
                say({"out": g["out"]})
            except Exception:                                # noqa: BLE001
                say({"error": traceback.format_exc()[-1800:]})
        sm.update(1 / 30)
        sm.render(screen)
        if g["bot"]:
            g["bot"]()
        clock.tick(60)


#: what a player at the keyboard would do, for the tests to switch on: bot = fight_bot
BOT = '''
acted = set()
def key(k):
    sm.states[sm.current_state].handle_event(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode=" ", scancode=0))

def fight_bot():
    """Attack on every turn that's ours, on our own combat screen, and close the result."""
    if sm.current_state != GameState.COMBAT:
        return
    cs = sm.states[GameState.COMBAT]
    eng = cs.combat_engine
    if eng is None:
        return
    if not eng.is_active:
        key(pygame.K_SPACE)
        return
    if fights.guest is not None:
        t = fights.guest.turn
        if not t or fights.guest.sent == t["turn"] or (fights.guest.fid, t["turn"]) in acted:
            return
        a = cs._acting_member()
        if a is None:
            return
        acted.add((fights.guest.fid, t["turn"]))
    else:
        a = cs._acting_member()
        if a is None or eng.current_actor is not a:
            return
    cs._do_action("attack")
    if cs.targeting_mode and cs.targeting_valid_targets:
        cs._execute_ability(a, cs.targeting_mode[0], cs.targeting_valid_targets[0])

def go(zone, x=None, y=None):
    if x is None:
        zm.transition_to_zone(zone, via_portal=False)
    else:
        zm.transition_to_zone(zone, x, y, via_portal=False)

def where():
    return zm.current_zone.name
'''


if __name__ == "__main__":
    with contextlib.suppress(BrokenPipeError):
        _game(sys.argv[1], sys.argv[2], int(sys.argv[3]), json.loads(sys.argv[4]))
