#!/usr/bin/env python3
"""What you're walking about as (27 Dec 2026).

    PYTHONPATH=. python3 tools/qa_coop_worn.py [--shot out.png]

Kyle, 27 Dec 2026: "Players who are shape shifted can still use a monster sprite, right. Like a druid in bearform can still be in bear form but rocking a creature sprite skin?" Checks:
  1  a druid in Bear Form who puts a creature skin on is drawn as the creature, and is still in Bear Form, with the bear's numbers; shifting to Cat Form keeps the skin; taking it off shows the cat
  2  a friend in co-op sees the same: the body, the bear, the skin over the bear, and the mount over all of it
  3  a bad message (ids that aren't ours, paths, the wrong types) draws the friend's own body
--shot writes the row of pictures: your own map above, a friend's below.
"""
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def main():
    import pygame
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import world.collection as C
    from core.game_state import GameState, GameStateManager
    from coop.session import Peer, get_session
    from entities.character import Character
    from world.travel_manager import get_travel_manager
    sm = GameStateManager(screen)
    p = sm.player = Character(name="Kyle", char_class="Druid", level=60)
    sm.transition_to(GameState.OVERWORLD)
    ov, tm = sm.states[GameState.OVERWORLD], get_travel_manager()
    zm = ov.zone_manager
    zm.transition_to_zone("Orgrimmar", 60, 60, via_portal=False)
    walk = zm.current_zone.is_walkable
    x, y = min(((x, y) for y in range(20, 100) for x in range(20, 100) if all(walk(x + i, y + j) for i in range(-2, 6) for j in range(-3, 2))), key=lambda q: abs(q[0] - 60) + abs(q[1] - 60))
    zm.transition_to_zone("Orgrimmar", x, y, via_portal=False)
    bodies = {e["id"] for e in C.entries() if e["kind"] == "form" and not e["effect"].get("look_of") and C.art_ready(e["id"])}
    skin = next(e["id"] for e in C.entries() if e["id"] in bodies and C.form_facing_path(e["id"], "down"))
    C.collection().learned[skin] = 1
    mount = next(e["id"] for e in C.entries() if e["kind"] == "mount") if any(e["kind"] == "mount" for e in C.entries()) else None
    co = get_session()
    pal = Peer("pal")
    pal.name, pal.zone, pal.x, pal.y, pal.draw_x, pal.draw_y = "Marco", "Orgrimmar", x + 3, y, float(x + 3), float(y)
    pal.race, pal.gender = p.race, p.gender
    drawn, shots = [], []

    from ui import sprite_loader as SL
    real = SL.get_form_sprite

    def spy(path, facing, h):
        drawn.append(path)
        return real(path, facing, h)
    SL.get_form_sprite = spy
    was = co.mode
    co.peers["pal"] = pal

    def look(what):
        co._apply("pal", {"t": "look", "name": "Marco", "level": 60, "race": p.race, "gender": p.gender, "worn": C.worn_now(p, tm)})
        drawn.clear()
        for _ in range(3):
            sm.update(0.05)
            pal.draw_x, pal.draw_y = float(x + 3), float(y)
            sm.render(screen)
        shots.append(screen.copy())
        return list(drawn)

    try:
        check(not look("body"), "in your own body nothing's drawn as a form")
        p.shift_form("bear")
        got = look("bear")
        check(got.count("assets/forms/bear_down.png") >= 2 and len(set(got)) == 1, f"Bear Form is a bear, on your map and on a friend's: {set(got)}")
        hp = p.max_hp() if callable(getattr(p, "max_hp", None)) else None
        tm.active_form = skin
        got, want = look("skin"), C.form_facing_path(skin, "down")
        check(got[-1] == want and want in got, f"the skin's drawn over the bear: {got[-3:]}")
        check(p.current_form == "bear", "and the druid's still in Bear Form")
        check(hp is None or hp == p.max_hp(), "with the bear's health")
        check(C.worn_picture(pal.worn, "down")[0] == want, f"a friend sees the skin: {pal.worn}")
        ok, _ = p.shift_form("cat")
        check(ok and p.current_form == "cat" and tm.active_form == skin, "shifting to Cat Form keeps the skin on")
        tm.active_form = None
        got = look("cat")
        check(set(got) == {"assets/forms/cat_down.png"}, f"and taking the skin off shows the cat: {set(got)}")
        pal.worn = {}
        co._apply("pal", {"t": "look", "worn": {"form": "cat", "skin": skin, "mount": "wolf_brown"}})
        check(C.worn_picture(pal.worn, "left") is None and pal.worn.get("mount") == "wolf_brown", "a mount hides the form and the skin")
        # 3
        for bad in (None, 7, "bear", [], {"form": "../../x", "skin": "nope", "mount": "../a"}, {"form": 3, "look": {}, "skin": ["a"], "mount": 1}, {"form": "bear", "look": skin}):
            co._apply("pal", {"t": "look", "worn": bad})
            pic = C.worn_picture(pal.worn, "down")
            check(pic is None or pic[0] == "assets/forms/bear_down.png", f"a bad message draws nothing odd: {bad}")
    finally:
        SL.get_form_sprite = real
        co.peers.pop("pal", None)
        co.mode = was
    if "--shot" in sys.argv:
        vw = screen.get_width() * 0.32
        out = pygame.Surface((int(len(shots) * 330), 260))
        for i, s in enumerate(shots):
            out.blit(s, (i * 330, 0), pygame.Rect(int(vw) - 90, 170, 325, 260))
        pygame.image.save(out, sys.argv[sys.argv.index("--shot") + 1])
        pygame.image.save(shots[2], "/tmp/worn_full.png")
    print(f"{len(FAILS)} failures" if FAILS else "OK: what you're wearing shows, on your map and on a friend's.")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
