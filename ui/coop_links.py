"""Chat links on screen (coop/links.py): the picker you link things from, and the cards a link opens.

LinkPicker opens from the Link button beside the chat line. Three tabs: Gear (what you wear, then your bags),
Recipes (every recipe you know, with a search box) and Professions (each trade you can craft in). Click one and its
"[name]" goes into the line you're typing.

LinkCard is what a clicked link opens: gear shows the same card as the bags; a recipe shows what it makes, what that
does and the materials; a profession opens the sender's whole recipe list, searchable, with each recipe's card on
hover and a mark on the ones you know too.
"""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from coop import links as L
from ui import frontier_kit as K
from ui import theme
from ui.market_widgets import TextBox, draw_icon, draw_tooltip, good_lines

ROW = 30


def _crafts(character):
    """The professions a character can link: the ones they know any recipe in, skill first."""
    from world.recipe_manager import get_recipe_info
    count = {}
    for rid in getattr(character, "known_recipes", None) or ():
        prof = get_recipe_info(rid)[0]
        if prof:
            count[prof] = count.get(prof, 0) + 1
    skills = character.profession_skills or {}
    return sorted(count.items(), key=lambda pc: (-skills.get(pc[0], 0), pc[0]))


def _prof_of(recipe_id):
    from world.recipe_manager import get_recipe_info
    return L.prof_label(get_recipe_info(recipe_id)[0] or "")


class _RecipeList:
    """A searchable, scrolling list of recipe ids (the picker's Recipes tab and a profession card)."""

    def __init__(self, ids, rows):
        self.ids = list(ids)
        self.rows = rows
        self.search = TextBox((0, 0, 260, 30), max_len=40, placeholder="Search")
        self.scroll = 0
        self.rects = []            # (rect, recipe id), this frame
        self._names = {rid: L.recipe_name(rid) for rid in self.ids}
        self.ids.sort(key=lambda r: self._names[r].lower())

    def shown(self):
        q = self.search.text.strip().lower()
        return [r for r in self.ids if q in self._names[r].lower()] if q else self.ids

    def handle(self, event):
        if self.search.handle(event):
            self.scroll = 0
            return True
        if event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, min(max(0, len(self.shown()) - self.rows), self.scroll - event.y * 3))
            return True
        return False

    def hit(self, pos):
        return next((rid for rect, rid in self.rects if rect.collidepoint(pos)), None)

    def draw(self, renderer, screen, area, mark=None, right=None):
        """mark(rid) -> (text, colour) or None, drawn at the row's right; right(rid) -> dim text before it."""
        from ui.market_widgets import RARITY_COLOUR
        self.rows = max(4, (area.height - 40) // ROW)
        self.scroll = min(self.scroll, max(0, len(self.shown()) - self.rows))
        self.search.rect = pygame.Rect(area.x, area.y, min(280, area.width), 30)
        self.search.draw(renderer, screen)
        shown = self.shown()
        renderer.draw_text(screen, f"{len(shown)} recipe{'s' if len(shown) != 1 else ''}",
                           (area.right - 4 - renderer._get_font("small").size(f"{len(shown)} recipes")[0],
                            area.y + 7), size="small", color=theme.TEXT_DIM)
        self.rects = []
        y = area.y + 40
        hover = None
        mouse = pygame.mouse.get_pos()
        for rid in shown[self.scroll:self.scroll + self.rows]:
            row = pygame.Rect(area.x, y, area.width, ROW - 2)
            on = row.collidepoint(mouse)
            K.card(renderer, screen, row, selected=on)
            col = RARITY_COLOUR.get(L.recipe_rarity(rid), theme.TEXT)
            renderer.draw_text(screen, self._names[rid], (row.x + 10, row.y + 5), size="small", color=col)
            rx = row.right - 10
            if mark:
                m = mark(rid)
                if m:
                    w = renderer._get_font("small").size(m[0])[0]
                    rx -= w
                    renderer.draw_text(screen, m[0], (rx, row.y + 5), size="small", color=m[1])
                    rx -= 14
            if right:
                t = right(rid)
                if t:
                    w = renderer._get_font("small").size(t)[0]
                    renderer.draw_text(screen, t, (rx - w, row.y + 5), size="small", color=theme.TEXT_DIM)
            self.rects.append((row, rid))
            if on:
                hover = rid
            y += ROW
        if len(shown) > self.rows:
            bar = pygame.Rect(area.right + 4, area.y + 40, 4, self.rows * ROW - 2)
            pygame.draw.rect(screen, (20, 22, 34), bar, border_radius=2)
            h = max(16, bar.height * self.rows // len(shown))
            top = bar.y + (bar.height - h) * self.scroll // max(1, len(shown) - self.rows)
            pygame.draw.rect(screen, K.GOLD_DIM, (bar.x, top, bar.width, h), border_radius=2)
        return hover


class LinkPicker:
    W, H = 760, 500

    def __init__(self, player, centre):
        self.player = player
        self.rect = pygame.Rect(0, 0, self.W, self.H)
        self.rect.center = centre
        self.rect.clamp_ip(pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        self.tab = "gear"
        self.hits = []             # (rect, action, arg)
        self.recipes = _RecipeList(getattr(player, "known_recipes", None) or (), 10)
        self._hover = None
        self.close_btn = K.KitButton((self.rect.right - 146, self.rect.bottom - 58, 120, 40), "Close")

    def _gear(self):
        from entities.equipment import EQUIPMENT_SLOTS
        worn = [self.player.equipment.get_equipped(s) for s in EQUIPMENT_SLOTS]
        seen = set()
        worn = [o for o in worn if o is not None and not (id(o) in seen or seen.add(id(o)))]
        return worn, list(getattr(self.player, "inventory", None) or [])

    def handle_event(self, event):
        """("pick", link), "close", True (taken) or False."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.tab == "recipes" and self.recipes.search.focus:
                self.recipes.search.focus = False
                return True
            return "close"
        if self.tab == "recipes" and self.recipes.handle(event):
            return True
        if self.close_btn.clicked(event):
            return "close"
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            if not self.rect.collidepoint(event.pos):
                return "close"
            for rect, action, arg in self.hits:
                if rect.collidepoint(event.pos):
                    if action == "tab":
                        self.tab = arg
                        return True
                    if action == "gear":
                        return ("pick", L.gear_link(arg))
                    if action == "prof":
                        return ("pick", L.prof_link(self.player, arg))
            if self.tab == "recipes":
                rid = self.recipes.hit(event.pos)
                if rid:
                    link = L.recipe_link(rid)
                    return ("pick", link) if link else True
        return event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP, pygame.KEYDOWN, pygame.TEXTINPUT,
                              pygame.MOUSEWHEEL)

    def render(self, screen, renderer, icons):
        r = renderer
        self.hits = []
        self._hover = None
        K.scrim(screen, 110)
        body = K.window(r, screen, self.rect, "Link in chat")
        for key, rect in K.tabs(r, screen, [("gear", "Gear"), ("recipes", "Recipes"), ("prof", "Professions")],
                                self.tab, body.x + 8, body.y):
            self.hits.append((rect, "tab", key))
        pygame.draw.line(screen, K.GOLD_DIM, (body.x, body.y + 34), (body.right, body.y + 34), 1)
        r.draw_text(screen, "Click one to add it to your chat line.", (body.right - 4 - r._get_font("small").size(
            "Click one to add it to your chat line.")[0], body.y + 8), size="small", color=theme.TEXT_DIM)
        area = pygame.Rect(body.x, body.y + 46, body.width, self.close_btn.rect.y - body.y - 54)
        if self.tab == "gear":
            self._render_gear(screen, r, icons, area)
        elif self.tab == "recipes":
            rid = self.recipes.draw(r, screen, area, right=_prof_of)
            if rid:
                self._hover = L.recipe_card(rid, self.player)
        else:
            self._render_profs(screen, r, area)
        self.close_btn.draw(r, screen)
        if self._hover:
            draw_tooltip(r, screen, self._hover, pygame.mouse.get_pos())

    def _render_gear(self, screen, r, icons, area):
        from world.market import goods as G
        worn, bags = self._gear()
        mouse = pygame.mouse.get_pos()
        y = area.y
        for title, objs, per in (("What you're wearing", worn, 13), ("Your bags", bags, 13)):
            r.draw_text(screen, title, (area.x, y), size="small", color=theme.TEXT_HEADING)
            y += 22
            if not objs:
                r.draw_text(screen, "There's nothing here yet.", (area.x + 4, y), size="small", color=theme.TEXT_DIM)
                y += 30
                continue
            for i, obj in enumerate(objs[:per * 3]):
                rect = pygame.Rect(area.x + (i % per) * 52, y + (i // per) * 52, 46, 46)
                K.slot(screen, rect, lit=rect.collidepoint(mouse))
                try:
                    good = G.pack(obj)
                    draw_icon(screen, icons, obj, rect, L.rarity({"k": "gear", "good": good}))
                except Exception:                            # noqa: BLE001
                    continue
                self.hits.append((rect, "gear", obj))
                if rect.collidepoint(mouse):
                    self._hover = good_lines(good, self.player)
            y += ((min(len(objs), per * 3) - 1) // per + 1) * 52 + 12

    def _render_profs(self, screen, r, area):
        crafts = _crafts(self.player)
        if not crafts:
            r.draw_text(screen, "You don't know any recipes yet.", (area.x + 4, area.y + 4), size="small",
                        color=theme.TEXT_DIM)
            return
        mouse = pygame.mouse.get_pos()
        y = area.y
        skills = self.player.profession_skills or {}
        for prof, n in crafts:
            row = pygame.Rect(area.x, y, area.width, 44)
            on = row.collidepoint(mouse)
            K.card(r, screen, row, selected=on)
            r.draw_text(screen, L.prof_label(prof), (row.x + 12, row.y + 4), color=(255, 214, 120))
            r.draw_text(screen, f"Skill {skills.get(prof, 0)}  ·  {n} recipe{'s' if n != 1 else ''} known",
                        (row.x + 12, row.y + 24), size="small", color=theme.TEXT_DIM)
            self.hits.append((row, "prof", prof))
            y += 50


class LinkCard:
    """The card a clicked link opens. Any click outside, or Esc, closes it."""

    def __init__(self, link, who, viewer, pos, sm=None):
        self.link, self.who, self.viewer = link, who, viewer
        self.pos = pos
        # A profession opens on the game's own Professions screen, look only (ui/coop_view.py); the list below is
        # only for when there's no game to borrow the screen from.
        self.view = None
        if link["k"] == "prof" and sm is not None:
            try:
                from ui.coop_view import TradeView
                self.view = TradeView(sm, link, who)
            except Exception:                                # noqa: BLE001
                self.view = None
        self.list = _RecipeList(link.get("recipes") or (), 10) if link["k"] == "prof" and self.view is None else None
        self._hover = None
        self.rect = None
        if self.list is not None:
            self.rect = pygame.Rect(0, 0, 600, 520)
            self.rect.center = (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2)
            self.close_btn = K.KitButton((self.rect.right - 146, self.rect.bottom - 58, 120, 40), "Close")

    def handle_event(self, event):
        """"close", True (taken) or False."""
        if self.view is not None:
            self.view.handle_event(event)
            return "close" if self.view.closed else True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.list is not None and self.list.search.focus:
                self.list.search.focus = False
                return True
            return "close"
        if self.list is not None:
            if self.list.handle(event):
                return True
            if self.close_btn.clicked(event):
                return "close"
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect is None or not self.rect.collidepoint(event.pos):
                return "close"
            return True
        return event.type in (pygame.MOUSEBUTTONUP, pygame.KEYDOWN, pygame.TEXTINPUT, pygame.MOUSEWHEEL)

    def render(self, screen, renderer):
        r = renderer
        if self.view is not None:
            self.view.render(screen)
            return
        if self.list is None:
            self._render_small(screen, r)
            return
        self._hover = None
        K.scrim(screen, 110)
        n = len(self.list.ids)
        body = K.window(r, screen, self.rect, f"{self.who}'s {self.link['label']}",
                        subtitle=f"Skill {self.link.get('skill', 0)}  ·  {n} recipe{'s' if n != 1 else ''} known")
        area = pygame.Rect(body.x, body.y + 4, body.width - 10, self.close_btn.rect.y - body.y - 10)
        knows = getattr(self.viewer, "knows_recipe", None)
        rid = self.list.draw(r, screen, area,
                             mark=lambda x: ("You know it", (140, 220, 160)) if knows and knows(x) else None)
        if rid:
            self._hover = L.recipe_card(rid, self.viewer, self.who)
        r.draw_text(screen, "Hover over a recipe to see what it makes and what it needs.",
                    (self.rect.x + 26, self.close_btn.rect.y + 12), size="small", color=theme.TEXT_DIM)
        self.close_btn.draw(r, screen)
        if self._hover:
            draw_tooltip(r, screen, self._hover, pygame.mouse.get_pos())

    def _render_small(self, screen, r):
        lines = L.card_lines(self.link, self.viewer, self.who)
        font = r._get_font("small")
        wrapped = []
        for text, col in lines:
            for piece in (r.wrap_text(text, 300, size="small") if text else [""]):
                wrapped.append((piece, col))
        tf = K.title_font(r, 17)
        widest = max([font.size(t)[0] for t, _c in wrapped[1:]] + [tf.size(wrapped[0][0])[0] if wrapped else 0])
        w = max(220, min(380, widest + 36))
        h = 22 + len(wrapped) * (font.get_height() + 2) + 34
        rect = pygame.Rect(0, 0, w, h)
        rect.bottomleft = (self.pos[0], self.pos[1] - 10)
        rect.clamp_ip(pygame.Rect(8, 8, SCREEN_WIDTH - 16, SCREEN_HEIGHT - 16))
        self.rect = rect
        K.toast_box(r, screen, rect)
        K.frame(screen, rect)
        y = rect.y + 14
        for i, (text, col) in enumerate(wrapped):
            if i == 0:
                r.draw_text_shadow(screen, text, (rect.x + 16, y), K.title_font(r, 17), color=col)
                y += 6
            else:
                r.draw_text(screen, text, (rect.x + 16, y), size="small", color=col)
            y += font.get_height() + 2
        r.draw_text(screen, f"Linked by {self.who}", (rect.x + 16, rect.bottom - 24), size="small",
                    color=K.FRIEND if self.who != "You" else theme.TEXT_DIM)
