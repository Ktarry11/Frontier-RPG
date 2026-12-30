"""TALKING TO SOMEBODY ABOUT A QUEST (Kyle, 27 Dec 2026: "can we make the quest accept screen a bit less.... "meh" like....its boring").

On the left, whoever it is, standing in the place where you met them. On the right, a page: what they say, what there is to do, and what you'd get, with a picture
of everything. It's all on the navy cloth, over the candle and the maps (Kyle, the same evening: "i dont want to lose the elegant blue background for quests though bro",
"that new screen looks too cartoony"): gold for headings, cream for words, and nothing drawn that doesn't have to be. ui/screens/quest_dialog_screen.py keeps what the screen does; this is only what it looks like. A callboard keeps its own look (the notices).
"""
import os

import pygame

from config import SCREEN_HEIGHT, SCREEN_WIDTH
from entities.coins import coins
from ui import kit
from ui.book import Leaves
from ui.market_widgets import draw_icon

STAGE = pygame.Rect(44, 44, 286, 632)
PAGE = pygame.Rect(338, 14, 916, 692)
X, WIDE = PAGE.x + 34, PAGE.w - 70
#: cream, dimmer, dimmest, a link's blue, the gilt of a heading, and what's done
INK, INK_SOFT, INK_FAINT, INK_BLUE, GILT, INK_GREEN, WARN = (230, 224, 210), (176, 173, 170), (126, 126, 136), (140, 188, 242), (222, 178, 88), (134, 214, 142), (236, 132, 110)
FOOT = PAGE.bottom - 66              # the buttons' line
_KEPT = {}


def figure_of(npc, height):
    """The person as they stand on the map, drawn big."""
    from ui.sprite_loader import get_npc_sprite
    from world.race_registry import sprite_base_path
    path = getattr(npc, "art_dir", None) or f"assets/npcs/leaders/{getattr(npc, 'art_of', None) or getattr(npc, 'npc_id', '')}"
    if "/recruits/asher" in path:
        from world.asher import picture
        path = picture(path)
    if os.path.exists(f"{path}/down.png"):
        return get_npc_sprite(path, "down", tile_height=height)
    base = sprite_base_path(getattr(npc, "race", None), getattr(npc, "gender", None) or "male", getattr(npc, "appearance_variant", 0) or 0)
    return get_npc_sprite(base, "down", tile_height=height) if base else None


class QuestPage(Leaves):
    def _pen(self, screen, text, pos, **k):
        return super()._pen(screen, text, pos, **{"colour": INK, **k})

    def _para(self, screen, text, x, y, wide, size=14, colour=INK, step=None, bold=False):
        return super()._para(screen, text, x, y, wide, size=size, colour=colour, step=step, bold=bold)

    # ------------------------------------------------------------------ the two halves
    def _where(self):
        """(zone, the named place in it) that this person's in."""
        live = getattr(self.state_manager, "_live_zone_manager", None)
        zm = live() if callable(live) else getattr(self.state_manager, "zone_manager", None)
        zone = getattr(getattr(zm, "current_zone", None), "name", None) or str(getattr(self.npc, "zone", "") or "").replace("_", " ").title().replace(" Of ", " of ").replace(" The ", " the ")
        spot = None
        if zm is not None and getattr(zm, "current_zone", None) is not None and getattr(self.npc, "x", None) is not None:
            from world.quest_spots import _region_at
            spot = _region_at(zm.current_zone, self.npc.x, self.npc.y)
        return zone, spot

    def _stage(self, screen):
        """Them, and where they are."""
        zone, spot = self._where()
        key = (id(self.npc), zone, spot)
        if _KEPT.get("key") != key:
            from ui.combat_background_loader import get_background_for_zone
            pic = pygame.Surface(STAGE.size)
            pic.fill((26, 24, 34))
            try:
                back = get_background_for_zone(zone, subzone_name=spot, size=(STAGE.h * 16 // 9, STAGE.h))
            except Exception:                                     # noqa: BLE001 - no painting for it, and the person's still there
                back = None
            if back is not None:
                pic.blit(back, (-(back.get_width() - STAGE.w) // 2, 0))
            pic.fill((84, 90, 128), special_flags=pygame.BLEND_RGB_MULT)        # by night, so it belongs with the cloth round it
            shade = pygame.Surface((32, 64), pygame.SRCALPHA)                   # and dark towards the edges and the foot, for the name
            for i in range(64):
                for k in range(32):
                    edge = max(0, abs(k - 15.5) / 15.5 - .45) / .55
                    shade.set_at((k, i), (8, 10, 24, int(min(235, 70 * edge + 225 * max(0, (i - 34) / 29) ** 1.3))))
            pic.blit(pygame.transform.smoothscale(shade, STAGE.size), (0, 0))
            who = self._portrait() or figure_of(self.npc, 300)
            if who is not None:
                if who.get_width() > STAGE.w - 20:
                    k = (STAGE.w - 20) / who.get_width()
                    who = pygame.transform.smoothscale(who, (STAGE.w - 20, round(who.get_height() * k)))
                foot = (STAGE.w // 2, STAGE.h - 128)
                shadow = pygame.Surface((who.get_width(), 34), pygame.SRCALPHA)
                pygame.draw.ellipse(shadow, (0, 0, 0, 120), shadow.get_rect())
                pic.blit(pygame.transform.smoothscale(shadow, (who.get_width(), 34)), shadow.get_rect(center=(foot[0], foot[1] - 6)))
                pic.blit(who, who.get_rect(midbottom=foot))
            _KEPT.update(key=key, pic=pic)
        screen.blit(_KEPT["pic"], STAGE)
        pygame.draw.rect(screen, (12, 14, 28), STAGE.inflate(6, 6), 3, border_radius=4)
        pygame.draw.rect(screen, (150, 114, 56), STAGE.inflate(2, 2), 1, border_radius=3)
        name = str(self.npc.name)
        size = next((n for n in (24, 21, 18, 16) if self.renderer.bold(n).size(name)[0] <= STAGE.w - 24), 14)
        name = self.renderer.truncate(name, STAGE.w - 24, font_size=size)
        font = self.renderer.bold(size)
        self.renderer.draw_text_shadow(screen, name, (STAGE.centerx - font.size(name)[0] // 2, STAGE.bottom - 76), font, color=(255, 224, 150))
        place = f"{spot}, {zone}" if spot and spot != zone else zone
        place = self.renderer.truncate(f"Shared by {self.npc.shared_by}" if getattr(self.npc, "shared_by", None) else place, STAGE.w - 24, font_size=14)
        small = self.renderer._get_font(font_size=14)
        self.renderer.draw_text_shadow(screen, place, (STAGE.centerx - small.size(place)[0] // 2, STAGE.bottom - 42), small, color=(206, 200, 190))

    def _title_line(self, screen, text, right="", y=PAGE.y + 26):
        r = self._pen(screen, right, (X + WIDE, y + 8), size=14, colour=INK_SOFT, right=True) if right else None
        room = (r.x - X - 16) if r else WIDE
        size = next((n for n in (26, 23, 20, 18) if self.renderer.bold(n).size(str(text))[0] <= room), 16)
        self._pen(screen, text, (X, y + (26 - size) // 2), size=size, bold=True, wide=room, colour=GILT)
        self._line(screen, y + 42)
        return y + 56

    @staticmethod
    def _line(screen, y):
        """A thin gold line that fades out to the right."""
        if "line" not in _KEPT:
            _KEPT["line"] = pygame.Surface((WIDE, 1), pygame.SRCALPHA)
            for i in range(WIDE):
                _KEPT["line"].set_at((i, 0), (190, 148, 74, int(190 * (1 - i / WIDE) ** .8)))
        screen.blit(_KEPT["line"], (X, y))

    def _tick_box(self, screen, x, y, done=False):
        kit.tick(screen, pygame.Rect(x, y, 16, 16), done)

    def _says(self, screen, text, x, y, wide, colour=INK, size=16):
        """What somebody says."""
        return self._para(screen, str(text or "").strip(), x, y, wide, size=size, colour=colour, step=size + 8)

    def _speech(self, screen, view, text, lead=""):
        """What they say, as big as it'll go in the room there is, and only then does it scroll."""
        text = "\n\n".join(p.strip() for p in str(text or "").replace("\r", "").split("\n") if p.strip())

        def body(size):
            def draw(y):
                if lead:
                    y = self._para(screen, lead, X, y, WIDE - 14, size=size - 1, colour=INK_SOFT, step=size + 6) + 10
                return self._says(screen, text, X, y, WIDE - 14, size=size)
            return draw
        was = screen.get_clip()
        screen.set_clip(pygame.Rect(0, 0, 0, 0))
        size = next((n for n in (17, 16, 15, 14) if body(n)(0) <= view.h + 6), 15)
        screen.set_clip(was)
        step = size + 8
        view = pygame.Rect(view.x, view.y, view.w, max(step * 2, view.h - view.h % step + 2)) if body(size) and size == 15 else view      # whole lines, and never half of one
        self._leaf_scroll(screen, "said", view, body(size))
        screen.set_clip(pygame.Rect(0, 0, 0, 0))
        end = view.y + body(size)(0)                                # where the last word is, for whatever goes under it
        screen.set_clip(was)
        self.said_end = min(end, view.bottom)
        return self.said_end

    def _big_button(self, screen, rect, text, colour=None):
        self.renderer.draw_button(screen, rect, text, **({"color": colour} if colour else {}))

    # ------------------------------------------------------------------ what it's worth
    def _earned(self, quest):
        """What the turn-in pays besides the gear, in words."""
        from combat.difficulty import party_average_level
        level = party_average_level(self.state_manager.get_party(), fallback=self.state_manager.player.level)
        out = []
        xp = quest.get_scaled_exp_reward(level) if quest.reward_exp else 0
        party = self.state_manager.get_party()
        if xp and any(getattr(m, "level", 0) < 60 for m in party.members + party.bench):   # nobody at 60 has any use for it
            out.append(f"{xp} experience")
        copper = (quest.reward_gold or 0) + quest.gold_for_experience(party, level)         # and at 60 it's paid in gold instead
        if copper:
            out.append(coins(copper))
        try:
            from world.faction_manager import get_faction_manager
            fm = get_faction_manager()
            fid, amount = fm.quest_reward(quest)
            if fid and amount > 0:
                out.append(f"+{amount} {fm.get(fid).name}")
        except Exception:                                          # noqa: BLE001 - a reward preview never stops a quest being read
            pass
        marks = (getattr(quest, "callboard", None) or {}).get("marks")
        if marks:
            out.append(f"{marks} Waymarks")
        return out

    def _earnings(self, screen, quest, y):
        x = X
        for words in self._earned(quest):
            r = self._pen(screen, words, (x, y), size=16, colour=INK)
            x = r.right + 30
        return y + 28

    def _reward_card(self, screen, choice, r, big=False):
        """One piece of gear on a dark card, its picture first, and who it would suit."""
        from ui.gear_fit import BETTER, says, strip
        item, hot = choice.item, big and r.collidepoint(pygame.mouse.get_pos())
        if r.collidepoint(pygame.mouse.get_pos()):
            self._pointed = (item, pygame.Rect(r) if big else None)
        ink = item.get_rarity_color()
        if hot:                                                     # it comes up to meet you
            r = r.move(0, -5)
            glow = pygame.Surface(r.inflate(36, 36).size, pygame.SRCALPHA)
            for i in range(9):
                pygame.draw.rect(glow, (*ink[:3], 13), glow.get_rect().inflate(-4 * i, -4 * i), border_radius=16)
            screen.blit(glow, r.inflate(36, 36))
        kit.card(screen, r, ink)
        tall = big and r.h > 300                                    # a card with room for its picture in the middle
        side = 92 if tall else 58 if big else 42
        pocket = pygame.Rect(r.centerx - side // 2 if tall else r.x + 10, r.y + (20 if tall else 10), side, side)
        kit.slot(screen, pocket)
        draw_icon(screen, getattr(self.state_manager, "icon_ui_helper", None), item, pocket.inflate(-7 - side // 20, -7 - side // 20), getattr(item, "rarity", "common"))
        kit.rarity_edge(screen, pocket, ink)
        size, room = (17 if tall else 16 if big else 13), r.w - 24 if tall else r.right - pocket.right - 16
        while size > 10 and max(self.renderer.bold(size).size(w)[0] for w in item.name.split()) > room:       # "Threshing-Floor" on the fifth card of five
            size -= 1
        lines = self.renderer.wrap_text(item.name, room, font_size=size + 1)[:3]
        ty = pocket.bottom + 12 if tall else pocket.centery - len(lines) * (size + 4) // 2
        for line in lines:
            font = self.renderer.bold(size)
            self.renderer.draw_text_shadow(screen, line, (r.centerx - font.size(line)[0] // 2 if tall else pocket.right + 8, ty), font, color=ink)
            ty += size + 4
        y = ty + 2 if tall else pocket.bottom + 6

        def put(text, y, size, colour):
            text = self.renderer.truncate(text, r.w - 20, font_size=size)
            w = self.renderer._get_font(font_size=size).size(text)[0]
            self.renderer.draw_text(screen, text, (r.centerx - w // 2 if tall else r.x + 10, y), font_size=size, color=colour)
        does = getattr(item, "proc", None) or getattr(item, "use", None)
        if does and not big:                                        # the big card has room to say what it does
            put(f"{self._kind_line(choice)}, with an effect", y, 12, (120, 214, 130))
        else:
            put(self._kind_line(choice), y, 13 if tall else 12, (158, 152, 166))
        y += 28 if tall else 20
        rows = [f"Armor {item.armor_value}"] if item.armor_value else []
        if getattr(item, "weapon_damage_max", None):
            from combat.weapon_damage import card_damage, speed_lines
            rows.append("Damage {}-{}".format(*card_damage(item)))
            if big:
                rows += [t for t in speed_lines(item)]
        stats = self._stat_lines(item, short=not big)
        font = self.renderer._get_font(font_size=14 if big else 13)
        if big:
            rows += stats
        else:                                                       # two to a line, where they fit
            line = ""
            for s in stats:
                if line and font.size(f"{line}  {s}")[0] > r.w - 20:
                    rows.append(line)
                    line = s
                else:
                    line = f"{line}  {s}" if line else s
            rows += [line] if line else []
        party = self.state_manager.get_party()
        foot = r.bottom - 8
        if big:
            who = says(item, party)
            foot -= 28 * max(1, len(who)) + 8
            pygame.draw.line(screen, (86, 74, 58), (r.x + 12, foot), (r.right - 12, foot))
            strip(self.renderer, screen, item, party, r.x + 8, foot + 6, r.w - 14)
        else:                                                       # only the faces of the ones who'd be glad of it
            glad = [m for m, _w, c in says(item, party) if c == BETTER][:4]
            if glad and r.h >= 100:
                from ui.class_portrait import get_class_icon
                from ui.recruit_portrait import get_recruit_face
                fx = r.right - 8
                for m in reversed(glad):
                    face = get_recruit_face(getattr(m, "recruit_id", None), 20) or get_class_icon(getattr(m, "char_class", None), 20)
                    if face is not None:
                        fx -= 22
                        screen.blit(face, (fx, pocket.bottom + 3))
                pygame.draw.polygon(screen, BETTER, [(fx - 13, pocket.bottom + 18), (fx - 8, pocket.bottom + 10), (fx - 3, pocket.bottom + 18)])
        for text in rows:
            if y + 16 > foot:
                break
            put(text, y, 15 if tall else 14 if big else 13, (232, 228, 220))
            y += 21 if tall else 19 if big else 16
        if big and does:
            from combat.proc_text import describe
            who = self.state_manager.player
            use = getattr(item, "use", None) and does is item.use
            text = does.get("describe", "") if use else describe(does, getattr(who, "level", None), who) or ""
            text = text if text.startswith("Use:") else f"{'Use' if use else 'Equip'}: {text}"
            for line in self.renderer.wrap_text(text, r.w - 20, font_size=13)[: max(0, (foot - y - 4) // 16)]:
                put(line, y + 2, 13, (120, 214, 130))
                y += 16
        if big and getattr(item, "flavor_text", "") and foot - y > 34:
            for line in self.renderer.wrap_text(f'"{item.flavor_text}"', r.w - 20, font_size=12)[: (foot - y - 6) // 15]:
                put(line, y + 4, 12, (214, 184, 110))
                y += 15

    def _faces_at(self, screen, y):
        """Whose gear the rewards are compared with (Kyle, 30 Dec 2026, about the auction house's: "might as well look into doing that with quest rewards")."""
        from ui.compare_cards import picker
        self.faces = picker(self.renderer, screen, self.state_manager, X + WIDE, y)

    def _compare_reward(self, screen):
        if getattr(self, "_pointed", None):
            from ui.compare_cards import reward
            reward(self.renderer, screen, self.state_manager, *self._pointed)

    def _reward_row(self, screen, choices, y, tall):
        n = len(choices)
        gap = 12
        w = min(256, (WIDE - (n - 1) * gap) // n)
        for i, c in enumerate(choices):
            self._reward_card(screen, c, pygame.Rect(X + i * (w + gap), y, w, tall))
        return y + tall

    def _choices(self, quest):
        if quest.gear_reward_gear_level is None:
            return []
        from entities.loot_generator import LootGenerator
        return quest.get_gear_choices(LootGenerator(), self.state_manager.player.char_class) or []

    # ------------------------------------------------------------------ the pages
    def _page_offer(self, screen):
        quest, player = self.active_quest, self.state_manager.player
        ok = self.quest_mgr.is_quest_available_to_player(quest, player.level)
        levels = f"Level {quest.level_min}" + (f" to {quest.level_max}" if quest.level_max and quest.level_max != quest.level_min else "")
        top = self._title_line(screen, quest.title, levels)
        choices = self._choices(quest)
        extra = []
        given = (quest.grant_items or {}).get("on_accept") or []
        if given:
            extra.append("You'll be given: " + ", ".join(g["name"] for g in given))
        if quest.turn_in_npc_id:
            from world.quest_locator import npc_place
            if npc_place(quest.turn_in_npc_id):
                extra.append(f"Hand it in to {npc_place(quest.turn_in_npc_id)}.")
        todo = self._objective_lines(quest)

        def below(y):
            """What there is to do and what it pays. It's always there to see, however long they talk."""
            if todo:
                self._pen(screen, "What to do", (X, y), size=17, bold=True, colour=GILT)
                y += 26
                for line in todo:
                    self._tick_box(screen, X + 2, y + 2)
                    y = self._para(screen, line, X + 28, y, WIDE - 30, size=15, step=21)
            for line in extra:
                y = self._para(screen, line, X + 28, y, WIDE - 30, size=14, colour=INK_BLUE, step=20)
            y += 8
            self._pen(screen, "What you'll get" + (", and one of these" if choices else ""), (X, y), size=17, bold=True, colour=GILT)
            y = self._earnings(screen, quest, y + 27)
            if choices:
                self._faces_at(screen, y - 48)
                y = self._reward_row(screen, choices, y + 4, 122)
            return y
        was = screen.get_clip()
        screen.set_clip(pygame.Rect(0, 0, 0, 0))
        tall = below(0)
        screen.set_clip(was)
        start = max(top + 96, FOOT - 14 - tall)
        lead, words = self._offer_words(quest)

        self._speech(screen, pygame.Rect(X - 2, top, WIDE - 8, start - top - 12), words, lead)
        self.offer_max_scroll = self.leaf_room.get("said", 0)
        self._line(screen, start - 8)
        below(start)
        if self.result_message:
            self._pen(screen, self.result_message, (X, FOOT - 18), size=14, colour=WARN, wide=WIDE)
        self._big_button(screen, self.accept_button, "Accept" if ok else f"Opens at level {quest.level_min}", None if ok else (50, 50, 50))
        self._big_button(screen, self.decline_button, "Not Now")
        self._compare_reward(screen)

    def _page_turn_in(self, screen):
        quest = self.active_quest
        top = self._title_line(screen, quest.title, "Finished")
        choices = self._choices(quest)
        tall = 60 + (134 if choices else 0)
        start = FOOT - 14 - tall
        self._speech(screen, pygame.Rect(X - 2, top, WIDE - 8, start - top - 12), quest.turn_in_text)
        self._line(screen, start - 8)
        self._pen(screen, "Your reward" + (", and you can pick one of these" if choices else ""), (X, start), size=17, bold=True, colour=GILT)
        y = self._earnings(screen, quest, start + 27)
        if choices:
            self._faces_at(screen, y - 48)
            self._reward_row(screen, choices, y + 4, 122)
        if self.result_message:
            self._pen(screen, str(self.result_message).split("\n")[0], (X, FOOT - 18), size=14, colour=INK_GREEN, wide=WIDE)
        self._big_button(screen, self.turn_in_button, "Pick Your Reward" if choices else "Hand It In")
        self._compare_reward(screen)

    def _page_gear(self, screen):
        quest = self.active_quest
        self._title_line(screen, "Take your pick", quest.title if len(quest.title) < 44 else "")
        self._pen(screen, "You can only have one of them. The faces on a card are who could use it.", (X, PAGE.y + 78), size=15, colour=INK_SOFT)
        for i, r in enumerate(self.gear_choice_rects[:len(quest.gear_choices)]):
            self._reward_card(screen, quest.gear_choices[i], r, big=True)
        self._faces_at(screen, PAGE.y + 70)
        if self.result_message:
            self._pen(screen, self.result_message, (X, FOOT + 8), size=15, colour=INK_GREEN, wide=WIDE - 160)
        self._compare_reward(screen)

    def _lay_gear(self, count):
        """Where each reward's card goes: a row of up to four, or two rows of three."""
        across = count if count <= 4 else 3
        rows, gap = (count + across - 1) // across, 14
        w = min(264, (WIDE - (across - 1) * gap) // across)
        h = 446 if rows == 1 else 244
        out = []
        for i in range(count):
            row, col = divmod(i, across)
            here = min(across, count - row * across)
            x0 = X + (WIDE - here * w - (here - 1) * gap) // 2
            out.append(pygame.Rect(x0 + col * (w + gap), PAGE.y + 114 + row * (h + gap), w, h))
        return out

    def _page_greeting(self, screen):
        top = self._title_line(screen, self.npc.name)
        words = getattr(self.npc, "greeting", "") or f"{self.npc.name} has nothing more to say right now."
        said = str(self.result_message).split("\n") if self.result_message else []
        buttons = self._greeting_buttons() if self._has_action_row() else []
        end = min((r.y for _l, _a, r in buttons), default=FOOT) - 20 - 24 * len(said)
        self._speech(screen, pygame.Rect(X - 2, top, WIDE - 8, end - top), words)
        for i, line in enumerate(said):
            self._pen(screen, line, (X, end + 6 + 24 * i), size=15, colour=INK_GREEN, bold=True, wide=WIDE)
        for label, _action, r in buttons:
            self._big_button(screen, r, label)

    def _page_talk(self, screen):
        from world.quest_dialogue import get_all_topics, get_topic
        quest = self.active_quest
        objective = next((o for o in quest.objectives if o.objective_type.value == "dialogue"), None)
        topics = get_all_topics(quest.quest_id) if objective is not None else []
        asked = [t for t, _l in topics if objective and t in objective.topics_asked]
        top = self._title_line(screen, quest.title, f"{len(asked)} of {len(topics)} asked" if topics else "")
        if self.selected_topic is not None and objective is not None:
            told = get_topic(quest.quest_id, self.selected_topic)
            label = next((lab for t, lab in topics if t == self.selected_topic), "")
            y = self._para(screen, label, X, top, WIDE, size=16, colour=INK_BLUE, bold=True, step=23) + 8
            self._speech(screen, pygame.Rect(X - 2, y, WIDE - 8, FOOT - 14 - y), told["response"] if told else "...")
            self._big_button(screen, self.dialogue_back_button, "Back")
            return
        row = 42
        start = FOOT - 34 - len(topics) * row
        start = min(start, self._speech(screen, pygame.Rect(X - 2, top, WIDE - 8, max(60, start - top - 14)), quest.accept_text) + 22)
        self.topic_button_rects = []
        for i, (tid, label) in enumerate(topics):
            r = pygame.Rect(X, start + i * row, WIDE, row - 6)
            self.topic_button_rects.append((tid, r))
            done = tid in asked
            kit.row(screen, r, hot=r.collidepoint(pygame.mouse.get_pos()))
            self._tick_box(screen, r.x + 11, r.y + 10, done)
            self._pen(screen, label, (r.x + 38, r.y + 8), size=16, bold=not done, colour=INK_SOFT if done else INK, wide=WIDE - 60)
        left = len(topics) - len(asked)
        self._pen(screen, f"{left} more to ask before you're done here." if left else "That's everything. Come back and talk to finish up.", (X, start + len(topics) * row + 6), size=14, colour=INK_SOFT)

    def _page_menu(self, screen):
        """Everything there is to talk to them about, one line each."""
        n = sum(1 for kind, _q in self.menu_entries if kind not in ("header", "service"))
        ready = sum(1 for kind, _q in self.menu_entries if kind == "turn_in")
        y = self._title_line(screen, f"{n} thing{'s' if n != 1 else ''} to talk about", f"{ready} ready to hand in" if ready else "")
        words = (getattr(self.npc, "greeting", "") or "").strip()
        if words:
            shown = self.renderer.wrap_text(words, WIDE, font_size=16)
            for line in shown[:6]:
                self._pen(screen, line, (X, y), size=16, colour=INK_SOFT)
                y += 23
            y += 12
        row, bottom = 46, FOOT + 4
        visible = max(1, (bottom - y) // row)
        self.menu_max_scroll = max(0, len(self.menu_entries) - visible)
        self.menu_scroll = max(0, min(self.menu_scroll, self.menu_max_scroll))
        self.menu_visible = self.menu_entries[self.menu_scroll:self.menu_scroll + visible]
        self.menu_rects, player = [], getattr(self.state_manager, "player", None)
        for kind, quest in self.menu_visible:
            r = pygame.Rect(X, y, WIDE, row - 6)
            self.menu_rects.append(r)
            y += row
            if kind == "header":
                self._pen(screen, quest, (r.x + 4, r.y + 12), size=16, bold=True, colour=INK_BLUE)
                continue
            hot = r.collidepoint(pygame.mouse.get_pos())
            kit.row(screen, r, hot=hot)
            c = (r.x + 21, r.centery)
            if kind == "service":
                pygame.draw.polygon(screen, GILT, [(c[0] - 4, c[1] - 6), (c[0] + 6, c[1]), (c[0] - 4, c[1] + 6)])
                self._pen(screen, quest[0], (r.x + 44, r.y + 9), size=17, bold=True, wide=WIDE - 60)
                continue
            low = player is not None and kind == "offer" and getattr(player, "level", 1) < getattr(quest, "level_min", 1)
            self._pen(screen, "?" if kind == "turn_in" else "!", (c[0], c[1] - 15), size=21, bold=True, center=True, colour=INK_FAINT if low else (255, 212, 84))
            tail = f"Level {quest.level_min}" if kind == "offer" else "Finished" if kind == "turn_in" else "Talk"
            t = self._pen(screen, tail, (r.right - 14, r.y + 11), size=14, right=True, colour=WARN if low else INK_GREEN if kind == "turn_in" else INK_SOFT)
            self._pen(screen, quest.title, (r.x + 44, r.y + 9), size=17, bold=True, colour=INK_FAINT if low else INK, wide=t.x - r.x - 60)
        if self.result_message:
            self._pen(screen, str(self.result_message).split("\n")[0], (X, FOOT + 12), size=15, colour=INK_GREEN, bold=True, wide=WIDE - 160)
        elif self.menu_max_scroll:
            self._pen(screen, f"{self.menu_scroll + 1} to {self.menu_scroll + len(self.menu_visible)} of {len(self.menu_entries)}. There's more if you scroll.", (X, FOOT + 14), size=13, colour=INK_SOFT)
