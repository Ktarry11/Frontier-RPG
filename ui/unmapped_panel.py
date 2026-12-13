"""The Unmapped's two screens, both full-screen on the gate painting (ui/backdrops "menu_unmapped"):

  GatePanel   the gate in town: your track and records, the party, where to start, and what the gate is holding.
  DoorsPanel  the way on at the end of a depth: two or three doors, each showing the place and the boss beyond it,
              what you're carrying, and the way home.

Both return "close" from handle_event when they're done, and say what was chosen in .choice.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT

GOLD = (235, 200, 130)
TEXT = (215, 212, 200)
DIM = (165, 165, 172)


def _card(screen, rect):
    veil = pygame.Surface(rect.size, pygame.SRCALPHA)
    veil.fill((10, 10, 20, 215))
    screen.blit(veil, rect.topleft)
    pygame.draw.rect(screen, (125, 110, 170), rect, 1, border_radius=8)


def _wrap(font, text, width):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.size(t)[0] <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _boss_picture(name, size):
    try:
        import json
        from pathlib import Path
        from creature_sprites import sprite_file, sprite_path
        c = json.loads(Path("data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"].get(name) or {}
        p = sprite_path(sprite_file(name, c.get("template")))
        img = pygame.image.load(str(p)).convert_alpha()
        k = min(size / img.get_width(), size / img.get_height())
        return pygame.transform.smoothscale(img, (max(1, int(img.get_width() * k)), max(1, int(img.get_height() * k))))
    except Exception:                       # noqa: BLE001
        return None


def _party(screen, r, party, hero, x, y, w):
    """The party in a row of portraits, names under them."""
    from ui.unit_frame import _portrait
    members = [hero] + [m for m in getattr(party, "members", []) if m is not hero]
    cx = x
    for m in members[:5]:
        face = _portrait(m, 64)
        box = pygame.Rect(cx, y, 64, 64)
        pygame.draw.rect(screen, (20, 18, 30), box, border_radius=6)
        if face is not None:
            screen.blit(face, box.topleft)
        else:
            r.draw_text(screen, (getattr(m, "name", "?") or "?")[:1], (box.x + 24, box.y + 18), color=GOLD,
                        size="large")
        pygame.draw.rect(screen, (125, 110, 170), box, 1, border_radius=6)
        r.draw_text(screen, f"{getattr(m, 'name', '')[:12]}", (cx, y + 70), color=TEXT, size="small")
        r.draw_text(screen, f"Level {getattr(m, 'level', 1)}", (cx, y + 88), color=DIM, size="small")
        cx += min(92, w // 5)


class GatePanel:
    def __init__(self, renderer, hero, party):
        self.renderer, self.hero, self.party = renderer, hero, party
        self.rects = {}
        self.choice = None
        self.note = ""
        global _COUNTS
        _COUNTS = None              # count again each time the gate opens: you may have found somewhere since

    def handle_event(self, event):
        from world.unmapped import run as R
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for key, rect in self.rects.items():
                if not rect.collidepoint(event.pos):
                    continue
                if key == "close":
                    return "close"
                if key == "collect":
                    self.note = collect_waiting(self.hero)
                    return None
                if key.startswith("start_"):
                    self.choice = int(key.split("_")[1])
                    return "close"
        return None

    def render(self, screen):
        from ui import backdrops as _bd
        from world.unmapped import run as R
        _bd.fill(screen, "menu_unmapped", (10, 10, 18))
        r = self.renderer
        self.rects = {}
        W, H = SCREEN_WIDTH, SCREEN_HEIGHT
        level = int(getattr(self.hero, "level", 1) or 1)
        track = R.track_for(level)
        rec = R.records()
        r.draw_text(screen, "The Unmapped", (40, 24), color=(225, 205, 255), size="large")
        r.draw_text(screen, "Past the last map, the land is in pieces, and something's stitched it back together wrong.",
                    (40, 66), color=DIM, size="small")
        self.rects["close"] = pygame.Rect(W - 140, 24, 100, 34)
        r.draw_button(screen, self.rects["close"], "Close")

        left = pygame.Rect(40, 104, 560, H - 150)
        right = pygame.Rect(left.right + 20, 104, W - left.right - 60, H - 150)
        _card(screen, left)
        _card(screen, right)
        # --- the track, records and how it works
        x, y = left.x + 18, left.y + 14
        name = "the level 60 track" if track == "60" else "the levelling track"
        r.draw_text(screen, f"You're on {name}.", (x, y), color=GOLD)
        y += 30
        best = rec["best"].get(track, 0)
        lines = [f"Deepest depth: {best if best else 'none yet'}.",
                 f"Runs through the gate: {rec.get('runs', 0)}.",
                 ("Gear here sits at item level %d at depth 1 and climbs one level every 15 depths, to %d."
                  % (R.LADDER_FROM, R.LADDER_TO)) if track == "60" else
                 "Gear here is at your level: blue, and now and then purple. At 60 a new track starts from depth 1."]
        for line in lines:
            for part in _wrap(r.font_small, line, left.w - 36):
                r.draw_text(screen, part, (x, y), color=TEXT, size="small")
                y += 19
        y += 10
        r.draw_text(screen, "How it goes", (x, y), color=GOLD, size="small")
        y += 24
        for line in ("Every depth is a stretch of somewhere you know, torn loose: three or four pulls, then a boss "
                     "from anywhere in the world.",
                     "Beat the boss and the gate behind it opens on two or three doors. Each shows where it goes and "
                     "who's waiting.",
                     "Everything's 1% stronger every depth, and more of the pulls are elites as you go down.",
                     "What you find is only yours once you reach a checkpoint, every 5th depth. If you fall, or "
                     "leave between checkpoints, what you were carrying since the last one stays behind."):
            for i, part in enumerate(_wrap(r.font_small, line, left.w - 50)):
                if i == 0:
                    pygame.draw.circle(screen, (170, 150, 230), (x + 5, y + 9), 3)
                r.draw_text(screen, part, (x + 16, y), color=DIM, size="small")
                y += 19
            y += 6
        waiting = [w for w in rec.get("waiting", []) if w]
        if waiting:
            y += 6
            r.draw_text(screen, f"The gate is holding {len(waiting)} piece{'s' if len(waiting) != 1 else ''} of gear "
                                f"for you.", (x, y), color=(230, 200, 140), size="small")
            self.rects["collect"] = pygame.Rect(x, y + 24, 200, 32)
            r.draw_button(screen, self.rects["collect"], "Take what fits")
            y += 64
        else:
            y += 6
            r.draw_text(screen, "Your last runs", (x, y), color=GOLD, size="small")
            y += 24
            recent = list(reversed(rec.get("recent", [])))[:6]
            if not recent:
                r.draw_text(screen, "You haven't been through yet.", (x + 16, y), color=DIM, size="small")
            for run in recent:
                tr = "60" if run.get("track") == "60" else "levelling"
                how = "came home" if run.get("why") == "left" else "fell"
                line = (f"From depth {run.get('from', 1)} to depth {run.get('reached', 0)} on the {tr} track, "
                        f"and {how}.")
                r.draw_text(screen, line, (x + 16, y), color=DIM, size="small")
                y += 20
        # the keystone's words fill the foot of the card
        y = max(y + 14, left.bottom - 150)
        r.draw_text(screen, "Scratched into the keystone, in a hand nobody in town knows", (x, y), color=GOLD,
                    size="small")
        y += 24
        for part in _wrap(r.font_small, KEYSTONE, left.w - 50):
            r.draw_text(screen, part, (x + 16, y), color=(200, 190, 225), size="small")
            y += 19
        if self.note:
            r.draw_text(screen, self.note, (x, left.bottom - 30), color=(240, 215, 150), size="small")
        # --- your party and where to start
        x, y = right.x + 18, right.y + 14
        r.draw_text(screen, "Your party", (x, y), color=GOLD)
        _party(screen, r, self.party, self.hero, x, y + 32, right.w - 36)
        y += 150
        r.draw_text(screen, "Where to start", (x, y), color=GOLD)
        y += 32
        bx, by = x, y
        for d in R.starts(track):
            rect = pygame.Rect(bx, by, 130, 40)
            self.rects[f"start_{d}"] = rect
            r.draw_button(screen, rect, "Depth 1" if d == 1 else f"Depth {d}")
            bx += 142
            if bx + 130 > right.right - 12:
                bx, by = x, by + 50
            if by + 40 > right.bottom - 60:
                break
        y = by + 70
        r.draw_text(screen, "What's out there", (x, y), color=GOLD)
        y += 30
        places, bosses = _counts()
        for line in (f"{places:,} stretches of the world can turn up behind a door, and {bosses} bosses can be waiting "
                     f"at the end of one.",
                     "Places you haven't found yourself stay out of it until you have, and so do the bosses "
                     "who live there."):
            for part in _wrap(r.font_small, line, right.w - 36):
                r.draw_text(screen, part, (x, y), color=DIM, size="small")
                y += 19
            y += 8
        gate = _gate_picture(right.bottom - 50 - y)
        if gate is not None:
            screen.blit(gate, (right.centerx - gate.get_width() // 2, right.bottom - 46 - gate.get_height()))
        r.draw_text(screen, "Checkpoints open as you reach them: depth 5, 10, 15 and on.", (x, right.bottom - 36),
                    color=DIM, size="small")


class DoorsPanel:
    def __init__(self, renderer, run, said=()):
        self.renderer, self.run = renderer, run
        self.said = list(said)
        self.rects = {}
        self.choice = None          # a door's index, or "leave"
        self._pics = {}

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for key, rect in self.rects.items():
                if rect.collidepoint(event.pos):
                    if key == "stay":
                        return "close"
                    self.choice = "leave" if key == "leave" else int(key.split("_")[1])
                    return "close"
        return None

    def render(self, screen):
        from ui import backdrops as _bd
        from world.unmapped import clips as C, run as R
        _bd.fill(screen, "menu_unmapped", (10, 10, 18))
        r = self.renderer
        run = self.run
        self.rects = {}
        W, H = SCREEN_WIDTH, SCREEN_HEIGHT
        r.draw_text(screen, f"Depth {run.depth}, cleared", (40, 24), color=(225, 205, 255), size="large")
        nxt = run.depth + 1
        until = (R.CHECKPOINT - run.depth % R.CHECKPOINT) % R.CHECKPOINT
        sub = "You're at a checkpoint: everything you've found is banked." if until == 0 else \
            f"The next checkpoint is depth {run.depth + until}."
        r.draw_text(screen, sub, (40, 66), color=DIM, size="small")
        y = 92
        for line in self.said[-2:]:
            for part in _wrap(r.font_small, line, W - 80):
                r.draw_text(screen, part, (40, y), color=(240, 215, 150), size="small")
                y += 19
        top = max(140, y + 12)
        doors = run.doors
        n = max(1, len(doors))
        gap = 20
        dw = (W - 80 - gap * (n - 1)) // n
        dh = H - top - 150
        for i, door in enumerate(doors):
            rect = pygame.Rect(40 + i * (dw + gap), top, dw, dh)
            _card(screen, rect)
            r.draw_text(screen, f"Door {i + 1}", (rect.x + 16, rect.y + 12), color=GOLD)
            place = C.place_name(door["clip"])
            for j, part in enumerate(_wrap(r.font_small, f"A piece of {place}, torn loose.", rect.w - 32)):
                r.draw_text(screen, part, (rect.x + 16, rect.y + 42 + j * 19), color=TEXT, size="small")
            key = door["boss"]
            if key not in self._pics:
                self._pics[key] = _boss_picture(key, min(rect.w - 60, dh - 170))
            pic = self._pics[key]
            if pic is not None:
                screen.blit(pic, (rect.centerx - pic.get_width() // 2, rect.y + 86))
            r.draw_text(screen, "Waiting at the end:", (rect.x + 16, rect.bottom - 84), color=DIM, size="small")
            r.draw_text(screen, key, (rect.x + 16, rect.bottom - 64), color=(240, 225, 200))
            self.rects[f"door_{i}"] = pygame.Rect(rect.x + 16, rect.bottom - 40, rect.w - 32, 30)
            r.draw_button(screen, self.rects[f"door_{i}"], f"Go on to depth {nxt}")
        # --- what you're carrying, and the way home
        fy = H - 130
        info = pygame.Rect(40, fy, W - 80, 92)
        _card(screen, info)
        c = run.carried
        carrying = (f"Carrying {len(c['items'])} piece{'s' if len(c['items']) != 1 else ''} of gear and "
                    f"{c['fragments']} Charted Fragments, not banked yet." if run.carried_count()
                    else "You're carrying nothing that isn't banked.")
        r.draw_text(screen, carrying, (info.x + 16, info.y + 12), color=TEXT, size="small")
        if c["items"]:
            names = ", ".join(getattr(it, "name", "?") for it in c["items"][:4]) + ("..." if len(c["items"]) > 4 else "")
            r.draw_text(screen, names, (info.x + 16, info.y + 32), color=DIM, size="small")
        self.rects["leave"] = pygame.Rect(info.right - 470, info.y + 48, 260, 32)
        r.draw_button(screen, self.rects["leave"], "Leave for home")
        self.rects["stay"] = pygame.Rect(info.right - 196, info.y + 48, 180, 32)
        r.draw_button(screen, self.rects["stay"], "Not yet")
        if run.carried_count() and until:
            r.draw_text(screen, "Leaving now loses what isn't banked.", (info.x + 16, info.y + 58),
                        color=(235, 150, 130), size="small")


#: what's cut into the gate's keystone (read by whoever stands at it; nobody in town will say who carved it)
KEYSTONE = ("I walked off the edge of every map I owned and kept walking. The ground out here remembers being "
            "somewhere else, and it'll show you where if you let it. Whatever sewed it back together isn't finished, "
            "and it doesn't like being watched while it works.")

_COUNTS = None
_GATE = {}


def _gate_picture(height):
    """The gate's own art, to stand in the empty end of the start card."""
    height = int(height)
    if height < 80:
        return None
    if height not in _GATE:
        try:
            from world.town.catalog import BUILDINGS as CATALOG
            img = pygame.image.load(CATALOG["unmapped_gate"]["sprite"]).convert_alpha()
            k = height / img.get_height()
            _GATE[height] = pygame.transform.smoothscale(img, (int(img.get_width() * k), height))
        except Exception:                   # noqa: BLE001
            _GATE[height] = None
    return _GATE[height]


def _counts():
    """How many places and bosses a run can draw on right now."""
    global _COUNTS
    if _COUNTS is None:
        from world.unmapped import clips as C, bosses as B
        try:
            _COUNTS = (len(C.usable()), len(B.pool()))
        except Exception:                   # noqa: BLE001
            _COUNTS = (0, 0)
    return _COUNTS


def collect_waiting(hero):
    """Take the gear the gate's holding into your bags, as much as fits."""
    from world.unmapped.run import records
    rec = records()
    left, took = [], 0
    for raw in rec.get("waiting", []):
        if not raw:
            continue
        item = _item_from(raw)
        if item is not None and hero is not None and hero.add_to_inventory(item):
            took += 1
        else:
            left.append(raw)
    rec["waiting"] = left
    if not took:
        return "Your bags are full."
    return f"You took {took}." + (f" {len(left)} still waiting." if left else "")


def _item_from(raw):
    try:
        from entities.item import Item
        from entities.loot_item import LootItem
        return Item.from_dict(raw) if "slot" in raw else LootItem.from_dict(raw)
    except Exception:                       # noqa: BLE001
        return None
