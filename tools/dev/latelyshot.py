"""The Relationships tab's "Lately:" line for one recruit at each point on his arc.

    python3 tools/dev/latelyshot.py <out_dir> [recruit_id]
"""
import contextlib, io, os, sys, types
os.environ.setdefault("SDL_VIDEODRIVER", "dummy"); os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, ".")
import pygame
pygame.init(); screen = pygame.display.set_mode((1280, 720))
from ui.renderer import Renderer
from ui.screens.party_screen import PartyScreen
from world.bond_manager import get_bond_manager
with contextlib.redirect_stdout(io.StringIO()):
    bm = get_bond_manager()
g = bm.rel.groups
rid = sys.argv[2] if len(sys.argv) > 2 else "graham_warlock"
bm.bonds[rid].stage = 3
ps = PartyScreen.__new__(PartyScreen); ps.renderer = Renderer()
member = types.SimpleNamespace(recruit_id=rid, name=bm.name_of(rid))
party = types.SimpleNamespace(members=[member], player=None)
panel = pygame.Rect(400, 80, 820, 560)
for tag, st in (("0_before", {"stage": 0}), ("1_fence", {"stage": 1, "lean": 0.1}),
                ("2_lean", {"stage": 1, "lean": 2.0}), ("3_lean_alt", {"stage": 1, "lean": -2.0}),
                ("4_set_alt", {"stage": 2, "path": "alt"}), ("5_done", {"stage": 3, "path": "primary"}),
                ("6_done_alt", {"stage": 3, "path": "alt"})):
    g.arc_state[rid] = dict(st)
    screen.fill((18, 18, 24)); pygame.draw.rect(screen, (30, 30, 38), panel)
    ps._render_relations(screen, member, party, panel, panel.y + 10)
    pygame.image.save(screen.subsurface(panel).copy(), f"{sys.argv[1]}/{rid}_{tag}.png")
print("saved", rid)
