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


def _grey(screen, rect):
    """A button that can't be pressed right now."""
    veil = pygame.Surface(rect.size, pygame.SRCALPHA)
    veil.fill((10, 10, 18, 150))
    screen.blit(veil, rect.topleft)


class GatePanel:
    def __init__(self, renderer, hero, party):
        self.renderer, self.hero, self.party = renderer, hero, party
        self.rects = {}
        self.choice = None
        self.affixes = []           # what the run starting at self.picked carries (rolled when it's picked)
        self.picked = 1
        self.note = ""
        global _COUNTS
        _COUNTS = None              # count again each time the gate opens: you may have found somewhere since

    def _track(self):
        from world.unmapped import run as R
        return R.track_for(getattr(self.hero, "level", 1))

    def _starts(self):
        from world.unmapped import run as R
        return R.starts(self._track())

    def _pick(self, depth):
        """A start depth: its open slots are rolled now, so you see them before you go in."""
        from world.unmapped import affixes as A
        if depth != self.picked:
            self.picked, self.affixes = depth, A.roll_open(self._track(), depth)

    def handle_event(self, event):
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
                if key in ("first", "back5", "back1", "on1", "on5", "deepest"):
                    starts = self._starts()
                    i = starts.index(self.picked) if self.picked in starts else 0
                    last = len(starts) - 1
                    i = {"first": 0, "back5": i - 5, "back1": i - 1, "on1": i + 1, "on5": i + 5,
                         "deepest": last}[key]
                    i = max(0, min(last, i))
                    self._pick(starts[i])
                    return None
                if key == "go_in":
                    self.choice = self.picked
                    return "close"
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            starts = self._starts()
            i = starts.index(self.picked) if self.picked in starts else 0
            i = max(0, i - 1) if event.key == pygame.K_LEFT else min(len(starts) - 1, i + 1)
            self._pick(starts[i])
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
        for line in ("Every depth is a stretch of somewhere you know, torn loose: three or four groups of enemies, then a boss "
                     "from anywhere in the world.",
                     "Beat the boss and the gate behind it opens on two or three doors. Each shows where it goes and "
                     "who's waiting.",
                     "Everything's 1% stronger every depth, and more of the enemies are elites as you go down.",
                     "The boss is stronger for every group of enemies still standing in its depth: 10% more health "
                     "and damage for each group, and 15% for each elite group.",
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
        # --- your party, where to start (a stepper, the same size however deep you've been), then what it carries
        x, y = right.x + 18, right.y + 14
        r.draw_text(screen, "Your party", (x, y), color=GOLD)
        _party(screen, r, self.party, self.hero, x, y + 30, right.w - 36)
        y += 146
        r.draw_text(screen, "Where to start", (x, y), color=GOLD)
        y += 32
        starts = self._starts()
        i = starts.index(self.picked) if self.picked in starts else 0
        bx = x
        last = len(starts) - 1
        for key, label, w, live in (("first", "Depth 1", 90, i > 0), ("back5", "-5", 46, i > 0),
                                    ("back1", "-1", 46, i > 0)):
            self.rects[key] = pygame.Rect(bx, y, w, 38)
            r.draw_button(screen, self.rects[key], label)
            if not live:
                _grey(screen, self.rects[key])
            bx += w + 8
        box = pygame.Rect(bx, y, 128, 38)
        pygame.draw.rect(screen, (20, 18, 32), box, border_radius=6)
        pygame.draw.rect(screen, (225, 205, 255), box, 2, border_radius=6)
        label = f"Depth {self.picked}"
        r.draw_text(screen, label, (box.centerx - r.font_normal.size(label)[0] // 2, box.y + 8), color=(240, 230, 255))
        bx = box.right + 8
        for key, label, w, live in (("on1", "+1", 46, i < last), ("on5", "+5", 46, i < last),
                                    ("deepest", "Deepest", 90, i < last)):
            self.rects[key] = pygame.Rect(bx, y, w, 38)
            r.draw_button(screen, self.rects[key], label)
            if not live:
                _grey(screen, self.rects[key])
            bx += w + 8
        y += 48
        r.draw_text(screen, f"Checkpoints reached: {last}. -1 and +1 move one checkpoint (5 depths), -5 and +5 move five.",
                    (x, y), color=DIM, size="small")
        y += 22
        from world.unmapped import loadout as _LO
        names = [f"{_LO.name(b)} {_LO.owned().get(b, 1)}" for b in _LO.loaded()]
        line = (f"Outpost blessings loaded ({len(names)} of {_LO.slots()}): " + ", ".join(names)) if names else \
            "No Outpost blessings loaded. Buy and load them at the Unmapped Outpost."
        while r.font_small.size(line)[0] > right.w - 36 and len(line) > 30:
            line = line[:-4].rstrip(", ") + "..."
        r.draw_text(screen, line, (x, y), color=(170, 220, 160) if names else DIM, size="small")
        y += 30
        if self.affixes:
            r.draw_text(screen, f"Starting at depth {self.picked}, this run carries", (x, y), color=GOLD)
            y += 28
            _affix_lines(screen, r, self.affixes, x, y, right.w - 36, compact=True)
        else:
            r.draw_text(screen, "What's out there", (x, y), color=GOLD)
            y += 30
            places, bosses = _counts()
            for line in (f"{places:,} stretches of the world can turn up behind a door, and {bosses} bosses can be "
                         f"waiting at the end of one.",
                         "Places you haven't found yourself stay out of it until you have, and so do the bosses "
                         "who live there. Affixes start at depth 5."):
                for part in _wrap(r.font_small, line, right.w - 36):
                    r.draw_text(screen, part, (x, y), color=DIM, size="small")
                    y += 19
                y += 8
            gate = _gate_picture(right.bottom - 70 - y)
            if gate is not None:
                screen.blit(gate, (right.right - 30 - gate.get_width(), right.bottom - 66 - gate.get_height()))
        self.rects["go_in"] = pygame.Rect(x, right.bottom - 54, 260, 38)
        r.draw_button(screen, self.rects["go_in"], f"Go in at depth {self.picked}")


def _affix_lines(screen, r, affixes, x, y, width, compact=False):
    """Each affix: its name and tier, then what it does. Compact runs the name into the text, so five fit."""
    from world.unmapped import affixes as A
    if not affixes:
        r.draw_text(screen, "No affixes yet.", (x, y), color=DIM, size="small")
        return y + 22
    for aid in affixes:
        if compact:
            head = f"{A.name(aid)}:"
            hw = r.font_small.size(head + " ")[0]
            r.draw_text(screen, head, (x, y), color=(235, 190, 150), size="small")
            words = _wrap(r.font_small, A.text(aid), width - hw)
            first = words[0] if words else ""
            r.draw_text(screen, first, (x + hw, y), color=TEXT, size="small")
            rest = " ".join(words[1:])
            y += 18
            for part in _wrap(r.font_small, rest.strip(), width - 16):
                r.draw_text(screen, part, (x + 16, y), color=DIM, size="small")
                y += 18
            y += 5
            continue
        r.draw_text(screen, f"{A.name(aid)}  ({A.TIER_NAMES[A.tier(aid)]})", (x, y), color=(235, 190, 150),
                    size="small")
        y += 20
        for part in _wrap(r.font_small, A.text(aid), width - 16):
            r.draw_text(screen, part, (x + 16, y), color=DIM, size="small")
            y += 18
        y += 6
    return y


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
        if nxt % R.CONVERGE_EVERY == 0 and len([a for a in run.affixes if a in R.CONVERGEABLE]) >= 2:
            sub += f" Depth {nxt} is a Convergence: two of your affixes run together there, both harder."
        r.draw_text(screen, sub, (40, 66), color=DIM, size="small")
        from world.unmapped import affixes as A
        held = ", ".join(A.name(a) for a in run.affixes) if run.affixes else "none yet"
        r.draw_text(screen, f"This run's affixes: {held}", (W - 40 - r.font_small.size(
            f"This run's affixes: {held}")[0], 66), color=(235, 190, 150), size="small")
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
            if door.get("gilded"):
                pygame.draw.rect(screen, (235, 195, 90), rect, 3, border_radius=8)
            r.draw_text(screen, "A gilded door" if door.get("gilded") else f"Door {i + 1}", (rect.x + 16, rect.y + 12),
                        color=(245, 205, 100) if door.get("gilded") else GOLD)
            if "broken_compass" in run.curses:
                # CURSE OF THE BROKEN COMPASS: you pick blind
                for j, part in enumerate(_wrap(r.font_small, "The Curse of the Broken Compass hides where this door "
                                                             "goes and who's waiting at the end.", rect.w - 32)):
                    r.draw_text(screen, part, (rect.x + 16, rect.y + 42 + j * 19), color=DIM, size="small")
                gate = _gate_picture(min(rect.h - 170, int((rect.w - 60) * 1.1)))
                if gate is not None:
                    screen.blit(gate, (rect.centerx - gate.get_width() // 2, rect.y + 96))
                self.rects[f"door_{i}"] = pygame.Rect(rect.x + 16, rect.bottom - 40, rect.w - 32, 30)
                r.draw_button(screen, self.rects[f"door_{i}"], f"Go on to depth {nxt}")
                continue
            place = C.place_name(door["clip"])
            # what Hidden Passage and Pathfinder's Knot tell you about the depth behind it
            notes = []
            if door.get("gilded"):
                notes.append("Every enemy is elite. It pays double Charted Fragments, with a much better chest.")
            if door.get("nemesis"):
                notes.append(f"Nemesis: {door['boss']} is back. It's tougher, it carries a grudge, and it pays "
                             "double.")
            if door.get("warp"):
                from world.unmapped.run import WARPS as _W
                wn, wt = _W[door["warp"]]
                notes.append(f"Warped, {wn}: {wt}")
            # what's strange about the place itself (world/unmapped/weird.py)
            from world.unmapped import weird as _WD
            notes.extend(_WD.door_notes(door.get("weird") or {}, C.place_name))
            knot = run.lv("pathfinders_knot")
            plan = door.get("plan") or {}
            if knot:
                from world.unmapped import loadout as _LO, events as _EV
                lvl = _LO.knot_level(knot)
                ev = plan.get("event")
                if not ev:
                    notes.append("Pathfinder's Knot: no shrine or event on the way.")
                elif lvl == 1:
                    notes.append("Pathfinder's Knot: there's a shrine or event on the way.")
                else:
                    notes.append(f"Pathfinder's Knot: {_EV.EVENTS[ev]['title']} is on the way.")
                if lvl == 3:
                    el = sum(1 for x in plan.get("elites", []) if x)
                    notes.append(f"{el} of its {len(plan.get('elites', []))} groups of enemies are elite.")
            ny = rect.y + 42
            for part in _wrap(r.font_small, f"A piece of {place}, torn loose.", rect.w - 32):
                r.draw_text(screen, part, (rect.x + 16, ny), color=TEXT, size="small")
                ny += 19
            for note in notes:
                for part in _wrap(r.font_small, note, rect.w - 32):
                    r.draw_text(screen, part, (rect.x + 16, ny), color=(235, 205, 140), size="small")
                    ny += 19
            key = door["boss"]
            # a slot opens behind this door: its affix, above the boss
            pic_bottom = rect.bottom - 92
            if door.get("affix"):
                from world.unmapped import affixes as A
                aid = door["affix"]
                aff_lines = _wrap(r.font_small, A.text(aid), rect.w - 48)
                ay = rect.bottom - 100 - 19 * len(aff_lines) - 22
                r.draw_text(screen, f"Adds an affix: {A.name(aid)}", (rect.x + 16, ay), color=(235, 190, 150),
                            size="small")
                for j, part in enumerate(aff_lines):
                    r.draw_text(screen, part, (rect.x + 32, ay + 22 + j * 19), color=DIM, size="small")
                pic_bottom = ay - 10
            pic_top = max(rect.y + 80, ny + 8)
            room = max(40, min(rect.w - 60, pic_bottom - pic_top))
            pk = (key, room)
            if pk not in self._pics:
                self._pics[pk] = _boss_picture(key, room)
            pic = self._pics[pk]
            if pic is not None:
                screen.blit(pic, (rect.centerx - pic.get_width() // 2, pic_top))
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
        from world.unmapped import blessings as _B, curses as _K
        extra = []
        if run.curses:
            extra.append("Curses: " + ", ".join(_K.name(c).replace("Curse of ", "") for c in run.curses))
        if run.blessings:
            extra.append("Blessings: " + ", ".join(_B.name(b) for b in run.blessings))
        if extra:
            line = ".  ".join(extra) + "."
            while r.font_small.size(line)[0] > info.w - 520 and len(line) > 20:
                line = line[:-4].rstrip(", .") + "..."
            r.draw_text(screen, line, (info.x + 16, info.y + 58 if not (run.carried_count() and until) else
                                       info.y + 34), color=(200, 185, 235), size="small")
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


class ChestPanel:
    """The chest at the end of a depth: open it, look it over first, or leave it. Drawn over the world (over_world)."""
    over_world = True

    def __init__(self, renderer, run):
        self.renderer, self.run = renderer, run
        self.rects = {}
        self.choice = None          # "open" or None
        self.seen = run.chest.get("looked") and run.look_at_chest() or ""
        self._art = None

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for key, rect in self.rects.items():
                if not rect.collidepoint(event.pos):
                    continue
                if key == "look":
                    self.seen = self.run.look_at_chest()
                    return None
                if key == "open":
                    self.choice = "open"
                    return "close"
                if key == "leave":
                    return "close"
        return None

    def render(self, screen):
        from world.unmapped import affixes as A
        r = self.renderer
        self.rects = {}
        veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        veil.fill((6, 5, 10, 150))
        screen.blit(veil, (0, 0))
        w, h = 620, 236
        box = pygame.Rect((SCREEN_WIDTH - w) // 2, (SCREEN_HEIGHT - h) // 2, w, h)
        _card(screen, box)
        if self._art is None:
            try:
                from world.unmapped.run import CHEST_ART
                img = pygame.image.load(CHEST_ART).convert_alpha()
                k = 120 / max(img.get_size())
                self._art = pygame.transform.smoothscale(img, (int(img.get_width() * k), int(img.get_height() * k)))
            except Exception:               # noqa: BLE001
                self._art = False
        if self._art:
            screen.blit(self._art, (box.x + 24, box.y + 28))
        x, y = box.x + 168, box.y + 24
        r.draw_text(screen, "A chest", (x, y), color=GOLD, size="large")
        y += 46
        lines = ["Whoever left it here didn't come back for it."]
        if self.seen:
            lines.append(self.seen)
        for line in lines:
            for part in _wrap(r.font_small, line, box.right - x - 24):
                r.draw_text(screen, part, (x, y), color=TEXT, size="small")
                y += 20
            y += 8
        by = box.bottom - 58
        self.rects["open"] = pygame.Rect(box.x + 24, by, 170, 36)
        r.draw_button(screen, self.rects["open"], "Open it")
        if not self.run.chest.get("looked"):
            self.rects["look"] = pygame.Rect(box.x + 206, by, 200, 36)
            r.draw_button(screen, self.rects["look"], "Look it over first")
        self.rects["leave"] = pygame.Rect(box.right - 154, by, 130, 36)
        r.draw_button(screen, self.rects["leave"], "Leave it")


class EventPanel:
    """A shrine or event along a depth (world/unmapped/events.py): its picture, what you see, and the choices. Drawn
    over the world."""
    over_world = True

    def __init__(self, renderer, run):
        self.renderer, self.run = renderer, run
        self.rects = {}
        self.choice = None
        self.said = []
        self._art = None

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for key, rect in self.rects.items():
                if rect.collidepoint(event.pos):
                    if key == "close":
                        return "close"
                    if key.startswith("choice_"):
                        self.choice = key[len("choice_"):]
                        return "close"
        return None

    def render(self, screen):
        from world.unmapped import events as E
        r = self.renderer
        self.rects = {}
        ev = E.EVENTS[self.run.event["id"]]
        veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        veil.fill((6, 5, 10, 150))
        screen.blit(veil, (0, 0))
        w = 760
        text_w = w - 200
        body = _wrap(r.font_small, ev["text"], text_w)
        rows = [_wrap(r.font_small, label, w - 72) for _cid, label in ev["choices"]]
        head = max(68 + 22 * len(body) + 18, 190)
        h = head + sum(14 + 19 * len(rw) for rw in rows) + 10 * len(rows) + 12
        box = pygame.Rect((SCREEN_WIDTH - w) // 2, max(20, (SCREEN_HEIGHT - h) // 2), w, h)
        _card(screen, box)
        if self._art is None:
            try:
                img = pygame.image.load(ev["art"]).convert_alpha()
                k = 150 / max(img.get_size())
                self._art = pygame.transform.smoothscale(img, (int(img.get_width() * k), int(img.get_height() * k)))
            except Exception:               # noqa: BLE001
                self._art = False
        if self._art:
            screen.blit(self._art, (box.x + 20, box.y + 24))
        x, y = box.x + 184, box.y + 22
        r.draw_text(screen, ev["title"], (x, y), color=GOLD, size="large")
        y += 46
        for part in body:
            r.draw_text(screen, part, (x, y), color=TEXT, size="small")
            y += 22
        y = max(y + 18, box.y + 190)
        mouse = pygame.mouse.get_pos()
        for (cid, _label), lines in zip(ev["choices"], rows):
            rect = pygame.Rect(box.x + 20, y, w - 40, 14 + 19 * len(lines))
            self.rects[f"choice_{cid}"] = rect
            hover = rect.collidepoint(mouse)
            pygame.draw.rect(screen, (40, 34, 60) if hover else (24, 20, 36), rect, border_radius=6)
            pygame.draw.rect(screen, (190, 160, 90) if hover else (110, 96, 140), rect, 1, border_radius=6)
            for j, part in enumerate(lines):
                r.draw_text(screen, part, (rect.x + 16, rect.y + 7 + j * 19), color=TEXT if cid != "leave" else DIM,
                            size="small")
            y = rect.bottom + 10


class CursePanel:
    """Between depths, now and then: take a curse for better rewards, or don't. Full screen on the gate painting."""

    def __init__(self, renderer, run, said=()):
        self.renderer, self.run = renderer, run
        self.said = list(said)
        self.rects = {}
        self.choice = None          # a curse id, or "none"

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.choice = "none"
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for key, rect in self.rects.items():
                if rect.collidepoint(event.pos):
                    self.choice = key
                    return "close"
        return None

    def render(self, screen):
        from ui import backdrops as _bd
        from world.unmapped import curses as K
        _bd.fill(screen, "menu_unmapped", (10, 10, 18))
        r = self.renderer
        self.rects = {}
        W, H = SCREEN_WIDTH, SCREEN_HEIGHT
        run = self.run
        r.draw_text(screen, "A curse is offered", (40, 24), color=(225, 205, 255), size="large")
        r.draw_text(screen, "Take one for the rest of the run, for better rewards, or walk on without one.",
                    (40, 66), color=DIM, size="small")
        y = 92
        for line in self.said[-2:]:
            r.draw_text(screen, line, (40, y), color=(240, 215, 150), size="small")
            y += 20
        offers = run.curse_offer or []
        top = max(140, y + 14)
        n = max(1, len(offers))
        gap = 24
        cw = (W - 80 - gap * (n - 1)) // n
        ch = 260
        for i, cid in enumerate(offers):
            rect = pygame.Rect(40 + i * (cw + gap), top, cw, ch)
            _card(screen, rect)
            cy = rect.y + 18
            r.draw_text(screen, K.name(cid), (rect.x + 20, cy), color=(235, 150, 130), size="large")
            cy += 50
            r.draw_text(screen, "What it does", (rect.x + 20, cy), color=GOLD, size="small")
            cy += 24
            for part in _wrap(r.font_normal, K.text(cid), rect.w - 40):
                r.draw_text(screen, part, (rect.x + 20, cy), color=TEXT)
                cy += 26
            cy += 14
            r.draw_text(screen, "What it pays", (rect.x + 20, cy), color=GOLD, size="small")
            cy += 24
            for part in _wrap(r.font_normal, K.pays(cid), rect.w - 40):
                r.draw_text(screen, part, (rect.x + 20, cy), color=(170, 220, 160))
                cy += 26
            self.rects[cid] = pygame.Rect(rect.x + 20, rect.bottom - 56, rect.w - 40, 38)
            r.draw_button(screen, self.rects[cid], f"Take the {K.name(cid)}")
        # what this run already carries: curses, blessings and affixes, each with what it does
        from world.unmapped import affixes as A, blessings as B
        foot = pygame.Rect(40, top + ch + 20, W - 80, H - (top + ch + 20) - 24)
        _card(screen, foot)
        fx, fy = foot.x + 18, foot.y + 14
        bonus = K.fragment_bonus(run.curses)
        r.draw_text(screen, f"This run so far  (curses pay +{int(round(bonus * 100))}% Charted Fragments)", (fx, fy),
                    color=GOLD)
        fy += 30
        col_w = (foot.w - 60) // 3
        cols = [("Curses", [(K.name(c), K.text(c)) for c in run.curses]),
                ("Blessings", [(B.name(b), B.text(b)) for b in run.blessings]),
                ("Affixes", [(A.name(a), A.text(a)) for a in run.affixes])]
        for ci, (head, rows) in enumerate(cols):
            cx, cy = fx + ci * (col_w + 12), fy
            r.draw_text(screen, head, (cx, cy), color=(235, 190, 150), size="small")
            cy += 22
            if not rows:
                r.draw_text(screen, "None yet.", (cx, cy), color=DIM, size="small")
            for nm, tx in rows:
                if cy > foot.bottom - 58:
                    r.draw_text(screen, "and more...", (cx, cy), color=DIM, size="small")
                    break
                r.draw_text(screen, nm, (cx, cy), color=TEXT, size="small")
                cy += 18
                for part in _wrap(r.font_small, tx, col_w - 10)[:2]:
                    r.draw_text(screen, part, (cx + 10, cy), color=DIM, size="small")
                    cy += 17
                cy += 4
        self.rects["none"] = pygame.Rect(foot.right - 236, foot.bottom - 48, 220, 34)
        r.draw_button(screen, self.rects["none"], "No curse this time")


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


class OutpostPanel:
    """The Unmapped Outpost in town (world/unmapped/loadout.py): buy and upgrade blessings with Charted Fragments, and
    load them into your slots. Full screen on the gate painting."""

    def __init__(self, renderer, hero, party):
        self.renderer, self.hero, self.party = renderer, hero, party
        from world.unmapped import loadout as LO
        self.group = LO.GROUPS[0]
        self.sel = None
        self.choice = None
        self.rects = {}
        self.note = ""

    def _wallet(self):
        from world.town.economy import Wallet
        return Wallet(self.party, self.hero)

    def handle_event(self, event):
        from world.unmapped import loadout as LO
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "close"
        if event.type == pygame.MOUSEWHEEL and self.group == "Curios":
            self.cscroll = max(0, min(getattr(self, "cmax", 0), getattr(self, "cscroll", 0) - event.y))
            return None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for key, rect in list(self.rects.items()):
                if not rect.collidepoint(event.pos):
                    continue
                if key == "close":
                    return "close"
                if key.startswith("group:"):
                    self.group = key[6:]
                elif key.startswith("ckind:"):
                    self.ckind, self.cscroll = key[6:], 0
                elif key.startswith("pick:"):
                    self.sel = key[5:]
                elif key == "buy_curio" and self.sel:
                    from world.unmapped import curios as CU
                    self.note = CU.buy(self.sel, self._wallet())
                elif key == "buy" and self.sel:
                    self.note = LO.buy(self.sel, self._wallet())
                elif key == "upgrade" and self.sel:
                    self.note = LO.upgrade(self.sel, self._wallet())
                elif key == "load" and self.sel:
                    self.note = LO.load(self.sel)
                elif key == "unload" and self.sel:
                    self.note = LO.unload(self.sel)
                return None
        return None

    def render(self, screen):
        from ui import backdrops as _bd
        from world.unmapped import loadout as LO
        _bd.fill(screen, "menu_unmapped", (10, 10, 18))
        r = self.renderer
        self.rects = {}
        W, H = SCREEN_WIDTH, SCREEN_HEIGHT
        owned = LO.owned()
        loaded = LO.loaded()
        frags = self._wallet().count("charted_fragment")
        r.draw_text(screen, "The Unmapped Outpost", (40, 24), color=(225, 205, 255), size="large")
        r.draw_text(screen, "Blessings bought here are yours to keep. Load them before a run, and they're on for your "
                            "whole party until it ends.", (40, 66), color=DIM, size="small")
        r.draw_text(screen, f"Charted Fragments: {frags:,}", (W - 420, 32), color=(235, 210, 150))
        self.rects["close"] = pygame.Rect(W - 140, 24, 100, 34)
        r.draw_button(screen, self.rects["close"], "Close")
        # ---- the groups and the list
        left = pygame.Rect(40, 100, 520, H - 124)
        _card(screen, left)
        gx, gy = left.x + 14, left.y + 12
        for g in LO.GROUPS + ["Curios"]:
            w = r.font_small.size(g)[0] + 20
            if gx + w > left.right - 12:
                gx, gy = left.x + 14, gy + 32
            rect = pygame.Rect(gx, gy, w, 26)
            self.rects["group:" + g] = rect
            on = g == self.group
            pygame.draw.rect(screen, (60, 48, 90) if on else (24, 20, 36), rect, border_radius=5)
            pygame.draw.rect(screen, (225, 205, 255) if on else (110, 96, 140), rect, 1, border_radius=5)
            r.draw_text(screen, g, (rect.x + 10, rect.y + 4), color=TEXT if on else DIM, size="small")
            gx += w + 8
        y = gy + 40
        mouse = pygame.mouse.get_pos()
        if self.group == "Curios":
            self._curio_list(screen, r, left, y, mouse)
        for bid in [b for b in LO.BLESSINGS if LO.group(b) == self.group]:
            rect = pygame.Rect(left.x + 12, y, left.w - 24, 28)
            self.rects["pick:" + bid] = rect
            if bid == self.sel or rect.collidepoint(mouse):
                pygame.draw.rect(screen, (50, 40, 76) if bid == self.sel else (32, 28, 48), rect, border_radius=4)
            rank = owned.get(bid)
            r.draw_text(screen, LO.name(bid), (rect.x + 10, rect.y + 5), color=TEXT if rank else DIM, size="small")
            tag = (f"Rank {rank}" + ("  loaded" if bid in loaded else "")) if rank else f"{LO.buy_cost(bid)} to buy"
            r.draw_text(screen, tag, (rect.right - 10 - r.font_small.size(tag)[0], rect.y + 5),
                        color=(170, 220, 160) if bid in loaded else (235, 210, 150) if rank else DIM, size="small")
            y += 30
        # ---- the chosen blessing
        right = pygame.Rect(left.right + 20, 100, W - left.right - 60, 300)
        _card(screen, right)
        x, y = right.x + 18, right.y + 14
        from world.unmapped import curios as CU
        if self.sel is not None and CU.get(self.sel) is not None:
            self._curio_card(screen, r, right, x, y)
        elif self.sel is None:
            curio = self.group == "Curios"
            r.draw_text(screen, "Pick one to see it." if curio else "Pick a blessing to see what it does.", (x, y),
                        color=DIM)
            for part in _wrap(r.font_small, "Titles, forms and mounts are yours on every character. Some are only sold "
                                            "to those who've been deep enough." if curio else
                                            "Each one has ten ranks. Buying one costs 40, 80 or 150 Charted Fragments "
                                            "by how strong it is, and each rank after costs eight times that rank "
                                            "squared.", right.w - 36):
                y += 22
                r.draw_text(screen, part, (x, y + 12), color=DIM, size="small")
            out = _outpost_picture(right.h - 110)
            if out is not None:
                screen.blit(out, (right.centerx - out.get_width() // 2, right.bottom - 12 - out.get_height()))
        else:
            bid = self.sel
            rank = owned.get(bid, 0)
            r.draw_text(screen, LO.name(bid), (x, y), color=GOLD, size="large")
            r.draw_text(screen, f"{LO.group(bid)}.  " + (f"Rank {rank} of {LO.MAX_RANK}." if rank else "Not bought."),
                        (x, y + 40), color=DIM, size="small")
            y += 70
            label = f"At rank {rank}:" if rank else "At rank 1:"
            r.draw_text(screen, label, (x, y), color=(235, 190, 150), size="small")
            y += 20
            for part in _wrap(r.font_normal, LO.text(bid, max(1, rank)), right.w - 36):
                r.draw_text(screen, part, (x, y), color=TEXT)
                y += 24
            if rank and rank < LO.MAX_RANK:
                y += 6
                r.draw_text(screen, f"At rank {rank + 1}:", (x, y), color=(235, 190, 150), size="small")
                y += 20
                for part in _wrap(r.font_small, LO.text(bid, rank + 1), right.w - 36):
                    r.draw_text(screen, part, (x, y), color=DIM, size="small")
                    y += 19
            by = right.bottom - 52
            if not rank:
                self.rects["buy"] = pygame.Rect(x, by, 240, 36)
                r.draw_button(screen, self.rects["buy"], f"Buy for {LO.buy_cost(bid)}")
            elif rank < LO.MAX_RANK:
                self.rects["upgrade"] = pygame.Rect(x, by, 280, 36)
                r.draw_button(screen, self.rects["upgrade"], f"Rank {rank + 1} for {LO.upgrade_cost(rank + 1):,}")
            if rank:
                key = "unload" if bid in loaded else "load"
                self.rects[key] = pygame.Rect(right.right - 198, by, 180, 36)
                r.draw_button(screen, self.rects[key], "Take it out" if key == "unload" else "Load it")
        # ---- the slots
        slots = pygame.Rect(right.x, right.bottom + 20, right.w, H - right.bottom - 44)
        _card(screen, slots)
        n = LO.slots()
        r.draw_text(screen, f"Your loadout: {len(loaded)} of {n} slots", (slots.x + 18, slots.y + 12), color=GOLD)
        nxt = LO.next_slot_at()
        if nxt:
            msg = f"Another slot opens at depth {nxt}."
            r.draw_text(screen, msg, (slots.right - 18 - r.font_small.size(msg)[0], slots.y + 16), color=DIM,
                        size="small")
        sw = (slots.w - 36 - 3 * 10) // 4
        for i in range(8):
            rect = pygame.Rect(slots.x + 18 + (i % 4) * (sw + 10), slots.y + 46 + (i // 4) * 66, sw, 56)
            if i < len(loaded):
                bid = loaded[i]
                self.rects["pick:" + bid] = rect
                pygame.draw.rect(screen, (40, 34, 62), rect, border_radius=6)
                pygame.draw.rect(screen, (190, 160, 90), rect, 1, border_radius=6)
                for j, part in enumerate(_wrap(r.font_small, LO.name(bid), rect.w - 16)[:2]):
                    r.draw_text(screen, part, (rect.x + 8, rect.y + 6 + j * 17), color=TEXT, size="small")
                r.draw_text(screen, f"Rank {owned.get(bid, 1)}", (rect.x + 8, rect.bottom - 20),
                            color=(170, 220, 160), size="small")
            elif i < n:
                pygame.draw.rect(screen, (22, 20, 32), rect, border_radius=6)
                pygame.draw.rect(screen, (110, 96, 140), rect, 1, border_radius=6)
                r.draw_text(screen, "Empty", (rect.x + 8, rect.y + 18), color=DIM, size="small")
            else:
                pygame.draw.rect(screen, (14, 12, 20), rect, border_radius=6)
                pygame.draw.rect(screen, (60, 54, 76), rect, 1, border_radius=6)
                d = LO.SLOT_DEPTHS[i - LO.BASE_SLOTS]
                r.draw_text(screen, f"Opens at depth {d}", (rect.x + 8, rect.y + 18), color=(110, 105, 120),
                            size="small")
        r.draw_text(screen, "Loaded blessings switch on when you go through the gate, and they can't be changed once "
                            "you're inside.", (slots.x + 18, slots.y + 184), color=DIM, size="small")
        if self.note:
            r.draw_text(screen, self.note, (slots.x + 18, slots.bottom - 28), color=(240, 215, 150), size="small")


CURIO_KINDS = (("title", "Titles"), ("form", "Forms"), ("mount", "Mounts"), ("decor", "Decor"), ("seal", "Insurance"))
CURIO_ROW = 26


def _curio_list(self, screen, r, left, y, mouse):
    """The Curios tab: a row of kinds, then that kind's list, scrolled with the wheel when it's longer than the box."""
    from world.unmapped import curios as CU
    kind = getattr(self, "ckind", "title")
    x = left.x + 12
    for k, label in CURIO_KINDS:
        w = r.font_small.size(label)[0] + 20
        rect = pygame.Rect(x, y, w, 26)
        self.rects["ckind:" + k] = rect
        on = k == kind
        pygame.draw.rect(screen, (60, 48, 90) if on else (28, 24, 40), rect, border_radius=5)
        pygame.draw.rect(screen, (200, 170, 230) if on else (90, 80, 110), rect, 1, border_radius=5)
        r.draw_text(screen, label, (rect.x + 10, rect.y + 4), color=TEXT if on else DIM, size="small")
        x += w + 6
    y += 36
    deep = CU.deepest()
    items = sorted((c for c in CU.on_sale() if c["kind"] == kind), key=lambda c: (c["depth"], c["price"]))
    box = pygame.Rect(left.x + 8, y, left.w - 16, left.bottom - 10 - y)
    fits = max(1, box.h // CURIO_ROW)
    self.cmax = max(0, len(items) - fits)
    self.cscroll = max(0, min(getattr(self, "cscroll", 0), self.cmax))
    self.cbox = box
    for n, c in enumerate(items[self.cscroll:self.cscroll + fits]):
        rect = pygame.Rect(left.x + 12, y + n * CURIO_ROW, left.w - 24 - (12 if self.cmax else 0), CURIO_ROW - 2)
        self.rects["pick:" + c["id"]] = rect
        if c["id"] == self.sel or rect.collidepoint(mouse):
            pygame.draw.rect(screen, (50, 40, 76) if c["id"] == self.sel else (32, 28, 48), rect, border_radius=4)
        have = CU.owned(c["id"])
        locked = deep < c["depth"]
        r.draw_text(screen, c["name"].replace("Title: ", "").replace("Reins of the ", "").replace("Charm of ", ""),
                    (rect.x + 10, rect.y + 4), color=DIM if locked else TEXT, size="small")
        tag = "Yours" if have else (f"Depth {c['depth']}" if locked else f"{c['price']:,}")
        r.draw_text(screen, tag, (rect.right - 10 - r.font_small.size(tag)[0], rect.y + 4),
                    color=(170, 220, 160) if have else DIM if locked else (235, 210, 150), size="small")
    if self.cmax:
        # a thin scroll bar down the right edge, so it's plain there's more
        track = pygame.Rect(box.right - 8, box.y, 5, fits * CURIO_ROW)
        pygame.draw.rect(screen, (40, 34, 56), track, border_radius=3)
        th = max(20, int(track.h * fits / len(items)))
        ty = track.y + int((track.h - th) * self.cscroll / self.cmax)
        pygame.draw.rect(screen, (170, 150, 210), (track.x, ty, track.w, th), border_radius=3)


_CURIO_PICS = {}


def _curio_picture(c, size):
    """The picture for a curio's card: a mount facing you, a decor piece, a form's own sprite; None for the rest."""
    key = (c["id"], size)
    if key not in _CURIO_PICS:
        path = None
        if c["kind"] == "mount":
            path = f"assets/mounts/{c['id']}_down.png"
        elif c["kind"] == "decor":
            path = f"assets/props/town/{c['id']}.png"
        elif c["kind"] == "form":
            from world.unmapped import curios as CU
            e = next((x for x in CU.collectables() if x["id"] == c["id"]), None)
            path = e and e["effect"]["sprite"]
        img = None
        if path:
            try:
                img = pygame.image.load(path).convert_alpha()
                k = min(size / img.get_width(), size / img.get_height())
                img = pygame.transform.smoothscale(img, (max(1, int(img.get_width() * k)),
                                                         max(1, int(img.get_height() * k))))
            except Exception:                   # noqa: BLE001
                img = None
        _CURIO_PICS[key] = img
    return _CURIO_PICS[key]


def _curio_card(self, screen, r, right, x, y):
    from world.unmapped import curios as CU
    c = CU.get(self.sel)
    r.draw_text(screen, c["name"], (x, y), color=GOLD, size="large")
    y += 44
    pic = _curio_picture(c, 150)
    text_w = right.w - 36 - (170 if pic else 0)
    for part in _wrap(r.font_normal, c["blurb"], text_w):
        r.draw_text(screen, part, (x, y), color=TEXT)
        y += 24
    y += 8
    deep = CU.deepest()
    if c["depth"]:
        for part in _wrap(r.font_small, f"Sold to those who've reached depth {c['depth']}. You've reached {deep}.",
                          text_w):
            r.draw_text(screen, part, (x, y), color=DIM, size="small")
            y += 20
    if c["kind"] == "seal":
        r.draw_text(screen, f"Seals carried: {CU.seals()} of {CU.SEAL_MAX}.", (x, y), color=DIM, size="small")
    if pic:
        screen.blit(pic, (right.right - 20 - pic.get_width(), right.y + 56 + (150 - pic.get_height()) // 2))
    by = right.bottom - 52
    if CU.owned(c["id"]):
        r.draw_text(screen, "Yours." if c["kind"] != "seal" else "You're carrying one.", (x, by + 8),
                    color=(170, 220, 160))
    elif deep < c["depth"]:
        r.draw_text(screen, f"Reach depth {c['depth']} to buy it.", (x, by + 8), color=DIM)
    else:
        self.rects["buy_curio"] = pygame.Rect(x, by, 260, 36)
        r.draw_button(screen, self.rects["buy_curio"], f"Buy for {c['price']:,}")


OutpostPanel._curio_list = _curio_list
OutpostPanel._curio_card = _curio_card

_OUTPOST = {}


def _outpost_picture(height):
    height = int(height)
    if height < 60:
        return None
    if height not in _OUTPOST:
        try:
            from world.town.catalog import BUILDINGS
            img = pygame.image.load(BUILDINGS["unmapped_outpost"]["sprite"]).convert_alpha()
            k = height / img.get_height()
            _OUTPOST[height] = pygame.transform.smoothscale(img, (int(img.get_width() * k), height))
        except Exception:                   # noqa: BLE001
            _OUTPOST[height] = None
    return _OUTPOST[height]


# ====================================================================== the Wall of Runs
class WallPanel:
    """The Wall of Runs in town (claude/unmapped_town_design.md 3.7): your deepest runs, your last ten, each settler's
    deepest run with you, and the strangest things you've beaten down there. Full screen on the gate painting."""

    def __init__(self, renderer, hero=None, party=None):
        self.renderer, self.hero, self.party = renderer, hero, party
        self.rects = {}

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_SPACE):
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rects.get("close") and self.rects["close"].collidepoint(event.pos):
                return "close"
        return None

    @staticmethod
    def _run_line(e):
        track = "level 60" if e.get("track") == "60" else "levelling"
        end = {"left": "came home", "wiped": "fell", "cleared": "came home"}.get(e.get("why"), "came home")
        who = e.get("with") or []
        line = f"Depth {e.get('reached', 0)} ({track}), {end}"
        if who:
            line += " with " + (", ".join(who[:-1]) + " and " + who[-1] if len(who) > 1 else who[0])
        return line + "."

    def render(self, screen):
        from ui import backdrops as _bd
        from world.unmapped import run as R
        _bd.fill(screen, "menu_unmapped", (10, 10, 18))
        r = self.renderer
        self.rects = {}
        W, H = SCREEN_WIDTH, SCREEN_HEIGHT
        rec = R.records()
        st = R.stats()
        r.draw_text(screen, "The Wall of Runs", (40, 24), color=(225, 205, 255), size="large")
        r.draw_text(screen, f"{rec.get('runs', 0)} runs through the gate. Deepest at level 60: depth "
                            f"{rec['best'].get('60', 0)}. Deepest while levelling: depth "
                            f"{rec['best'].get('levelling', 0)}.", (40, 66), color=DIM, size="small")
        self.rects["close"] = pygame.Rect(W - 140, 24, 100, 34)
        r.draw_button(screen, self.rects["close"], "Close")
        colw = (W - 80 - 40) // 3
        top = 100
        cards = [pygame.Rect(40 + i * (colw + 20), top, colw, H - top - 24) for i in range(3)]
        for c in cards:
            _card(screen, c)

        def head(card, y, text):
            r.draw_text(screen, text, (card.x + 16, y), color=GOLD)
            return y + 30

        def lines(card, y, items, limit_y, empty):
            if not items:
                for part in _wrap(r.font_small, empty, card.w - 32):
                    r.draw_text(screen, part, (card.x + 16, y), color=DIM, size="small")
                    y += 19
                return y + 8
            for it in items:
                parts = _wrap(r.font_small, it, card.w - 32)
                if y + 19 * len(parts) > limit_y:
                    break
                for part in parts:
                    r.draw_text(screen, part, (card.x + 16, y), color=TEXT, size="small")
                    y += 19
                y += 6
            return y + 6

        # ---- the deepest runs, each track
        c = cards[0]
        y = head(c, c.y + 14, "The deepest runs")
        deep = rec.get("deepest", [])
        half = c.y + (c.h // 2)
        r.draw_text(screen, "At level 60", (c.x + 16, y), color=(235, 190, 150), size="small")
        y = lines(c, y + 22, [self._run_line(e) for e in deep if e.get("track") == "60"], half,
                  "Nothing carved here yet.")
        y = max(y, half)
        r.draw_text(screen, "While levelling", (c.x + 16, y), color=(235, 190, 150), size="small")
        lines(c, y + 22, [self._run_line(e) for e in deep if e.get("track") != "60"], c.bottom - 12,
              "Nothing carved here yet.")
        # ---- the last ten
        c = cards[1]
        y = head(c, c.y + 14, "The last ten runs")
        lines(c, y, [f"Run {e.get('run', '?')}: " + self._run_line(e) for e in reversed(rec.get("recent", []))],
              c.bottom - 12, "No runs yet. The wall is waiting.")
        # ---- who's been down with you, and the strangest things beaten
        c = cards[2]
        y = head(c, c.y + 14, "Deepest with you")
        withs = sorted(rec.get("with", {}).values(), key=lambda v: -int(v.get("reached", 0)))
        shown = withs[:6]
        items = [f"{v['name']}: depth {v['reached']}" + (" while levelling" if v.get("track") != "60" else "")
                 for v in shown]
        if len(withs) > len(shown):
            items.append(f"{len(withs) - len(shown)} more have been down there with you.")
        y = lines(c, y, items, c.y + c.h // 2 + 20, "No one has been down there with you yet.")
        y = max(y, c.y + c.h // 2 + 24)
        y = head(c, y, "The strangest things")
        odd = []
        n_orig = len(st.get("originals", []))
        if n_orig:
            from world.unmapped.originals import NAMES
            odd.append(f"{n_orig} of the Unmapped's {len(NAMES)} originals beaten.")
        if st.get("warped"):
            odd.append(f"{st['warped']} warped {'boss' if st['warped'] == 1 else 'bosses'} put down.")
        if st.get("nemeses"):
            odd.append(f"{st['nemeses']} {'Nemesis' if st['nemeses'] == 1 else 'Nemeses'} settled.")
        if st.get("mimics"):
            odd.append(f"{st['mimics']} {'chest' if st['mimics'] == 1 else 'chests'} that bit back.")
        if st.get("most_curses"):
            odd.append(f"{st['most_curses']} curses carried at once.")
        lines(c, y, odd, c.bottom - 12, "Nothing strange beaten yet.")
