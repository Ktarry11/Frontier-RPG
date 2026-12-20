"""A friend's view of a group fight that's running in someone else's game (coop/fight.py).

Laid out like the combat screen: the enemies across the top (name and level, health, row, effects, and the creature
itself), the fight's log in the middle, the party along the bottom with each character's owner, and your hotbar
underneath. When one of your characters is up, its bar lights up with what's ready in the fight (the fight host's
word on costs and cooldowns); click an ability, then a target where there's a choice, exactly as in a solo fight.
When it's over, the result: what your own game paid you for it.
"""
import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from ui import frontier_kit as K
from ui import theme

GOLD = (255, 214, 120)
RED = (230, 90, 80)
ROW_COLOURS = {"front": (235, 170, 100), "back": (150, 185, 235)}
FX_COLOURS = {"dot": (210, 90, 90), "hot": (90, 200, 120), "buff": (110, 170, 235), "debuff": (200, 150, 60)}


class FightView:
    SLOT = 56

    def __init__(self, sm, fights=None):
        self.sm = sm
        self.fights = fights          # default: this game's (coop/fight.get_fights)
        self.card_rects = []          # (rect, combatant number)
        self.slot_rects = []          # (rect, ability id, ready)
        self.hover_ability = None
        self.attack_btn = K.KitButton((0, 0, 120, 40), "Attack")
        self.pass_btn = K.KitButton((0, 0, 120, 40), "Pass")
        self.main_btn = K.KitButton((0, 0, 150, 42), "Main hand", gold=True)
        self.off_btn = K.KitButton((0, 0, 150, 42), "Off hand", gold=True)
        self.done_btn = K.KitButton((0, 0, 160, 44), "Continue", gold=True)
        self._bg = None
        self._bg_zone = None
        self.sent = False             # we've chosen; waiting for the fight host to do it

    # ------------------------------------------------------------------ helpers
    def _fights(self):
        if self.fights is not None:
            return self.fights
        from coop.fight import get_fights
        return get_fights()

    def _guest(self):
        return self._fights().guest

    def _who(self):
        g = self._guest()
        return (g.snap or {}).get("who") or [] if g else []

    def _my_actor(self):
        """Our local Character whose turn it is, or None."""
        g = self._guest()
        if g is None or g.turn is None:
            return None
        n = g.turn.get("n")
        entry = next((w for w in self._who() if w["n"] == n), None)
        if entry is None or entry.get("owner") != self._fights().co.id:
            return None
        return next((c for c in g.mine if c.name == entry["name"]), None)

    def _background(self, screen):
        try:
            from core.game_states import GameState
            zm = getattr(self.sm.states.get(GameState.OVERWORLD), "zone_manager", None)
            zone = zm.current_zone.name if zm and zm.current_zone else None
            if zone != self._bg_zone:
                self._bg_zone = zone
                from ui.combat_background_loader import get_background_for_zone
                place = zm.get_location_name() or zone
                self._bg = get_background_for_zone(zone, is_cave=zm.is_in_cave(), size=(SCREEN_WIDTH, SCREEN_HEIGHT),
                                                   subzone_name=None if place == zone else place)
        except Exception:                                    # noqa: BLE001
            self._bg = None
        if self._bg is not None:
            screen.blit(self._bg, (0, 0))
            veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            veil.fill((6, 8, 16, 90))
            screen.blit(veil, (0, 0))
        else:
            screen.fill((12, 14, 24))

    # ------------------------------------------------------------------ input
    def handle_event(self, event):
        g = self._guest()
        if g is None:
            return
        fights = self._fights()
        if g.end is not None:
            if self.done_btn.clicked(event) or (event.type == pygame.KEYDOWN and
                                                event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE)):
                self._close(g)
            return
        if g.turn is None or self.sent:
            return
        if g.pick and g.pick.get("kind") == "hand":
            for b, hand in ((self.main_btn, "main"), (self.off_btn, "off")):
                if b.clicked(event):
                    fights.act(g.pick["do"], hand=hand)
                    self.sent = True
                    return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                g.pick = None
            return
        if g.pick:
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE) or \
                    (event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 3):
                g.pick = None
                return
            if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
                for rect, n in self.card_rects:
                    if rect.collidepoint(event.pos) and n in g.pick["valid"]:
                        fights.act(g.pick["do"], target=n)
                        self.sent = True
                        return
            return
        if self.attack_btn.clicked(event) or (event.type == pygame.KEYDOWN and event.key == pygame.K_a):
            fights.act("attack")
            self.sent = True
            return
        if self.pass_btn.clicked(event) or (event.type == pygame.KEYDOWN and event.key == pygame.K_s):
            fights.act("pass")
            self.sent = True
            return
        if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            for rect, aid, ready in self.slot_rects:
                if rect.collidepoint(event.pos):
                    if ready:
                        fights.act(aid)
                        self.sent = True
                    return
        if event.type == pygame.KEYDOWN and pygame.K_1 <= event.key <= pygame.K_9:
            i = event.key - pygame.K_1
            if i < len(self.slot_rects) and self.slot_rects[i][2]:
                fights.act(self.slot_rects[i][1])
                self.sent = True

    def _close(self, g):
        from core.game_states import GameState
        wiped = getattr(g, "wiped", False)
        self._fights().guest_done()
        self.sent = False
        if wiped:
            self.sm.last_combat = None
            self.sm.resolve_wipe()
            self.sm.save_game()
            self.sm.transition_to(GameState.SPIRIT_REST)

    # ------------------------------------------------------------------ drawing
    def render(self, screen, renderer):
        g = self._guest()
        if g is None:
            return
        # a new turn (or a "that didn't work") clears our waiting
        key = (g.turn or {}).get("turn"), bool(g.pick), len(g.notes)
        if key != getattr(self, "_last_key", None):
            self._last_key = key
            self.sent = False
        self._background(screen)
        self.card_rects = []
        self.slot_rects = []
        self.hover_ability = None
        who = self._who()
        snap = g.snap or {}
        cur = snap.get("cur")
        if not who:
            box = pygame.Rect(SCREEN_WIDTH // 2 - 260, SCREEN_HEIGHT // 2 - 50, 520, 100)
            K.toast_box(renderer, screen, box)
            K.frame(screen, box)
            renderer.draw_text_shadow(screen, f"Joining {g.host_name}'s fight.", (box.centerx, box.centery),
                                      K.title_font(renderer, 20), color=K.GOLD_TEXT, center=True)
            return
        enemies = [w for w in who if w["side"] == "enemy"]
        allies = [w for w in who if w["side"] != "enemy"]
        bottom = self._render_enemies(screen, renderer, enemies, cur, g)
        self._render_log(screen, renderer, snap.get("log") or [], bottom, g)
        self._render_party(screen, renderer, allies, cur, g)
        self._render_bar(screen, renderer, g, who, cur)
        if g.end is not None:
            self._render_result(screen, renderer, g)
        elif self.hover_ability is not None:
            from ui.ability_tooltip import draw_ability_tooltip
            draw_ability_tooltip(renderer, screen, self.hover_ability, pygame.mouse.get_pos(),
                                 player=self._my_actor())

    def _target_glow(self, screen, rect, g, n):
        if g.pick and g.pick.get("kind") == "target" and n in g.pick["valid"]:
            on = rect.collidepoint(pygame.mouse.get_pos())
            glow = pygame.Surface(rect.size, pygame.SRCALPHA)
            glow.fill((255, 214, 120, 60 if on else 26))
            screen.blit(glow, rect.topleft)
            pygame.draw.rect(screen, GOLD, rect, 3 if on else 2, border_radius=6)

    def _render_enemies(self, screen, renderer, enemies, cur, g):
        from ui.sprite_loader import get_creature_sprite
        if not enemies:
            return 60
        front = [e for e in enemies if e.get("row") != "back"]
        back = [e for e in enemies if e.get("row") == "back"]
        enemies = front + back
        gap = 20 if len(enemies) <= 4 else 14
        e_gap = 30 if front and back else 0
        card_w = min(260, (SCREEN_WIDTH - 40 - (len(enemies) - 1) * gap - e_gap) // len(enemies))
        total = len(enemies) * card_w + (len(enemies) - 1) * gap + e_gap
        x0 = max(20, (SCREEN_WIDTH - total) // 2)
        lowest = 0
        for i, e in enumerate(enemies):
            x = x0 + i * (card_w + gap) + (e_gap if e in back else 0)
            y = 8
            alive = e["alive"]
            acting = e["n"] == cur
            col = (110, 110, 110) if not alive else (GOLD if acting else RED)
            plate = f"{e['name']} (Lvl {e['lvl']})" + ("  (dead)" if not alive else ("  <-" if acting else ""))
            size = "normal" if renderer.font_normal.size(plate)[0] <= card_w else "small"
            renderer.draw_text(screen, plate, (x + card_w // 2, y), size=size, color=col, center=True)
            renderer.draw_health_bar(screen, (x, y + 22), e["hp"], max(1, e["mhp"]), width=card_w, height=16,
                                     bar_color=(80, 200, 90) if alive else (70, 70, 70))
            yy = y + 42
            if alive and e.get("row"):
                renderer.draw_text(screen, "Back row" if e["row"] == "back" else "Front row", (x, yy - 2),
                                   font_size=12, color=ROW_COLOURS.get(e["row"], theme.TEXT_DIM))
                yy += 14
            yy = self._effects(screen, renderer, e.get("fx") or [], x, yy, card_w)
            art = get_creature_sprite(e["name"], e.get("tpl"), 48, bool(e.get("boss")))
            if art is not None:
                room = 300 - yy
                if room < 30:
                    art = None
                elif art.get_height() > room:
                    k = room / art.get_height()
                    art = pygame.transform.smoothscale(art, (max(1, int(art.get_width() * k)), int(room)))
            if art is not None:
                if not alive:
                    art = art.copy()
                    art.fill((125, 125, 135, 255), special_flags=pygame.BLEND_RGBA_MULT)
                r = art.get_rect(midtop=(x + card_w // 2, yy + 4))
                screen.blit(art, r)
                yy = r.bottom + 4
            rect = pygame.Rect(x - 4, 4, card_w + 8, yy - 2)
            if alive:
                self.card_rects.append((rect, e["n"]))
                self._target_glow(screen, rect, g, e["n"])
            lowest = max(lowest, yy)
        return lowest

    def _effects(self, screen, renderer, fx, x, y, width):
        f = renderer._get_font(None, 12)
        cx = x
        for name, label, kind in fx:
            text = f"{name} {label}".strip()
            w = f.size(text)[0] + 10
            if cx + w > x + width:
                cx = x
                y += 18
            chip = pygame.Rect(cx, y, w, 16)
            pygame.draw.rect(screen, (14, 16, 26), chip, border_radius=4)
            pygame.draw.rect(screen, FX_COLOURS.get(kind, theme.TEXT_DIM), chip, 1, border_radius=4)
            renderer.draw_text(screen, text, (cx + 5, y + 1), font_size=12, color=FX_COLOURS.get(kind, theme.TEXT))
            cx += w + 4
        return y + (20 if fx else 0)

    def _render_log(self, screen, renderer, log, top, g):
        box = pygame.Rect(20, max(top + 8, 250), 740, 0)          # the chat has the right-hand side
        box.h = 452 - box.y
        if box.h < 60:
            box.h = 60
        K.card(renderer, screen, box)
        f = renderer._get_font("small")
        lines = []
        for t in log:
            lines.extend(renderer.wrap_text(t, box.w - 24, size="small") or [t])
        if g.notes:
            lines.append("")
        per = max(1, (box.h - 12) // (f.get_height() + 2))
        shown = lines[-per:]
        y = box.y + 6
        for t in shown:
            renderer.draw_text(screen, t, (box.x + 12, y), size="small", color=(220, 222, 230))
            y += f.get_height() + 2
        if g.notes:
            renderer.draw_text(screen, g.notes[-1], (box.x + 12, box.bottom - f.get_height() - 6), size="small",
                               color=theme.WARN)

    def _render_party(self, screen, renderer, allies, cur, g):
        from ui.unit_frame import _portrait
        chars = [a for a in allies if a["side"] == "ally"][:5]
        me = self._fights().co.id
        if not chars:
            return
        gap = 10
        w = (SCREEN_WIDTH - 40 - gap * (len(chars) - 1)) // len(chars)
        w = min(w, 250)
        x0 = (SCREEN_WIDTH - (w * len(chars) + gap * (len(chars) - 1))) // 2
        y = 462
        for i, a in enumerate(chars):
            rect = pygame.Rect(x0 + i * (w + gap), y, w, 96)
            acting = a["n"] == cur
            ours = a.get("owner") == me
            K.card(renderer, screen, rect, selected=acting)
            if acting:
                pygame.draw.rect(screen, GOLD, rect, 2, border_radius=5)

            class _P:
                pass
            p = _P()
            p.recruit_id, p.char_class = a.get("rid"), a.get("cls") or ""
            pic = _portrait(p, 48)
            prect = pygame.Rect(rect.x + 8, rect.y + 8, 52, 52)
            pygame.draw.rect(screen, (12, 11, 15), prect, border_radius=3)
            if pic is not None:
                if pic.get_size() != (48, 48):
                    pic = pygame.transform.smoothscale(pic, (48, 48))
                if not a["alive"]:
                    pic = pic.copy()
                    pic.fill((90, 90, 95, 255), special_flags=pygame.BLEND_RGBA_MULT)
                screen.blit(pic, (prect.x + 2, prect.y + 2))
            pygame.draw.rect(screen, theme.FRAME_INNER, prect, 1, border_radius=3)
            tx = prect.right + 8
            name_col = theme.TEXT if a["alive"] else theme.TEXT_DISABLED
            renderer.draw_text_shadow(screen, a["name"], (tx, rect.y + 6), renderer.bold(15), color=name_col)
            owner = a.get("player") or (g.host_name if a.get("owner") == g.host else None)
            sub = f"Lv {a['lvl']} {a['cls']}"
            renderer.draw_text(screen, sub if a["alive"] else "Down", (tx, rect.y + 25), font_size=11,
                               color=theme.TEXT_DIM if a["alive"] else theme.BAD)
            bw = rect.right - 8 - tx
            renderer.draw_health_bar(screen, (tx, rect.y + 42), a["hp"], max(1, a["mhp"]), width=bw, height=13,
                                     bar_color=(80, 200, 90) if a["alive"] else (70, 70, 70))
            if a.get("res"):
                cur_r, max_r, col = a["res"]
                renderer.draw_health_bar(screen, (tx, rect.y + 58), cur_r, max(1, max_r), width=bw, height=7,
                                         bar_color=tuple(col), show_text=False)
            tag = "You" if ours else (owner or "")
            if tag:
                renderer.draw_text(screen, tag, (rect.x + 10, rect.bottom - 22), font_size=12,
                                   color=GOLD if tag == "You" else K.FRIEND)
            self._effects(screen, renderer, (a.get("fx") or [])[:3], rect.x + 70, rect.bottom - 24, rect.w - 78)
            if a["alive"]:
                self.card_rects.append((rect, a["n"]))
                self._target_glow(screen, rect, g, a["n"])

    def _render_bar(self, screen, renderer, g, who, cur):
        top = 566
        box = pygame.Rect(20, top, SCREEN_WIDTH - 40, SCREEN_HEIGHT - top - 8)
        K.toast_box(renderer, screen, box)
        K.frame(screen, box)
        if g.end is not None:
            return
        actor = self._my_actor()
        cur_entry = next((w for w in who if w["n"] == cur), None)
        if actor is None or g.turn is None:
            name = cur_entry["name"] if cur_entry else "Nobody"
            if cur_entry and cur_entry["side"] == "enemy":
                line = f"{name} is acting."
            elif cur_entry:
                owner = cur_entry.get("player") or g.host_name
                line = f"{name}'s turn. Waiting for {owner} to choose."
            else:
                line = "The fight is under way."
            renderer.draw_text_shadow(screen, line, (box.centerx, box.centery), K.title_font(renderer, 19),
                                      color=K.GOLD_TEXT, center=True)
            return
        if self.sent:
            renderer.draw_text_shadow(screen, f"{actor.name} is on it.", (box.centerx, box.centery),
                                      K.title_font(renderer, 19), color=K.GOLD_TEXT, center=True)
            return
        if g.pick and g.pick.get("kind") == "hand":
            renderer.draw_text_shadow(screen, "Which weapon takes the imbue?", (box.centerx, box.y + 22),
                                      K.title_font(renderer, 18), color=K.GOLD_TEXT, center=True)
            self.main_btn.rect.midtop = (box.centerx - 84, box.y + 46)
            self.off_btn.rect.midtop = (box.centerx + 84, box.y + 46)
            self.main_btn.draw(renderer, screen)
            self.off_btn.draw(renderer, screen)
            return
        if g.pick:
            hint = (g.pick.get("hint") or "Choose a target.").replace(" (ESC to cancel)", "")
            renderer.draw_text_shadow(screen, hint, (box.centerx, box.y + 30),
                                      K.title_font(renderer, 18), color=K.GOLD_TEXT, center=True)
            renderer.draw_text(screen, "Click a highlighted target. Esc or a right-click goes back.",
                               (box.centerx, box.y + 60), size="small", color=(185, 190, 205), center=True)
            return
        renderer.draw_text_shadow(screen, f"{actor.name}'s turn", (box.x + 18, box.y + 10),
                                  K.title_font(renderer, 17), color=GOLD)
        from ui.screens.combat_screen import CombatScreen
        x = box.x + 18
        y = box.y + 38
        mouse = pygame.mouse.get_pos()
        for i, (aid, ready, cd) in enumerate(g.turn.get("bar") or []):
            ab = actor.ability_book.get_ability(aid)
            if ab is None:
                continue
            rect = pygame.Rect(x, y, self.SLOT, self.SLOT)
            if rect.right > box.right - 270:
                break
            surf = CombatScreen._icon_surface((getattr(ab, "icon_id", None), aid), self.SLOT - 4)
            pygame.draw.rect(screen, (12, 12, 16), rect)
            if surf is not None:
                screen.blit(surf, rect.inflate(-4, -4).topleft)
            else:
                renderer.draw_text(screen, ab.name[:8], (rect.centerx, rect.centery - 8), font_size=11,
                                   color=theme.TEXT, center=True)
            if not ready:
                veil = pygame.Surface((self.SLOT - 4, self.SLOT - 4), pygame.SRCALPHA)
                veil.fill((0, 0, 0, 165))
                screen.blit(veil, rect.inflate(-4, -4).topleft)
            hover = rect.collidepoint(mouse)
            pygame.draw.rect(screen, GOLD if hover else ((170, 170, 170) if ready else (90, 70, 70)), rect, 2)
            if cd:
                renderer.draw_text_shadow(screen, str(cd), rect.center, renderer._get_font(font_size=26),
                                          color=(255, 255, 255), center=True)
            if i < 9:
                renderer.draw_text_shadow(screen, str(i + 1), (rect.x + 5, rect.y + 3), renderer._get_font(font_size=13),
                                          color=(220, 220, 255))
            if hover:
                self.hover_ability = ab
            self.slot_rects.append((rect, aid, ready))
            x += self.SLOT + 6
        self.attack_btn.rect.topright = (box.right - 146, box.y + 46)
        self.pass_btn.rect.topright = (box.right - 18, box.y + 46)
        self.attack_btn.draw(renderer, screen)
        self.pass_btn.draw(renderer, screen)

    def _render_result(self, screen, renderer, g):
        K.scrim(screen, 120)
        lines = g.payout or [("Waiting for the result...", theme.TEXT_DIM)]
        wrapped = []
        for t, c in lines:
            for piece in renderer.wrap_text(t, 560, size="small") or [t]:
                wrapped.append((piece, c))
        h = min(560, 150 + len(wrapped) * 20)
        rect = pygame.Rect(SCREEN_WIDTH // 2 - 330, SCREEN_HEIGHT // 2 - h // 2, 660, h)
        body = K.window(renderer, screen, rect, "Group fight")
        y = body.y + 6
        for t, c in wrapped[: (body.h - 70) // 20]:
            renderer.draw_text(screen, t, (body.x + 10, y), size="small", color=c)
            y += 20
        self.done_btn.rect.midbottom = (rect.centerx, rect.bottom - 22)
        self.done_btn.draw(renderer, screen)
