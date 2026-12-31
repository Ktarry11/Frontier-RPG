"""Enchanting: read enchantment scrolls onto gear, and disenchant gear into materials.

world/enchanting.py has the rules. Opened from the inventory's Enchant button. Two tabs:

  Enchant     pick a piece of gear (from your bags or anything the party is wearing), then click
              one of your enchantment scrolls that fits it. Gear that already carries an
              enchantment asks once before the old one is replaced.
  Disenchant  pick a green, blue or purple item from your bags; the panel says what it can break
              into and the skill it needs. The Disenchant button destroys it for the materials.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.scrollbar import ScrollBar, GUTTER
from ui import kit
from ui import backdrops as _bd

LIST_X, LIST_Y, LIST_W, ROW_H = 34, 100, 430, 56
SCROLL_ROW = 46
PANEL_X = LIST_X + LIST_W + 30
PANEL_W = SCREEN_WIDTH - PANEL_X - 34
GREEN = (30, 255, 0)


class EnchantScreen(BaseScreen):
    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.mode = "enchant"
        self.return_state = GameState.INVENTORY
        self.close_button = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 50)
        self.tab_rects = {"enchant": pygame.Rect(PANEL_X, 20, 130, 36),
                          "disenchant": pygame.Rect(PANEL_X + 140, 20, 150, 36)}
        self.action_button = pygame.Rect(PANEL_X, 0, 200, 40)
        self.selected_item = None
        self.armed_scroll = None
        self.message, self.message_ok = "", True
        self.item_rects, self.scroll_rects = [], []
        self.scroll = 0
        self.scroll_list_offset = 0
        self.gear_bar, self.scrolls_bar = ScrollBar(), ScrollBar()
        # THE SCROLL LIST IS FILTERED (Kyle, 3 Dec 2026: "this needs better UI" over a 176-row list). With a piece
        # picked it shows only what fits it; with nothing picked, one slot's group at a time from the pills.
        self.show_all = False
        self.group_filter = None
        self.filter_rects = []
        self._icons = {}

    def start(self, mode="enchant", return_state=None):
        self.mode = mode
        self.return_state = return_state or GameState.INVENTORY
        self.selected_item = self.armed_scroll = None
        self.message = ""
        self.scroll = self.scroll_list_offset = 0
        self.show_all = False
        self.group_filter = None

    # ------------------------------------------------------------ data
    def _gear(self):
        """[(owner, item, where)] for every enchantable item in reach (enchant tab), or every
        disenchantable item in the bags (disenchant tab)."""
        from world import enchanting as E
        sm = self.state_manager
        player = sm.player
        out = []
        if self.mode == "disenchant":
            for it in getattr(player, "inventory", []):
                if getattr(it, "rarity", "") in E.DISENCHANTABLE and (getattr(it, "weapon_type", None) or getattr(it, "slot", None)) \
                        and not getattr(it, "recipe_id", None) and getattr(it, "armor_type", None) != "bag":
                    out.append((player, it, "in your bags"))
            return out
        for it in getattr(player, "inventory", []):
            if E.groups_for(it):
                out.append((player, it, "in your bags"))
        party = sm.get_party()
        members = list(getattr(party, "members", []) or [player]) + list(getattr(party, "bench", []) or [])
        for m in members:
            for it in m.equipment.get_all_equipped():
                if E.groups_for(it):
                    out.append((m, it, f"worn by {m.name}" if m is not player else "worn"))
        return out

    def _scrolls(self):
        """[(scroll id, count, enchant)] in the player's bags, the ones that fit the selected item
        first."""
        from world import enchanting as E
        p = self.state_manager.player
        seen = {}
        for m in p.materials:
            if E.is_scroll(m.material_id):
                seen[m.material_id] = seen.get(m.material_id, 0) + m.quantity
        rows = [(sid, n, E.enchant(sid)) for sid, n in seen.items()]
        item = self.selected_item
        if item is not None and not self.show_all:
            rows = [r for r in rows if E.fits(item, r[0])]
        elif item is None and self.group_filter:
            rows = [r for r in rows if r[2]["group"] == self.group_filter]
        return sorted(rows, key=lambda r: (not (item is not None and E.fits(item, r[0])), r[2]["group"],
                                           -r[2]["level"], r[2]["name"]))

    def _owner_of(self, item):
        for owner, it, _w in self._gear():
            if it is item:
                return owner
        return self.state_manager.player

    # ------------------------------------------------------------ input
    def handle_event(self, event):
        for bar, attr in ((self.gear_bar, "scroll"), (self.scrolls_bar, "scroll_list_offset")):
            new = bar.handle_event(event, getattr(self, attr))
            if new is not None:
                setattr(self, attr, new)
                return
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.state_manager.transition_to(self.return_state)
            return
        if event.type == pygame.MOUSEWHEEL:
            mx, _my = pygame.mouse.get_pos()
            if mx >= PANEL_X:
                self.scroll_list_offset = max(0, self.scroll_list_offset - event.y)
            else:
                self.scroll = max(0, self.scroll - event.y)
            return
        if event.type != pygame.MOUSEBUTTONDOWN or getattr(event, "button", 1) != 1:
            return
        pos = event.pos
        if self.close_button.collidepoint(pos):
            self.state_manager.transition_to(self.return_state)
            return
        for mode, rect in self.tab_rects.items():
            if rect.collidepoint(pos) and mode != self.mode:
                self.start(mode, self.return_state)
                return
        for item, rect in self.item_rects:
            if rect.collidepoint(pos):
                self.selected_item = item
                self.armed_scroll = None
                self.scroll_list_offset = 0
                self.message = ""
                return
        for key, rect in self.filter_rects:
            if rect.collidepoint(pos):
                if key == "__all__":
                    self.show_all = not self.show_all
                else:
                    self.group_filter = None if self.group_filter == key else key
                self.scroll_list_offset = 0
                return
        if self.mode == "enchant":
            for sid, rect in self.scroll_rects:
                if rect.collidepoint(pos):
                    self._scroll_clicked(sid)
                    return
        elif self.selected_item is not None and self.action_button.collidepoint(pos):
            self._disenchant()

    def _scroll_clicked(self, sid):
        from world import enchanting as E
        item = self.selected_item
        if item is None:
            self._say(False, "Pick a piece of gear first.")
            return
        if not E.fits(item, sid):
            e = E.enchant(sid)
            self._say(False, f"{e['name']} doesn't go on {item.name}.")
            return
        if getattr(item, "enchant_id", None) and self.armed_scroll != sid:
            self.armed_scroll = sid
            self._say(False, f"{item.name} is already enchanted ({E.label(item.enchant_id)}). "
                             f"Click the scroll again to replace it.")
            return
        self.armed_scroll = None
        ok, msg = E.apply(self.state_manager.player, item, sid)
        if ok:
            E.refresh(self._owner_of(item))
        self._say(ok, msg)

    def _disenchant(self):
        from world import enchanting as E
        ok, msg, _got = E.disenchant(self._breaker(self.selected_item), self.selected_item)
        if ok:
            self.selected_item = None
        self._say(ok, msg)

    def _say(self, ok, msg):
        self.message, self.message_ok = msg, ok

    # ------------------------------------------------------------ drawing
    def render(self, screen):
        from world import enchanting as E
        _bd.fill(screen, "craft_arcane", (12, 12, 18))
        kit.panel(screen, pygame.Rect(2, 2, SCREEN_WIDTH - 4, SCREEN_HEIGHT - 4), "case", 0.36, shadow=False, clasp=False, sheer=64)
        kit.heading(self.renderer, screen, "Enchanting", (34, 18))
        for mode, rect in self.tab_rects.items():
            self._pill(screen, rect, mode.capitalize(), mode == self.mode)
        hint = ("Pick a piece of gear, then click an enchantment scroll that fits it." if self.mode == "enchant"
                else "Pick a green, blue or purple item from your bags. Disenchanting destroys it.")
        self.renderer.draw_text(screen, hint, (34, 66), color=(170, 170, 180))
        self.renderer.draw_button(screen, self.close_button, "Close")

        gear = self._gear()
        if self.selected_item is not None and not any(it is self.selected_item for _o, it, _w in gear):
            self.selected_item = None
        self.item_rects = []
        y = LIST_Y
        visible = (SCREEN_HEIGHT - 60 - LIST_Y) // ROW_H
        self.scroll = max(0, min(self.scroll, max(0, len(gear) - visible)))
        self.gear_bar.draw(screen, ScrollBar.track_for(pygame.Rect(LIST_X, LIST_Y, LIST_W, visible * ROW_H - 4)),
                           self.scroll, max(0, len(gear) - visible), visible)
        if not gear:
            msg = ("Nothing in reach takes an enchantment." if self.mode == "enchant"
                   else "Nothing in your bags can be disenchanted.")
            self.renderer.draw_text(screen, msg, (LIST_X, y), color=(200, 160, 120))
        for owner, it, where in gear[self.scroll:self.scroll + visible]:
            rect = pygame.Rect(LIST_X, y, LIST_W - GUTTER, ROW_H - 6)
            chosen = it is self.selected_item
            hover = rect.collidepoint(pygame.mouse.get_pos())
            self._soft(screen, rect, (52, 46, 62) if chosen else ((40, 40, 50) if hover else (18, 18, 24)),
                       alpha=225 if chosen else 180, border=it.get_rarity_color() if chosen else None)
            pygame.draw.rect(screen, it.get_rarity_color(), (rect.x + 4, rect.y + 8, 3, rect.h - 16), border_radius=2)
            self._tile(screen, rect.x + 12, rect.y + 3, self._item_icon(it, 38), 44)
            tx = rect.x + 64
            self.renderer.draw_text(screen, self._fit(it.name, rect.right - tx - 8), (tx, rect.y + 4),
                                    color=it.get_rarity_color())
            if self.mode == "enchant":
                ench = E.label(getattr(it, "enchant_id", None))
                sub = f"{where}, " + (f"enchanted: {ench}" if ench else "not enchanted")
            else:
                sub = f"level {E.item_level(it)}, needs Enchanting {E.skill_needed(it)}"
            self.renderer.draw_text(screen, self._fit(sub, rect.right - tx - 8, 13), (tx, rect.y + 27),
                                    font_size=13, color=(160, 160, 170))
            self.item_rects.append((it, rect))
            y += ROW_H
        if len(gear) > visible:
            self.renderer.draw_text(screen, f"{self.scroll + 1}-{min(len(gear), self.scroll + visible)} of {len(gear)}, scroll for more",
                                    (LIST_X, SCREEN_HEIGHT - 58), font_size=13, color=(150, 150, 150))

        if self.mode == "enchant":
            self._render_enchant_panel(screen)
        else:
            self._render_disenchant_panel(screen)

        if self.message:
            for i, line in enumerate(self.renderer.wrap_text(self.message, SCREEN_WIDTH - 40)[:2]):
                self.renderer.draw_text(screen, line, (20, SCREEN_HEIGHT - 36 + i * 18 - (18 if len(self.message) > 140 else 0)),
                                        color=(140, 220, 160) if self.message_ok else (240, 180, 120))

    # ------------------------------------------------------------ the softer look (as the crafting window's)
    @staticmethod
    def _soft(screen, rect, fill, alpha=190, border=None, radius=10):
        surf = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(surf, (*fill[:3], alpha), surf.get_rect(), border_radius=radius)
        if border is not None:
            pygame.draw.rect(surf, (*border[:3], 255), surf.get_rect(), width=1, border_radius=radius)
        screen.blit(surf, rect.topleft)

    def _pill(self, screen, rect, text, on, colour=None):
        kit.leather(self.renderer, screen, rect, text, on, size=13)

    def _item_icon(self, item, size=40):
        helper = getattr(self.state_manager, "icon_ui_helper", None)
        if helper is None or not getattr(item, "icon_id", None):
            return None
        key = ("g", item.icon_id, item.rarity, size)
        if key not in self._icons:
            try:
                self._icons[key] = helper.get_item_icon_surface(
                    {"name": item.name, "icon_id": item.icon_id, "rarity": item.rarity}, size=size)
            except Exception:                           # noqa: BLE001
                self._icons[key] = None
        return self._icons[key]

    def _scroll_icon(self, sid, size=34):
        key = ("s", sid, size)
        if key not in self._icons:
            icon = None
            try:
                from world.gathering_manager import get_gathering_node_manager, MATERIAL_TYPE_FOLDERS
                from ui.sprite_loader import get_icon_sprite
                m = get_gathering_node_manager().get_material_def(sid) or {}
                if m.get("icon_id"):
                    folder = MATERIAL_TYPE_FOLDERS.get(m["material_type"], m["material_type"])
                    icon = get_icon_sprite(f"assets/gathering_nodes/{folder}/{m['icon_id']}.png", size)
            except Exception:                           # noqa: BLE001
                icon = None
            self._icons[key] = icon
        return self._icons[key]

    def _tile(self, screen, x, y, icon, size=44):
        tile = pygame.Rect(x, y, size, size)
        self._soft(screen, tile, (8, 8, 12), alpha=150, radius=8)
        if icon is not None:
            screen.blit(icon, icon.get_rect(center=tile.center))
        return tile

    def _fit(self, text, width, font_size=None):
        """Cut a line to the width, so nothing runs out of its box."""
        return self.renderer.truncate(text, width, font_size=font_size)

    def _render_enchant_panel(self, screen):
        from world import enchanting as E
        py = LIST_Y
        item = self.selected_item
        # ---- the picked piece, as a card
        card = pygame.Rect(PANEL_X, py, PANEL_W, 92 if item is not None else 56)
        self._soft(screen, card, (16, 16, 24), alpha=200, border=(70, 64, 50))
        if item is not None:
            self._tile(screen, card.x + 12, card.y + 12, self._item_icon(item, 56), 64)
            tx = card.x + 90
            self.renderer.draw_text(screen, self._fit(item.name, card.right - tx - 12), (tx, card.y + 10),
                                    color=item.get_rarity_color())
            groups = ", ".join(sorted(E.group_label(g) for g in E.groups_for(item)))
            self.renderer.draw_text(screen, f"Takes {groups} enchantments", (tx, card.y + 36), font_size=14,
                                    color=(170, 170, 180))
            now = "; ".join(E.tooltip_lines(item)) if getattr(item, "enchant_id", None) else "Not enchanted yet"
            self.renderer.draw_text(screen, self._fit(now, card.right - tx - 12, 14), (tx, card.y + 60),
                                    font_size=14, color=GREEN if getattr(item, "enchant_id", None) else (150, 150, 150))
        else:
            self.renderer.draw_text(screen, "Pick a piece of gear on the left to see the scrolls that fit it.",
                                    (card.x + 16, card.y + 18), color=(180, 180, 190))
        py = card.bottom + 14

        # ---- filters: "fits / all" with a piece picked, the slot groups without one
        self.filter_rects = []
        every = self._all_scroll_groups()
        font = self.renderer._get_font("small")
        sx = PANEL_X
        if item is not None:
            pills = [("__all__", "Showing all scrolls" if self.show_all else "Showing what fits", self.show_all)]
        else:
            pills = [(g, E.group_label(g), self.group_filter == g) for g in every]
        for key, text, on in pills:
            w = font.size(text)[0] + 22
            if sx + w > PANEL_X + PANEL_W:
                sx, py = PANEL_X, py + 30
            rect = pygame.Rect(sx, py, w, 26)
            self._pill(screen, rect, text, on)
            self.filter_rects.append((key, rect))
            sx += w + 6
        py += 38

        scrolls = self._scrolls()
        self.scroll_rects = []
        if not scrolls:
            msg = ("You don't have any scrolls that fit this. An enchanter makes them from formulas."
                   if item is not None else "You don't have any. An enchanter makes them from formulas.")
            self.renderer.draw_text(screen, msg, (PANEL_X, py), color=(160, 160, 170))
            return
        visible = max(1, (SCREEN_HEIGHT - 70 - py) // SCROLL_ROW)
        self.scroll_list_offset = max(0, min(self.scroll_list_offset, max(0, len(scrolls) - visible)))
        self.scrolls_bar.draw(screen, ScrollBar.track_for(pygame.Rect(PANEL_X, py, PANEL_W, visible * SCROLL_ROW - 6)),
                              self.scroll_list_offset, max(0, len(scrolls) - visible), visible)
        mouse = pygame.mouse.get_pos()
        name_w = int(PANEL_W * 0.46)
        for sid, n, e in scrolls[self.scroll_list_offset:self.scroll_list_offset + visible]:
            rect = pygame.Rect(PANEL_X, py, PANEL_W - GUTTER, SCROLL_ROW - 6)
            fits = item is not None and E.fits(item, sid)
            armed = sid == self.armed_scroll
            hover = rect.collidepoint(mouse)
            self._soft(screen, rect, (54, 44, 30) if armed else ((40, 40, 50) if hover else (18, 18, 24)),
                       alpha=215 if (hover or armed) else 175,
                       border=(110, 190, 130) if (hover and fits) else ((230, 190, 110) if armed else None))
            pygame.draw.rect(screen, (140, 220, 160) if fits else (70, 70, 80),
                             (rect.x + 4, rect.y + 8, 3, rect.h - 16), border_radius=2)
            self._tile(screen, rect.x + 12, rect.y + 2, self._scroll_icon(sid, 30), 36)
            tx = rect.x + 58
            name = e["name"].split(": ", 1)[-1] if item is not None and not self.show_all else e["name"]
            self.renderer.draw_text(screen, self._fit(name, name_w - 58), (tx, rect.y + 10),
                                    color=COLOR_WHITE if fits or item is None else (130, 130, 135))
            what = E.what(e, self.state_manager.player)
            self.renderer.draw_text(screen, self._fit(what, rect.right - (PANEL_X + name_w) - 70, 14),
                                    (PANEL_X + name_w, rect.y + 12), font_size=14,
                                    color=(140, 220, 160) if (fits or item is None) else (110, 130, 115))
            count = f"x{n}"
            cw = font.size(count)[0] + 18
            self._pill(screen, pygame.Rect(rect.right - cw - 10, rect.centery - 11, cw, 22), count, False,
                       colour=(200, 190, 160))
            self.scroll_rects.append((sid, rect))
            py += SCROLL_ROW
        if len(scrolls) > visible:
            self.renderer.draw_text(screen, f"{len(scrolls)} scrolls here, scroll for more", (PANEL_X, py),
                                    font_size=13, color=(150, 150, 150))
        # hover a scroll for its whole text (Kyle, 14 Nov: descriptions that run off)
        for sid, rect in self.scroll_rects:
            if rect.collidepoint(mouse):
                e = E.enchant(sid)
                from ui.hover_text import draw_hover
                lines = [f"Goes on: {E.group_label(e['group'])}" + (" (any weapon)" if e["group"] == "weapon" else ""),
                         E.what(e, self.state_manager.player)]
                draw_hover(screen, self.renderer, e["name"], lines, mouse)
                break

    def _all_scroll_groups(self):
        """The slot groups of the scrolls in the bags, in the order the enchant data lists them."""
        from world import enchanting as E
        have = set()
        for m in self.state_manager.player.materials:
            if E.is_scroll(m.material_id):
                have.add((E.enchant(m.material_id) or {}).get("group"))
        order = list(E.data()["groups"])
        return [g for g in order if g in have] + sorted(g for g in have if g and g not in order)

    def _breaker(self, item):
        """Who breaks it down: you if you can, or whoever with you is best at it (world/party_trades.py)."""
        from world import enchanting as E
        from world.party_trades import doing
        return doing(self.state_manager.player, self.state_manager.get_party(), "enchanting", E.skill_needed(item))

    def _render_disenchant_panel(self, screen):
        from world import enchanting as E
        item = self.selected_item
        py = LIST_Y
        if item is None:
            from world.party_trades import people
            for m in people(self.state_manager.player, self.state_manager.get_party(), bench=False):
                if m is self.state_manager.player or m.knows_profession("enchanting"):
                    whose = "Your" if m is self.state_manager.player else f"{str(m.name).split()[0]}'s"
                    self.renderer.draw_text(screen, f"{whose} Enchanting skill: {m.profession_skills.get('enchanting', 0)}", (PANEL_X, py), color=COLOR_WHITE)
                    py += 26
            return
        self.renderer.draw_text(screen, self._fit(item.name, PANEL_W), (PANEL_X, py), color=item.get_rarity_color())
        py += 30
        self.renderer.draw_text(screen, "Can break into:", (PANEL_X, py), color=COLOR_GOLD)
        py += 26
        for w in self.renderer.wrap_text(E.outcome_text(item), PANEL_W):
            self.renderer.draw_text(screen, w, (PANEL_X, py), color=COLOR_WHITE)
            py += 22
        py += 10
        ok, why = E.can_disenchant(self._breaker(item), item)
        if not ok:
            for w in self.renderer.wrap_text(why, PANEL_W):
                self.renderer.draw_text(screen, w, (PANEL_X, py), color=(240, 160, 120))
                py += 22
            py += 6
        self.action_button.topleft = (PANEL_X, py)
        self._soft(screen, self.action_button, (60, 40, 76) if ok else (28, 28, 32), alpha=230,
                   border=(180, 120, 230) if ok else (70, 70, 80), radius=self.action_button.h // 2)
        self.renderer.draw_text(screen, "Disenchant", (self.action_button.x + 52, self.action_button.y + 11),
                                color=(220, 190, 250) if ok else (110, 110, 115))
