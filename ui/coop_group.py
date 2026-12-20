"""Co-op groups on screen (coop/group.py): the group frames under your party, the invite banner, and the leader's
menu on a frame.

GROUP FRAMES sit in the right-hand column under your own party, one compact frame for each other member: a gold crown
on the leader, their name and level, their health, and where they are (here, another zone, or what they're busy
with). The heading has Leave, and under it the group's loot rule, which the leader can change (coop/group.LOOT_RULES).
Clicking a frame opens a small menu: Inspect for anyone, and Make leader and Remove for the leader.
"""
import pygame

from ui import frontier_kit as K
from ui import theme

FRAME_H = 40


def _crown(screen, x, y, colour=(255, 214, 120)):
    pts = [(x, y + 9), (x + 2, y + 2), (x + 5, y + 6), (x + 8, y), (x + 11, y + 6), (x + 14, y + 2), (x + 16, y + 9)]
    pygame.draw.polygon(screen, (40, 26, 6), [(px, py + 1) for px, py in pts])
    pygame.draw.polygon(screen, colour, pts)
    pygame.draw.line(screen, colour, (x, y + 10), (x + 16, y + 10), 2)


class GroupFrames:
    def __init__(self):
        self.hits = []          # (rect, action, peer)
        self.menu = None        # GroupMenu

    def draw(self, screen, renderer, x, y, width, my_zone):
        """Draw under the party; returns the y below."""
        from coop.group import get_groups
        self.hits = []
        gr = get_groups()
        g = gr.mine()
        if not g:
            self.menu = None
            return y
        lead = g["leader"] == gr.co.id
        head = "GROUP" + ("  (you lead)" if lead else "")
        renderer.draw_text(screen, head, (x + 2, y), font_size=11, color=K.GOLD_TEXT if lead else theme.TEXT_DIM)
        hw = renderer._get_font(None, 11).size(head)[0]
        leave = pygame.Rect(x + width - 58, y - 3, 58, 18)
        pygame.draw.line(screen, theme.FRAME_INNER, (x + hw + 10, y + 8), (leave.x - 6, y + 8))
        on = leave.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(screen, (40, 24, 20) if on else (24, 18, 22), leave, border_radius=8)
        pygame.draw.rect(screen, (170, 110, 90) if on else K.GOLD_DIM, leave, 1, border_radius=8)
        renderer.draw_text(screen, "Leave", (leave.centerx, leave.y + 2), font_size=11,
                           color=(240, 190, 170) if on else theme.TEXT, center=True)
        self.hits.append((leave, "leave", None))
        y += 18
        # THE LOOT RULE: what's rolled for, in that quality's colour; the leader can change it
        from coop.group import LOOT_RULES
        rule = gr.loot_rule()
        label = dict(LOOT_RULES).get(rule, rule)
        colour = {"common": (235, 235, 235), "uncommon": (30, 255, 0), "rare": (60, 140, 235),
                  "epic": (170, 90, 245)}.get(rule, theme.TEXT)
        renderer.draw_text(screen, "Loot rule:", (x + 2, y), font_size=11, color=theme.TEXT_DIM)
        lw = renderer._get_font(None, 11).size("Loot rule: ")[0]
        renderer.draw_text(screen, label, (x + 2 + lw, y), font_size=11, color=colour)
        if lead:
            change = pygame.Rect(x + width - 58, y - 3, 58, 18)
            on = change.collidepoint(pygame.mouse.get_pos())
            pygame.draw.rect(screen, (34, 28, 16) if on else (24, 18, 22), change, border_radius=8)
            pygame.draw.rect(screen, K.GOLD if on else K.GOLD_DIM, change, 1, border_radius=8)
            renderer.draw_text(screen, "Change", (change.centerx, change.y + 2), font_size=11,
                               color=K.GOLD_TEXT if on else theme.TEXT, center=True)
            self.hits.append((change, "loot", None))
        y += 18
        small = renderer._get_font("small")
        for p in gr.mates():
            rect = pygame.Rect(x, y, width, FRAME_H)
            hover = rect.collidepoint(pygame.mouse.get_pos())
            K.card(renderer, screen, rect, selected=hover)
            nx = rect.x + 8
            if p.id == g["leader"]:
                _crown(screen, nx, rect.y + 5)
                nx += 21
            renderer.draw_text(screen, p.name, (nx, rect.y + 3), size="small", color=K.FRIEND)
            lv = f"Lv {p.level}"
            renderer.draw_text(screen, lv, (rect.right - 8 - small.size(lv)[0], rect.y + 3), size="small",
                               color=theme.TEXT_DIM)
            # health
            bar = pygame.Rect(rect.x + 8, rect.y + 24, 108, 8)
            pygame.draw.rect(screen, (16, 10, 12), bar, border_radius=3)
            if p.mhp:
                f = bar.copy()
                f.w = max(0, min(bar.w, bar.w * p.hp // p.mhp))
                col = (90, 200, 110) if p.hp * 3 > p.mhp else (220, 90, 70)
                pygame.draw.rect(screen, col if p.hp else (80, 80, 90), f, border_radius=3)
            pygame.draw.rect(screen, (60, 52, 40), bar, 1, border_radius=3)
            if p.busy:
                where, wcol = p.busy, (200, 190, 160)
            elif p.zone == my_zone:
                where, wcol = "nearby", theme.OK
            else:
                where, wcol = p.where or "away", theme.TEXT_DIM
            room = rect.right - 8 - (bar.right + 10)
            while small.size(where)[0] > room and len(where) > 4:
                where = where[:-2].rstrip() + "."
            renderer.draw_text(screen, where, (rect.right - 8 - small.size(where)[0], rect.y + 20), size="small",
                               color=wcol)
            self.hits.append((rect, "frame", p))
            y += FRAME_H + 4
        return y + 4

    def handle_event(self, event, sm):
        """A line to show, ("inspect", peer), True (taken) or None."""
        from coop.group import get_groups
        gr = get_groups()
        if self.menu is not None:
            res = self.menu.handle_event(event)
            if res is not None:
                self.menu = None
                return res if res != "close" else True
            return None
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            for rect, action, peer in self.hits:
                if rect.collidepoint(event.pos):
                    if action == "leave":
                        return gr.leave() or True
                    if action == "loot":
                        self.menu = LootMenu(gr.loot_rule(), (rect.x - 256, rect.y))
                        return True
                    self.menu = GroupMenu(peer, gr.is_leader(), (rect.x - 196, rect.y))
                    return True
        return None

    def render_menu(self, screen, renderer):
        if self.menu is not None:
            self.menu.render(screen, renderer)


class GroupMenu:
    def __init__(self, peer, lead, pos):
        self.peer = peer
        x, y = max(8, pos[0]), pos[1]
        rows = 3 if lead else 1
        self.rect = pygame.Rect(x, y, 190, 50 + rows * 42)
        self.btns = [("inspect", K.KitButton((x + 12, y + 44, 166, 36), "Inspect"))]
        if lead:
            self.btns.append(("promote", K.KitButton((x + 12, y + 86, 166, 36), "Make leader", gold=True)))
            self.btns.append(("kick", K.KitButton((x + 12, y + 128, 166, 36), "Remove")))

    def handle_event(self, event):
        from coop.group import get_groups
        for action, b in self.btns:
            if b.clicked(event):
                if action == "inspect":
                    return ("inspect", self.peer)
                gr = get_groups()
                return (gr.promote(self.peer) if action == "promote" else gr.kick(self.peer)) or "close"
        if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            return "close"
        return None

    def render(self, screen, renderer):
        K.toast_box(renderer, screen, self.rect)
        K.frame(screen, self.rect)
        renderer.draw_text_shadow(screen, self.peer.name, (self.rect.centerx, self.rect.y + 20),
                                  K.title_font(renderer, 17), color=K.FRIEND, center=True)
        for _a, b in self.btns:
            b.draw(renderer, screen)


class LootMenu:
    """The leader's choice of loot rule: the lowest quality that goes to Need/Greed."""

    def __init__(self, current, pos):
        from coop.group import LOOT_RULES
        x, y = max(8, pos[0]), pos[1]
        self.rect = pygame.Rect(x, y, 250, 70 + len(LOOT_RULES) * 42)
        self.btns = [(rule, K.KitButton((x + 22, y + 60 + i * 42, 206, 36), label, gold=rule == current))
                     for i, (rule, label) in enumerate(LOOT_RULES)]

    def handle_event(self, event):
        from coop.group import get_groups
        for rule, b in self.btns:
            if b.clicked(event):
                return get_groups().set_loot(rule) or "close"
        if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            return "close"
        return None

    def render(self, screen, renderer):
        K.toast_box(renderer, screen, self.rect)
        K.frame(screen, self.rect)
        renderer.draw_text_shadow(screen, "Loot rule", (self.rect.centerx, self.rect.y + 20),
                                  K.title_font(renderer, 17), color=K.GOLD_TEXT, center=True)
        renderer.draw_text(screen, "Pick the lowest quality that's rolled for.", (self.rect.centerx, self.rect.y + 36),
                           font_size=11, color=theme.TEXT_DIM, center=True)
        for _r, b in self.btns:
            b.draw(renderer, screen)


class UnmappedAsk:
    """"Kyle is going into the Unmapped at depth 15." with Go with them and Not now (coop/unmapped.py)."""

    def __init__(self):
        self.yes = K.KitButton((0, 0, 150, 38), "Go with them", gold=True)
        self.no = K.KitButton((0, 0, 120, 38), "Not now")

    def place(self, viewport_rect, below=0):
        box = pygame.Rect(viewport_rect.centerx - 240, viewport_rect.y + 70 + below, 480, 100)
        self.yes.rect.topleft = (box.centerx - 158, box.bottom - 50)
        self.no.rect.topleft = (box.centerx + 8, box.bottom - 50)
        return box

    def handle_event(self, event, viewport_rect, below=0):
        from coop.unmapped import get_group_runs
        gr = get_group_runs()
        if gr.asked is None:
            return None
        self.place(viewport_rect, below)
        if self.yes.clicked(event):
            return gr.answer(True) or True
        if self.no.clicked(event):
            return gr.answer(False) or True
        return None

    def render(self, screen, renderer, viewport_rect, below=0):
        from coop.unmapped import get_group_runs
        gr = get_group_runs()
        if gr.asked is None:
            return
        box = self.place(viewport_rect, below)
        K.toast_box(renderer, screen, box)
        K.frame(screen, box)
        renderer.draw_text_shadow(screen, f"{gr.asked[1]} is going into the Unmapped at depth {gr.asked[2]}.",
                                  (box.centerx, box.y + 26), K.title_font(renderer, 19), color=K.GOLD_TEXT, center=True)
        self.yes.draw(renderer, screen)
        self.no.draw(renderer, screen)


class GroupAsk:
    """"Kyle invites you to a group." with Join and Decline."""

    def __init__(self):
        self.yes = K.KitButton((0, 0, 120, 38), "Join", gold=True)
        self.no = K.KitButton((0, 0, 120, 38), "Decline")

    def place(self, viewport_rect, below=0):
        box = pygame.Rect(viewport_rect.centerx - 230, viewport_rect.y + 70 + below, 460, 100)
        self.yes.rect.topleft = (box.centerx - 128, box.bottom - 50)
        self.no.rect.topleft = (box.centerx + 8, box.bottom - 50)
        return box

    def handle_event(self, event, viewport_rect, below=0):
        from coop.group import get_groups
        gr = get_groups()
        if gr.asked is None:
            return None
        self.place(viewport_rect, below)
        if self.yes.clicked(event):
            return gr.answer(True) or True
        if self.no.clicked(event):
            return gr.answer(False) or True
        return None

    def render(self, screen, renderer, viewport_rect, below=0):
        from coop.group import get_groups
        gr = get_groups()
        if gr.asked is None:
            return
        box = self.place(viewport_rect, below)
        K.toast_box(renderer, screen, box)
        K.frame(screen, box)
        renderer.draw_text_shadow(screen, f"{gr.asked[1]} invites you to a group.", (box.centerx, box.y + 26),
                                  K.title_font(renderer, 19), color=K.GOLD_TEXT, center=True)
        self.yes.draw(renderer, screen)
        self.no.draw(renderer, screen)


class CraftAsk:
    """"Kyle asks you to make Spiced Stew." with Make it, Send back and Later (coop/crafting.py). Later puts that
    request away until the next one comes in; it's still waiting, and the next request shows it again."""

    W = 560

    def __init__(self):
        self.make = K.KitButton((0, 0, 140, 38), "Make it", gold=True)
        self.back = K.KitButton((0, 0, 140, 38), "Send back")
        self.later = K.KitButton((0, 0, 110, 38), "Later")
        self.hidden = set()

    def showing(self):
        from coop.crafting import get_crafts
        waiting = [r for r in get_crafts().waiting() if r["id"] not in self.hidden]
        return waiting[0] if waiting else None

    def place(self, viewport_rect, below=0):
        box = pygame.Rect(viewport_rect.centerx - self.W // 2, viewport_rect.y + 70 + below, self.W, 124)
        self.make.rect.topleft = (box.centerx - 206, box.bottom - 50)
        self.back.rect.topleft = (box.centerx - 56, box.bottom - 50)
        self.later.rect.topleft = (box.centerx + 94, box.bottom - 50)
        return box

    def handle_event(self, event, viewport_rect, below=0, crafter=None, at_station=True):
        req = self.showing()
        if req is None:
            return None
        self.place(viewport_rect, below)
        from coop.crafting import get_crafts
        if self.make.clicked(event):
            return get_crafts().make(req["id"], crafter, at_station=at_station) or True
        if self.back.clicked(event):
            return get_crafts().send_back(req["id"]) or True
        if self.later.clicked(event):
            self.hidden.add(req["id"])
            return f"{req['from']}'s request waits. You'll see it with the next one."
        return None

    def render(self, screen, renderer, viewport_rect, below=0):
        req = self.showing()
        if req is None:
            return
        box = self.place(viewport_rect, below)
        K.toast_box(renderer, screen, box)
        K.frame(screen, box)
        from ui import theme
        font = K.title_font(renderer, 19)
        name = req["name"]
        title = f"{req['from']} asks you to make {name}."
        while font.size(title)[0] > box.width - 40 and len(name) > 8:     # a very long recipe name is shortened
            name = name[:-2].rstrip()
            title = f"{req['from']} asks you to make {name}..."
        renderer.draw_text_shadow(screen, title, (box.centerx, box.y + 22), font, color=K.GOLD_TEXT, center=True)
        renderer.draw_text(screen, "They sent the materials. What you make goes back to them by mail.",
                           (box.centerx, box.y + 44), size="small", color=theme.TEXT_DIM, center=True)
        self.make.draw(renderer, screen)
        self.back.draw(renderer, screen)
        self.later.draw(renderer, screen)
