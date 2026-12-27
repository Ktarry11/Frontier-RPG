"""The Dungeon Atlas (J): every dungeon, its lore, its bosses, what they do and what they drop (world/atlas.py,
docs/dungeon_atlas_design.md).

Kyle, 30 Nov 2026: "a tab that shows dungeon name and level, as well as where it is (parent zone only) when you click
on the dungeon it opens up and has a paragraph of lore on the dungeon itself. This will have all the bosses in it too.
Each boss can be clicked on and it has some lore on them, but also has a spot for drops and abilities (normal and
heroic). These are all blank until you fight the boss or get the drop."

Three views: the list (left column, always), a dungeon's page, and a boss's page with Normal / Heroic tabs. A boss is
"???" until fought; an ability shows once it has been used on that difficulty; every possible drop has a slot, "?"
until it has dropped. Account-wide: every character fills in the same book. It never says how to beat anything.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.scrollbar import ScrollBar
from ui import kit
from ui import backdrops as _bd

LEFT, TOP = 24, 96
LIST_W = 430
ROW_H = 46
PAGE_X = LEFT + LIST_W + 26
PAGE_W = SCREEN_WIDTH - PAGE_X - 24
GREY, DIM, GREEN, GOLD = (170, 170, 180), (95, 95, 105), (140, 220, 160), (230, 200, 120)
RARITY = {"common": (235, 235, 235), "uncommon": (30, 255, 0), "rare": (0, 112, 221), "epic": (163, 53, 238)}
PANEL, PANEL_EDGE, SELECTED = (18, 18, 26), (60, 60, 78), (44, 52, 78)


def atlas_tiers():
    from world.atlas import RAID_TIERS
    return RAID_TIERS


class _Role:
    """Just enough of a person to draw their role badge (combat/party_role.draw_role_icon)."""

    def __init__(self, role):
        self.party_role = role


class AtlasScreen(BaseScreen):
    def __init__(self, state_manager, icon_ui_helper=None):
        super().__init__(state_manager)
        self.icon_ui_helper = icon_ui_helper or getattr(state_manager, "icon_ui_helper", None)
        self.run = None              # selected dungeon run
        self.boss = None             # selected boss (None: the dungeon page)
        self.diff = "normal"
        self.scroll = 0              # the list
        self.page_scroll = 0         # the page, in pixels
        self.bar = ScrollBar()
        self.close_rect = pygame.Rect(SCREEN_WIDTH - 150, 22, 126, 44)
        self.rows, self.boss_rects, self.tab_rects, self.back_rect = [], [], [], None
        self.drop_rects = []          # (rect, item name) for the found drops: hover shows the item's card
        self._items = {}              # (boss, diff, name) -> Item, built once
        self._page_h = 0
        # THE DUNGEON FINDER (world/dungeon_finder.py): the button on a cleared dungeon's page, and who it's found
        self.find_rect = None
        self.offer = None             # {"d", "diff", "found", "no": ids you've said no to} while it's asking you
        self.offer_rects = []         # [(rect, "go" | "again" | "no")]
        self.finder_line = ""
        self.random_rects = []        # [(rect, difficulty)] along the top
        self.random_line = ""

    # ------------------------------------------------------------ data
    def _visible(self):
        from world import atlas
        return atlas.visible()

    def _entry(self, run):
        from world import atlas
        return next((d for d in atlas.book() if d["run"] == run), None)

    def _location(self, d):
        from world import atlas
        if d["hidden"]:
            parent = d.get("parent")
            return f"Beneath {atlas.display_name(atlas.run_of_zone(parent) or parent)}" if parent else "Hidden"
        return d.get("parent") or "Unknown"

    def _drops_found(self, d, rec, diff):
        from world import atlas
        have = total = 0
        for b in atlas.bosses_for(d, diff):
            if atlas.hoard_of(b):
                continue
            poss = atlas.possible_drops(b, diff)
            total += len(poss)
            have += len(set(poss) & set(rec.seen_drops(b, diff)))
        return have, total

    def _diffs(self, d):
        """The difficulties a run has: a heroic-only dungeon (world/heroic.HEROIC_ONLY) has no Normal."""
        from world.heroic import HEROIC_ONLY
        if d.get("kind") == "raid":
            return ("normal",) + atlas_tiers()
        if any(p in HEROIC_ONLY for p in d.get("parts") or [d["run"]]):
            return ("heroic",)
        return ("normal", "heroic") + (("mythic",) if d.get("mythic") else ())

    def _tabs(self, screen, x, y, diffs):
        """Normal / Heroic. Kyle, 17 Dec 2026: "for atlas we likely need a basic and heroic tab for each dungeon as
        they drop different stuff". One choice for the dungeon page and its boss pages."""
        if self.diff not in diffs:
            self.diff = diffs[0]
        tx = x
        for diff in diffs:
            r = pygame.Rect(tx, y, 130, 36)
            self.renderer.draw_button(screen, r, self._diff_name(diff, diffs),
                                      color=(70, 90, 130) if self.diff == diff else (36, 40, 56))
            self.tab_rects.append((r, diff))
            tx += 138
        return y + 50

    @staticmethod
    def _diff_name(diff, diffs):
        return diff.capitalize()

    # ------------------------------------------------------------ input
    def handle_event(self, event):
        if self.offer is not None:
            self._offer_event(event)
            return
        new = self.bar.handle_event(event, self.scroll)
        if new is not None:
            self.scroll = new
            return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.boss:
                    self.boss, self.page_scroll = None, 0
                else:
                    self.state_manager.transition_to(GameState.OVERWORLD)
            elif event.key == pygame.K_j:
                self.state_manager.transition_to(GameState.OVERWORLD)
            return
        if event.type == pygame.MOUSEWHEEL:
            pos = pygame.mouse.get_pos()
            if pos[0] < PAGE_X - 10:
                self.scroll = max(0, self.scroll - event.y)
            else:
                self.page_scroll = max(0, min(self._page_h, self.page_scroll - event.y * 40))
            return
        if event.type != pygame.MOUSEBUTTONDOWN or getattr(event, "button", 1) != 1:
            return
        pos = event.pos
        if self.close_rect.collidepoint(pos):
            self.state_manager.transition_to(GameState.OVERWORLD)
            return
        for rect, run in self.rows:
            if rect.collidepoint(pos):
                self.run, self.boss, self.page_scroll, self.finder_line = run, None, 0, ""
                return
        for rect, diff in self.random_rects:
            if rect.collidepoint(pos):
                self._random(diff)
                return
        if self.find_rect and self.find_rect.collidepoint(pos):
            self._ask_finder(self._entry(self.run))
            return
        if self.back_rect and self.back_rect.collidepoint(pos):
            self.boss, self.page_scroll = None, 0
            return
        for rect, diff in self.tab_rects:
            if rect.collidepoint(pos):
                self.diff = diff
                return
        for rect, boss in self.boss_rects:
            if rect.collidepoint(pos):
                self.boss, self.page_scroll = boss, 0
                return

    # ------------------------------------------------------------ the dungeon finder
    def _ask_finder(self, d):
        from world import dungeon_finder as finder
        no = finder.why_not(d, self.diff, self.state_manager)
        if no:
            self.finder_line = no
            return
        self.finder_line = ""
        self.offer = {"d": d, "diff": self.diff, "found": finder.pick(self.state_manager.get_party()), "no": set()}

    def _random(self, diff):
        """Random Dungeon, Random Heroic and Random Mythic."""
        from world import dungeon_finder as finder
        d, no = finder.any_of(diff, self.state_manager)
        self.random_line = no or ""
        if d is not None:
            self.offer = {"d": d, "diff": diff, "found": finder.pick(self.state_manager.get_party()), "no": set()}

    def _offer_event(self, event):
        from world import dungeon_finder as finder
        said = None
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            said = "no"
        elif event.type == pygame.KEYDOWN and event.key in (pygame.K_RETURN, pygame.K_SPACE):
            said = "go"
        elif event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            said = next((what for rect, what in self.offer_rects if rect.collidepoint(event.pos)), None)
        o = self.offer
        if said == "no":
            self.offer = None
        elif said == "again":
            for f in o["found"]:
                if f["kind"] != "bench":
                    o["no"].add(f["who"]["id"] if f["kind"] == "stranger" else f["who"].recruit_id)
            o["found"] = finder.pick(self.state_manager.get_party(), but=o["no"])
        elif said == "go":
            self.offer = None
            ok, line = finder.go(self.state_manager, o["d"], o["diff"], o["found"])
            if not ok:
                self.finder_line = self.random_line = line
                return
            world = self.state_manager.states.get(GameState.OVERWORLD)
            if world is not None and hasattr(world, "_notify"):
                world._notify(line, (150, 210, 255), duration=6.0)
            self.state_manager.transition_to(GameState.OVERWORLD)

    def _render_offer(self, screen):
        """Who's coming, before anybody goes anywhere."""
        from combat.party_role import LABEL, draw_role_icon, role_of
        from ui.recruit_portrait import get_recruit_face
        from world import atlas
        o, party = self.offer, self.state_manager.get_party()
        scrim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        scrim.fill((4, 6, 14, 190))
        screen.blit(scrim, (0, 0))
        box = pygame.Rect(0, 0, 640, 496)
        box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        kit.panel(screen, box, "case", 0.36, shadow=True, clasp=False, sheer=64)
        name = atlas.display_name(o["d"]["run"]) + ("" if o["diff"] == "normal" else f" ({o['diff'].capitalize()})")
        self.renderer.draw_text(screen, self.renderer.truncate(name, box.w - 60, size="large"), (box.centerx, box.y + 26), size="large", color=COLOR_GOLD, center=True)
        rows = [(m.name, role_of(m), "You" if m is party.player else f"Level {m.level} {m.char_class}, with you already", getattr(m, "recruit_id", None), GREY) for m in party.members]
        rows += [(f["name"], f["role"], f["about"], f["who"].recruit_id if f["kind"] != "stranger" else None, GREEN) for f in o["found"]]
        y = box.y + 76
        for who, role, about, rid, tone in rows[:5]:
            r = pygame.Rect(box.x + 34, y, box.w - 68, 58)
            kit.plate(screen, r, PANEL, PANEL_EDGE)
            face = get_recruit_face(rid, 46) if rid else None
            if face is not None:
                screen.blit(face, (r.x + 8, r.y + 6))
            draw_role_icon(screen, _Role(role), pygame.Rect(r.x + 64, r.y + 14, 30, 30))
            self.renderer.draw_text(screen, who, (r.x + 106, r.y + 8), color=COLOR_WHITE)
            self.renderer.draw_text(screen, about, (r.x + 106, r.y + 32), size="small", color=tone)
            self.renderer.draw_text(screen, LABEL[role], (r.right - 74, r.y + 19), color=GOLD)
            y += 64
        self.offer_rects = []
        labels = [("go", "Go")] + ([("again", "Somebody else")] if any(f["kind"] != "bench" for f in o["found"]) else []) + [("no", "Never mind")]
        x = box.centerx - (len(labels) * 176 - 14) // 2
        for what, label in labels:
            r = pygame.Rect(x, box.bottom - 72, 162, 44)
            self.renderer.draw_button(screen, r, label)
            self.offer_rects.append((r, what))
            x += 176

    # ------------------------------------------------------------ drawing
    def render(self, screen):
        from world import atlas
        rec = atlas.record()
        _bd.fill(screen, "menu_archive", (10, 10, 16))
        kit.panel(screen, pygame.Rect(2, 2, SCREEN_WIDTH - 4, SCREEN_HEIGHT - 4), "case", 0.36, shadow=False, clasp=False, sheer=64)
        kit.heading(self.renderer, screen, "Dungeon Atlas", (34, 14))
        vis = self._visible()
        cleared = sum(1 for d in vis if d["bosses"] and all(rec.has_fought(b) for b in d["bosses"]))
        self.renderer.draw_text(screen, self.random_line or f"Shared by every character on this install.  {len(vis)} places known, "
                                        f"{cleared} fully explored.", (LEFT, 62), color=(240, 170, 140) if self.random_line else GREY)
        self.random_rects = []
        for i, diff in enumerate(("normal", "heroic", "mythic")):
            r = pygame.Rect(self.close_rect.x - 12 - (3 - i) * 172, 22, 164, 44)
            self.renderer.draw_button(screen, r, "Random " + ("Dungeon" if diff == "normal" else diff.capitalize()), color=(58, 92, 66))
            self.random_rects.append((r, diff))
        self.renderer.draw_button(screen, self.close_rect, "Close (J)")
        if self.run is None and vis:
            self.run = vis[0]["run"]
        self._list(screen, vis, rec)
        d = self._entry(self.run) if self.run else None
        self.boss_rects, self.tab_rects, self.back_rect, self.drop_rects, self.find_rect = [], [], None, [], None
        page = pygame.Rect(PAGE_X, TOP, PAGE_W, SCREEN_HEIGHT - TOP - 20)
        kit.plate(screen, page, PANEL, PANEL_EDGE)
        if d is None:
            return
        clip = screen.get_clip()
        screen.set_clip(page.inflate(-4, -4))
        y = page.y + 14 - self.page_scroll
        if self.boss:
            y = self._boss_page(screen, d, rec, page, y)
        else:
            y = self._dungeon_page(screen, d, rec, page, y)
        screen.set_clip(clip)
        self._page_h = max(0, (y + self.page_scroll) - (page.bottom - 20))
        if self.offer is not None:
            self._render_offer(screen)
            return
        self._hover(screen, page)

    def _hover(self, screen, page):
        """A found drop's card, the same one the auction house shows (Kyle: "hover over the items to see stats")."""
        pos = pygame.mouse.get_pos()
        if not page.collidepoint(pos):
            return
        for rect, name in self.drop_rects:
            if rect.collidepoint(pos):
                from world import atlas
                key = (self.boss, self.diff, name)
                if key not in self._items:
                    self._items[key] = atlas.drop_item(self.boss, self.diff, name)
                item = self._items[key]
                if item is None:
                    # a set token isn't gear: its own short card (world/set_tokens.py)
                    from world import set_tokens
                    tok = next((t for t in set_tokens.data().get("tokens", {}).values() if t.get("name") == name), None)
                    if tok:
                        from ui.market_widgets import draw_tooltip
                        draw_tooltip(self.renderer, screen, [(name, RARITY["epic"]), ("Set token", GREY),
                                                             (tok.get("description", ""), COLOR_WHITE)], pos, width=320)
                    return
                from world.market import goods as G
                from ui.market_widgets import good_lines, draw_tooltip
                lines = [(t, c) for t, c in good_lines(G.pack(item)) if not str(t).startswith("__coins__")]
                draw_tooltip(self.renderer, screen, lines, pos, width=320)
                return

    def _list(self, screen, vis, rec):
        from world import atlas
        self.rows = []
        area_h = SCREEN_HEIGHT - TOP - 20
        per = area_h // ROW_H
        self.scroll = max(0, min(self.scroll, max(0, len(vis) - per)))
        self.bar.draw(screen, ScrollBar.track_for(pygame.Rect(LEFT, TOP, LIST_W, per * ROW_H)), self.scroll,
                      max(0, len(vis) - per), per)
        for i, d in enumerate(vis[self.scroll:self.scroll + per]):
            r = pygame.Rect(LEFT, TOP + i * ROW_H, LIST_W - 14, ROW_H - 4)
            kit.plate(screen, r, SELECTED if d["run"] == self.run else PANEL, PANEL_EDGE)
            lv = d["levels"]
            lvl = f"{lv[0]}" if lv[0] == lv[1] else f"{lv[0]}-{lv[1]}"
            name = self.renderer.truncate(atlas.display_name(d["run"]), LIST_W - 110)
            self.renderer.draw_text(screen, name, (r.x + 10, r.y + 3), color=COLOR_WHITE)
            self.renderer.draw_text(screen, self.renderer.truncate(self._location(d), LIST_W - 110, size="small"),
                                    (r.x + 10, r.y + 23), size="small", color=GREY)
            self.renderer.draw_text(screen, "Raid" if d.get("kind") == "raid" else f"Lv {lvl}",
                                    (r.right - 74, r.y + 12), color=GOLD)
            self.rows.append((r, d["run"]))

    def _wrap(self, screen, text, x, y, width, color=COLOR_WHITE, size="normal", gap=22):
        for line in self.renderer.wrap_text(text, width, size=size):
            self.renderer.draw_text(screen, line, (x, y), color=color, size=size)
            y += gap
        return y

    def _dungeon_page(self, screen, d, rec, page, y):
        from world import atlas
        x, w = page.x + 18, page.w - 36
        lv = d["levels"]
        self.renderer.draw_text(screen, atlas.display_name(d["run"]), (x, y), size="large", color=COLOR_GOLD)
        y += 46
        lvl = f"{lv[0]}" if lv[0] == lv[1] else f"{lv[0]}-{lv[1]}"
        self.renderer.draw_text(screen, f"Level {lvl}   |   {self._location(d)}", (x, y), color=GREY)
        y += 30
        story = (atlas.lore().get("dungeons") or {}).get(d["run"])
        y = self._wrap(screen, story or "Its story hasn't been written into the Atlas yet.", x, y, w,
                       color=COLOR_WHITE if story else DIM) + 10
        y = self._tabs(screen, x, y, self._diffs(d))
        from world import dungeon_finder as finder
        if finder.offered(d, self.diff):
            self.find_rect = pygame.Rect(page.right - 18 - 170, y - 50, 170, 36)
            self.renderer.draw_button(screen, self.find_rect, "Find a group", color=(58, 92, 66))
            if self.finder_line:
                y = self._wrap(screen, self.finder_line, x, y, w, color=(240, 170, 140), size="small", gap=19) + 6
        if self.diff == "mythic":
            y = self._mythic_page(screen, d, x, y, w)
        rules = rec.rules.get(d["run"]) or []
        if rules:
            text = atlas.ability_text().get("_rules", {}).get(d["run"], {})
            entries = {e["name"]: e["text"] for e in text.get(self.diff, [])}
            for name in rules:
                self.renderer.draw_text(screen, name, (x, y), color=GOLD)
                y += 24
                if entries.get(name):
                    y = self._wrap(screen, entries[name], x + 14, y, w - 14, color=GREY, size="small", gap=19)
                y += 6
        have, total = self._drops_found(d, rec, self.diff)
        y += 6
        self.renderer.draw_text(screen, f"{self._diff_name(self.diff, self._diffs(d))} bosses   ({have} of {total} drops found)", (x, y),
                                color=GOLD)
        y += 30
        heroic_only = atlas.heroic_only()
        for b in atlas.bosses_for(d, self.diff):
            met = rec.has_fought(b)                    # on either difficulty: the name is known
            r = pygame.Rect(x, y, w, 40)
            kit.plate(screen, r, (26, 26, 36), PANEL_EDGE)
            self.renderer.draw_text(screen, b if met else "???", (r.x + 12, r.y + 9),
                                    color=COLOR_WHITE if met else DIM)
            if b in (d.get("mythic") or ()):
                self.renderer.draw_text(screen, "Mythic only", (r.right - 290, r.y + 11), size="small", color=GREEN)
            elif b in heroic_only:
                self.renderer.draw_text(screen, "Heroic only", (r.right - 290, r.y + 11), size="small", color=GOLD)
            if rec.has_fought(b, self.diff):
                self.renderer.draw_text(screen, "Defeated", (r.right - 120, r.y + 11), size="small", color=GREEN)
            if met:
                self.boss_rects.append((r, b))
            y += 46
        return y

    def _mythic_page(self, screen, d, x, y, w):
        """What a mythic run is here: the wing that opens, and the three affixes until the next market day (world/mythic.py)."""
        from world import atlas, heroic, mythic
        wing = mythic.WINGS[d["run"]]["zone"]
        self.renderer.draw_text(screen, wing.split(": ", 1)[-1], (x, y), color=GREEN)
        y += 24
        y = self._wrap(screen, (atlas.lore().get("dungeons") or {}).get(wing, ""), x + 14, y, w - 14, color=GREY, size="small", gap=19) + 8
        clock = heroic.market_clock(self.state_manager.get_party())
        no = mythic.why_not(d["run"], clock)
        if no:
            y = self._wrap(screen, no, x + 14, y, w - 14, color=GOLD, size="small", gap=19) + 8
        self.renderer.draw_text(screen, "Until the next market day", (x, y), color=GOLD)
        y += 24
        for a in mythic.todays(clock):
            name, text = mythic.words_of(a)
            y = self._wrap(screen, f"{name}. {text}", x + 14, y, w - 14, color=GREY, size="small", gap=19) + 3
        return y + 8

    def _boss_page(self, screen, d, rec, page, y):
        from world import atlas
        x, w = page.x + 18, page.w - 36
        self.back_rect = pygame.Rect(x, y, 150, 34)
        self.renderer.draw_button(screen, self.back_rect, "< " + self.renderer.truncate(
            atlas.display_name(d["run"]), 120, size="small"))
        y += 46
        self.renderer.draw_text(screen, self.boss, (x, y), size="large", color=COLOR_GOLD)
        y += 46
        story = (atlas.lore().get("bosses") or {}).get(self.boss)
        y = self._wrap(screen, story or "Their story hasn't been written into the Atlas yet.", x, y, w,
                       color=COLOR_WHITE if story else DIM) + 12
        # Normal / Heroic (a heroic-only boss has only the one)
        y = self._tabs(screen, x, y, ("mythic",) if self.boss in (d.get("mythic") or ()) else tuple(x for x in self._diffs(d) if x != "normal")
                       if self.boss in atlas.heroic_only() else self._diffs(d))
        # abilities
        texts = {e["name"]: e["text"] for e in (atlas.ability_text().get(self.boss) or {}).get(self.diff, [])}
        seen = rec.seen_abilities(self.boss, self.diff)
        unseen = max(0, len(texts) - len([n for n in seen if n in texts]))
        self.renderer.draw_text(screen, "Abilities", (x, y), color=GOLD)
        y += 28
        if not rec.has_fought(self.boss, self.diff):
            y = self._wrap(screen, f"Not yet fought on {self.diff.capitalize() if d.get('kind') == 'raid' else self.diff}.", x + 14, y, w - 14, color=DIM)
        for name in [n for n in texts if n in seen]:
            self.renderer.draw_text(screen, name, (x + 14, y), color=COLOR_WHITE)
            y += 23
            y = self._wrap(screen, texts[name], x + 28, y, w - 28, color=GREY, size="small", gap=19) + 6
        if unseen and rec.has_fought(self.boss, self.diff):
            self.renderer.draw_text(screen, f"??? ({unseen} not yet seen)", (x + 14, y), color=DIM)
            y += 28
        y += 10
        # drops
        owner = atlas.hoard_of(self.boss)
        self.renderer.draw_text(screen, "Drops", (x, y), color=GOLD)
        y += 28
        if owner:
            return self._wrap(screen, f"Shares {owner}'s hoard: see {owner}.", x + 14, y, w - 14, color=GREY)
        info = atlas.drop_info(self.boss, self.diff)
        got = set(rec.seen_drops(self.boss, self.diff))
        self.renderer.draw_text(screen, f"{len(got & set(info))} of {len(info)} found", (x + 120, y - 28),
                                color=GREY)
        col_w = (w - 14) // 2
        for i, (name, rar) in enumerate(info.items()):
            cx, cy = x + 14 + (i % 2) * col_w, y + (i // 2) * 30
            if name in got:
                shown = self.renderer.truncate(name, col_w - 12)
                self.renderer.draw_text(screen, shown, (cx, cy), color=RARITY.get(rar, COLOR_WHITE))
                fw = self.renderer._get_font("normal").size(shown)[0]
                self.drop_rects.append((pygame.Rect(cx, cy, fw, 24), name))
            else:
                self.renderer.draw_text(screen, "?", (cx, cy), color=DIM)
        return y + ((len(info) + 1) // 2) * 30 + 10
