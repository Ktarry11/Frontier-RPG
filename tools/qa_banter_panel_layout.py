"""The banter panel never covers anything (ui/banter_panel.py, the overworld's _render_banter).

19 Dec 2026: the panel sat at the screen's bottom edge, over the Mount, Hearth, Eat and Encounters buttons added under
the map after it. Now it sits inside the map's bottom-left corner. Checks, on the real overworld with the longest beat
the panel shows (three rows of the longest banter lines): it stays inside the map; it overlaps none of the buttons
drawn round the map; the co-op chat steps up above it while it's showing; and it lifts over the fishing Cast button.
Screenshots in /tmp/shots.

Run: python tools/qa_banter_panel_layout.py   (one game: not alongside another game harness)
"""
import contextlib
import io
import os
import sys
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


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import ui.screens.overworld_screen  # noqa: F401
    from core.game_state import GameStateManager
    from core.game_states import GameState
    from entities.character import Character
    from world.zone_keys import zone_key
    import world.banter_manager as BM
    with contextlib.redirect_stdout(io.StringIO()):
        g = GameStateManager(screen)
        g.player = Character(name="Kyle", char_class="Druid", level=30)
        zm = g._live_zone_manager()
        org = next(n for n in zm.zones if zone_key(n) == "orgrimmar")
        zm.transition_to_zone(org, via_portal=False)
    g.current_state = GameState.OVERWORLD
    ow = g.states[GameState.OVERWORLD]
    bm = BM.get_banter_manager()
    longest = sorted((ln for lines in bm.by_trigger.values() for ln in lines), key=lambda x: -len(x.text))[:3]
    Path("/tmp/shots").mkdir(exist_ok=True)

    def show(beat_lines):
        bm.current = BM.BanterBeat(beat_lines)
        bm.current.revealed = len(beat_lines)
        bm.current.remaining = 30.0
        for _ in range(2):
            screen.fill((10, 12, 26))
            g.update(1 / 30)
            bm.current.revealed = len(beat_lines)
            g.render(screen)
        return ow._banter_panel.last_rect

    from world.recruit_manager import get_recruit_manager
    rm = get_recruit_manager()
    rows = [(ln.recruit_id, getattr(rm.recruits.get(ln.recruit_id), "name", ln.recruit_id), ln.text) for ln in longest]
    panel = show(rows)
    pygame.image.save(screen, "/tmp/shots/banter_panel_solo.png")
    vr = ow.viewport_rect
    check(panel is not None and vr.contains(panel), f"the panel stays inside the map ({panel} in {vr})")
    hud = [(k, v) for k, v in vars(ow).items() if isinstance(v, pygame.Rect) and not vr.colliderect(v)]
    hits = [k for k, v in hud if panel is not None and panel.colliderect(v)]
    check(len(hud) >= 3 and not hits, f"it covers none of the {len(hud)} buttons round the map {hits}")
    check(panel is not None and panel.right <= vr.right and panel.bottom <= vr.bottom, "nothing runs off the map")
    check(panel is not None and panel.top > vr.centery + 30,
          f"it stays clear of your character in the middle of the map (top {panel.top if panel else None})")

    # the co-op chat steps up above it
    from coop.session import get_session
    co = get_session()
    co._name = "Kyle"
    co.host(port=47691, bind="127.0.0.1")
    co.chat.extend([(time.monotonic(), "Marco", "on my way to the bank", "say"),
                    (time.monotonic(), "Marco", "meet you by the waystone", "say")])
    chat = ow._coop_chat()
    given = []
    real_draw = chat.draw
    chat.draw = lambda scr, ren, area: given.append(pygame.Rect(area)) or real_draw(scr, ren, area)
    panel = show(rows)
    pygame.image.save(screen, "/tmp/shots/banter_panel_coop_chat.png")
    check(panel is not None and given and given[-1].bottom <= panel.top,
          f"the co-op chat is drawn above the panel while it's showing (chat area ends {given[-1].bottom if given else None},"
          f" panel starts {panel.top if panel else None})")
    bm.current = None
    for _ in range(2):
        g.update(1 / 30)
        g.render(screen)
    check(given and given[-1] == vr, "and back at the foot of the map once it's gone")
    chat.draw = real_draw
    co.stop(quiet=True)
    co.chat.clear()

    # the fishing Cast button
    ow.cast_button_rect = None
    real = ow._render_cast_button

    def fake_cast(screen_):
        r = pygame.Rect(0, 0, 210, 34)
        r.midbottom = (vr.centerx, vr.bottom - 14)
        pygame.draw.rect(screen_, (18, 34, 48), r, border_radius=6)
        ow.cast_button_rect = r
    ow._render_cast_button = fake_cast
    panel = show(rows)
    pygame.image.save(screen, "/tmp/shots/banter_panel_cast.png")
    check(panel is not None and ow.cast_button_rect is not None and not panel.colliderect(ow.cast_button_rect),
          "it lifts over the fishing Cast button")
    ow._render_cast_button = real

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
