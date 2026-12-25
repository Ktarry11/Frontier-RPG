"""THE QUEST TRACKER and YOUR PIN (Kyle, 24 Dec 2026: "maybe ensure good QoL features").

The tracker fills what's empty under the party on the overworld: what's ready to hand in and what's left to do, this zone's quests first. A click on one opens it
in the journal, and a click on the heading folds it away. Every quest you take is on it, and the journal's button takes one off (QuestManager.untracked).
It says what the journal says and no more: there's never an arrow to a quest, so finding the place is still yours to do.

The pin is one spot that you chose yourself, by clicking the zone map (QuestManager.map_pin). There's an arrow to it at the edge of the view, and it comes out when
you get there.
"""
import math

import pygame

from ui import theme
from world.quest import ObjectiveType, QuestStatus

GOLD, READY, DONE, TODO, DIM = (240, 208, 120), (140, 222, 150), (120, 150, 122), (212, 208, 196), (150, 146, 136)
PIN = (255, 120, 96)


def tracked(qm, here=None):
    """What the tracker shows, in order: this zone's first, and in each what's ready to hand in first."""
    off = getattr(qm, "untracked", None) or set()
    name = str(here or "").replace("_", " ").lower()

    def key(q):
        zones = {str(z).replace("_", " ").lower() for z in [q.zone] + [getattr(o, "zone", None) for o in q.objectives] if z}
        return (name not in zones, q.status != QuestStatus.READY_TO_TURN_IN, getattr(q, "quest_level", 0), q.title)
    return sorted((q for q in qm.get_active_quests() if q.quest_id not in off), key=key)


def lines_for(quest, hand_in, talk_label=None):
    """[(words, colour)] under a quest's name."""
    if quest.status == QuestStatus.READY_TO_TURN_IN:
        return [(hand_in(quest), READY)]
    out = []
    for o in quest.objectives:
        if o.objective_type == ObjectiveType.STORY:
            continue
        if o.objective_type == ObjectiveType.DIALOGUE:
            n, of, label = len(o.topics_asked), len(o.topics), talk_label(quest, o) if talk_label else o.display_label()
        else:
            n, of, label = min(o.progress, o.count), o.count, o.display_label()
        out.append((label + (f": {n}/{of}" if of > 1 else ""), DONE if o.is_complete() else TODO))
    return out


class QuestTracker:
    def __init__(self, renderer):
        self.renderer, self.rects, self._fresh = renderer, [], -9999

    def draw(self, screen, qm, player, here, area, journal):
        """`area` is the room there is. Nothing's drawn that doesn't fit in it."""
        self.rects = []
        if area.height < 60:
            return
        now = pygame.time.get_ticks()
        if now - self._fresh > 500 and player is not None:      # what's in your bags, twice a second
            self._fresh = now
            qm.refresh_gather_progress(player)
        quests = tracked(qm, here)
        if not quests:
            return
        r, x, y = self.renderer, area.x, area.y
        shut = bool(getattr(qm, "tracker_folded", False))
        head = pygame.Rect(x, y, area.width, 18)
        r.draw_text(screen, "QUESTS", (x + 2, y), font_size=11, color=theme.TEXT_DIM)
        pygame.draw.line(screen, theme.FRAME_INNER, (x + 52, y + 8), (area.right - 18, y + 8))
        cx, cy = area.right - 7, y + 8
        pygame.draw.polygon(screen, GOLD if head.collidepoint(pygame.mouse.get_pos()) else theme.TEXT_DIM,
                            [(cx - 3, cy - 5), (cx + 3, cy), (cx - 3, cy + 5)] if shut else [(cx - 5, cy - 3), (cx + 5, cy - 3), (cx, cy + 4)])
        self.rects.append((head, None))
        if shut:
            return
        y += 20
        for k, q in enumerate(quests):
            rows = [(part, colour) for words, colour in lines_for(q, journal._hand_in, journal._talk_label) for part in self._two(words, area.width - 18)][:5]
            tall = 18 + 15 * len(rows) + 5
            more = len(quests) - k
            if y + tall + (16 if more > 1 else 0) > area.bottom:
                r.draw_text(screen, f"and {more} more in the journal", (x + 4, min(y, area.bottom - 15)), font_size=12, color=DIM)
                self.rects.append((pygame.Rect(x, min(y, area.bottom - 15), area.width, 15), ""))
                return
            box = pygame.Rect(x, y, area.width, tall - 3)
            if box.collidepoint(pygame.mouse.get_pos()):
                wash = pygame.Surface(box.size, pygame.SRCALPHA)
                wash.fill((120, 140, 200, 40))
                screen.blit(wash, box)
            r.draw_text_shadow(screen, r.truncate(q.title, area.width - 8, font_size=14), (x + 4, y), r.bold(13), color=GOLD)
            ry = y + 18
            for words, colour in rows:
                r.draw_text(screen, words, (x + 12, ry), font_size=12, color=colour)
                ry += 15
            self.rects.append((box, q.quest_id))
            y += tall

    def _two(self, words, wide):
        """Two lines of it at the most, and dots if there was more."""
        rows = self.renderer.wrap_text(words, wide, font_size=12)
        return rows if len(rows) < 3 else [rows[0], self.renderer.truncate(" ".join(rows[1:]), wide, font_size=12)]

    def click(self, pos):
        """-> False if that wasn't on it, None for the heading, a quest's id, or "" for the journal itself."""
        for rect, what in self.rects:
            if rect.collidepoint(pos):
                return what
        return False


# ------------------------------------------------------------------ the pin
def toggle_pin(qm, zone, x, y, near=3):
    """A click on the zone map: put the pin there, or take it out if that's where it is."""
    old = getattr(qm, "map_pin", None)
    if old and old["zone"] == zone and max(abs(old["x"] - x), abs(old["y"] - y)) <= near:
        qm.map_pin = None
    else:
        qm.map_pin = {"zone": zone, "x": int(x), "y": int(y)}
    return qm.map_pin


def draw_flag(screen, x, y, s=1.0):
    """A pin with its point at (x, y)."""
    top = y - int(17 * s)
    pygame.draw.line(screen, (18, 12, 12), (x, y), (x, top), max(3, int(4 * s)))
    pygame.draw.circle(screen, (18, 12, 12), (x, top), int(8 * s))
    pygame.draw.circle(screen, PIN, (x, top), int(6 * s))
    pygame.draw.circle(screen, (255, 214, 200), (x - int(2 * s), top - int(2 * s)), max(1, int(2 * s)))


def draw_pin(screen, renderer, qm, zone, px, py, camera, ts, view):
    """Over the world: the pin itself if it's in view, and an arrow at the edge with how far it is if it isn't. Reaching it takes it out."""
    pin = getattr(qm, "map_pin", None)
    if not pin or pin["zone"] != zone:
        return
    far = max(abs(pin["x"] - px), abs(pin["y"] - py))
    if far <= 1:
        qm.map_pin = None
        return
    sx, sy = camera.world_to_screen(pin["x"], pin["y"], ts)
    cx, cy = sx + view.x + ts // 2, sy + view.y + ts // 2
    if view.inflate(-20, -20).collidepoint(cx, cy):
        draw_flag(screen, cx, cy, 1.5)
        return
    ang = math.atan2(cy - view.centery, cx - view.centerx)
    k = min((view.width / 2 - 26) / max(1e-6, abs(math.cos(ang))), (view.height / 2 - 26) / max(1e-6, abs(math.sin(ang))))
    ax, ay = view.centerx + math.cos(ang) * k, view.centery + math.sin(ang) * k
    pts = [(ax + math.cos(ang + a) * d, ay + math.sin(ang + a) * d) for a, d in ((0, 15), (2.45, 14), (math.pi, 6), (-2.45, 14))]
    pygame.draw.polygon(screen, PIN, pts)
    pygame.draw.polygon(screen, (18, 12, 12), pts, 2)
    words = f"{far}"
    w = renderer.bold(14).size(words)[0]
    renderer.draw_text_shadow(screen, words, (int(ax - math.cos(ang) * 30 - w / 2), int(ay - math.sin(ang) * 26 - 9)), renderer.bold(14), color=(255, 226, 214))
