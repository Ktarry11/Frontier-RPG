"""
Cast Screen - full-screen, FF-style out-of-combat buff/heal menu.

REPLACES CastPanel (the collapsible right-edge sidebar widget). That panel's
underlying caster -> ability -> target logic was correct (verified: costs,
learned-gating, talented_cost all worked), but its 190px-tall strip could
only ever show 2-3 ability rows before hitting its own Back button, even
after adding real scrolling - the panel was just too short for any class
with more than a handful of out-of-combat spells (nearly everyone past
~level 15). Per Kyle: "let's make it a menu like final fantasy" - a real
full-screen two-column layout (party roster left, that member's ability
list right), modeled directly on SkillsScreen's proven real scrolling
list (same VISIBLE_ROWS/scroll_offset/"[X-Y of Z]" indicator pattern,
not a new invention), with a lightweight target picker overlay when an
ability needs one.

Opened via GameState.CAST (see core/game_state.py's registry and
overworld_screen.py's "Cast (N)" tab / N key, both updated to transition
here instead of toggling the old panel).
"""
import pygame
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.renderer import Renderer
from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD, COLOR_GREEN, COLOR_RED, COLOR_DARK_GRAY


class CastScreen(BaseScreen):
    """Full-screen caster -> ability -> target picker for out-of-combat casts."""

    # Column headers sit ABOVE the panels. HEADER_Y is the top of the
    # header text and PANEL_Y the top of the box; the gap between them has
    # to clear the large font's full line height, or the header's descenders
    # are sliced off by the panel border - which is exactly what "Party" and
    # "Hero's Spells" were doing at the old 25px separation.
    HEADER_Y = 68
    PANEL_Y = 112
    PANEL_BOTTOM_MARGIN = 40

    # Left column: party roster.
    ROSTER_X = 40
    ROSTER_Y = PANEL_Y
    ROSTER_WIDTH = 320
    ROSTER_HEIGHT = SCREEN_HEIGHT - PANEL_Y - PANEL_BOTTOM_MARGIN
    ROSTER_ROW_HEIGHT = 110        # room for the resource bar's numbers and a secondary-resource bar (23 Nov 2026)

    # Right column: selected member's ability list. Runs to the same 40px
    # right margin the roster uses on the left, rather than stopping at a
    # fixed 480 and leaving a third of the screen empty - this screen exists
    # because the old sidebar was too cramped to show a real spell list, so
    # it should use the room it took.
    ABILITY_X = 400
    ABILITY_Y = PANEL_Y
    ABILITY_WIDTH = SCREEN_WIDTH - ABILITY_X - 40
    ABILITY_HEIGHT = SCREEN_HEIGHT - PANEL_Y - PANEL_BOTTOM_MARGIN
    ABILITY_ROW_HEIGHT = 56
    #: the category tabs along the top of the spell panel (Kyle, 3 Dec 2026: "tab it in here too? to split
    #: between heals, buffs, short term / long buffs")
    TAB_H = 34
    VISIBLE_ROWS = (ABILITY_HEIGHT - TAB_H) // ABILITY_ROW_HEIGHT

    #: (key, label). A long buff is buff_scope "raid" (until you log out, carries between fights: Fortitude, Mark
    #: of the Wild, weapon imbues, the long totems); a short one lasts the fight it's cast in.
    CATEGORIES = (("all", "All"), ("heal", "Heals"), ("long", "Long Buffs"), ("short", "Short Buffs"),
                  ("utility", "Utility"))

    #: Rows are inset inside their panel so a row's border never sits on top
    #: of the panel's own border.
    ROW_INSET = 8

    ICON_SIZE = 40

    def __init__(self, state_manager, icon_ui_helper=None):
        super().__init__(state_manager)
        self.icon_ui_helper = icon_ui_helper
        self.renderer = Renderer()

        self.selected_caster = None
        self.selected_ability = None
        self.ability_scroll_offset = 0
        self.category = "all"            # the open tab, kept as you switch casters

        # Target picker overlay state - shown as a centered floating list
        # rather than a 4th screen/stage, since it's a short-lived choice
        # layered on top of the ability list, not a real navigation step.
        self.picking_target = False
        self.target_candidates = []
        self.hovered_target = None
        self._target_rects = []

        self._roster_rects = []
        self._ability_rects = []

        # Real hover-tooltip state (Kyle's ask: hover an ability to see
        # its real pre-modifier info, matching real WoW's tooltip
        # convention). hovered_ability is the Ability under the mouse
        # right now (or None); mouse_pos is tracked so the tooltip can be
        # drawn near the cursor rather than at a fixed screen position.
        self.hovered_ability = None
        self.mouse_pos = (0, 0)
        # Parallel to _ability_rects (which stores (rect, click_callback)
        # pairs) - this stores (rect, ability) pairs specifically for
        # hover-tooltip lookup, since extracting the real Ability back out
        # of a click lambda closure isn't reliable/clean. Rebuilt every
        # render alongside _ability_rects.
        self._ability_hover_rects = []

        self.message = None
        self.message_color = COLOR_WHITE
        self.message_timer = 0.0

        self.return_state = GameState.OVERWORLD

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def set_subject(self, member=None, return_state=None):
        """Reset to a clean state and optionally pre-select a caster.
        Called explicitly by whatever transitions here (overworld_screen's
        Cast tab / N key) - matches InventoryScreen/SkillsScreen's real
        set_subject convention (GameStateManager.transition_to is a pure
        state-flag swap with no lifecycle hooks, so nothing resets
        automatically on entry; every other screen in this codebase relies
        on the CALLER resetting it, not an on_enter() this project doesn't
        have). member=None (the default) means "pick the first living
        party member," matching this screen's normal open path from the
        overworld Cast tab, where there's no specific caster in mind yet.
        """
        party = self.state_manager.get_party()
        living = party.living_members() if party else []
        self.selected_caster = member or (living[0] if living else None)
        self.selected_ability = None
        self.ability_scroll_offset = 0
        self.picking_target = False
        self.category = getattr(self, "category", "all")
        self.message = None
        if return_state is not None:
            self.return_state = return_state

    def _close(self):
        self.state_manager.transition_to(self.return_state or GameState.OVERWORLD)

    # ------------------------------------------------------------------
    # Ability logic (identical to CastPanel's real, proven casting logic -
    # not reimplemented, just moved)
    # ------------------------------------------------------------------

    def _castable_abilities(self, member):
        from combat.abilities import is_castable_out_of_combat
        out = []
        for ability in member.ability_book.abilities.values():
            if not getattr(ability, "is_learned", True):
                continue
            if hasattr(ability, "is_form_ready") and not ability.is_form_ready(member):
                continue
            # ONE RULE, in combat/abilities.py - and it is keyed on what the ability DOES,
            # not on who its target_type claims to point at. See is_castable_out_of_combat:
            # the old target_type test let every Cleave and every untyped damage spell in the
            # game through, aimed at the party.
            if not is_castable_out_of_combat(ability):
                continue
            out.append(ability)
        return out

    @staticmethod
    def _category_of(ability):
        et = getattr(ability, "effect_type", None)
        if et in ("heal", "hot", "revive"):
            return "heal"
        if et == "totem_loadout" or (et == "buff" and getattr(ability, "buff_scope", None) == "raid"):
            return "long"
        if et in ("buff", "enable_instant_cast", "reset_cooldowns", "restore_resource"):
            return "short"
        return "utility"                     # dispels, forms, stances, summons

    def _listed_abilities(self, member):
        """The castable list, narrowed to the open tab."""
        castable = self._castable_abilities(member) if member else []
        cat = getattr(self, "category", "all")
        if cat == "all":
            return castable
        return [a for a in castable if self._category_of(a) == cat]

    def _set_category(self, key):
        self.category = key
        self.ability_scroll_offset = 0
        self.hovered_ability = None

    def _can_afford(self, actor, ability):
        """Paid from the ABILITY's own pool (Invigorating Surge spends Static, not the Stormbringer's mana), the same
        check combat makes (Ability._has_resource)."""
        cost = ability.talented_cost(actor) if hasattr(ability, "talented_cost") else 0
        if hasattr(ability, "_has_resource"):
            return ability._has_resource(actor, cost)
        return True

    @staticmethod
    def _pool_name(rtype):
        from ui.screens.combat_screen import CombatScreen
        key = getattr(rtype, "value", rtype)
        return CombatScreen.RESOURCE_DISPLAY_NAMES.get(key, str(key).replace("_", " ").title())

    def _ability_cost_label(self, actor, ability, cost):
        """"19 Static", "53 Mana": the pool this ability really spends (Kyle, 23 Nov 2026: "invigorating surge is
        showing as mana when its static")."""
        rtype = ability._effective_resource_type(actor) if hasattr(ability, "_effective_resource_type") \
            else getattr(ability, "resource_type", None)
        return f"{int(cost)} {self._pool_name(rtype)}"

    def _resource_abbrev(self, actor):
        from combat.abilities import get_class_resource, ResourceType
        resource = get_class_resource(actor.char_class)
        return {
            ResourceType.MANA: "Mana",
            ResourceType.RAGE: "Rage",
            ResourceType.ENERGY: "Energy",
        }.get(resource, "")

    def _pick_caster(self, member):
        if member is self.selected_caster:
            return
        self.selected_caster = member
        self.selected_ability = None
        self.ability_scroll_offset = 0
        self.picking_target = False

    def _pick_ability(self, ability):
        actor = self.selected_caster
        target_type = getattr(ability, "target_type", "ally")
        # A dual-wielder's imbue asks which weapon first (ui/hand_picker.py).
        from ui.hand_picker import needs_hand_pick, HandPicker
        if needs_hand_pick(actor, ability):
            from config import SCREEN_WIDTH, SCREEN_HEIGHT
            self._hand_picker = HandPicker(actor, ability, SCREEN_WIDTH, SCREEN_HEIGHT)
            return

        if target_type == "self":
            self._cast(actor, ability, actor)
            return
        if target_type == "party":
            party = self.state_manager.get_party()
            self._cast(actor, ability, party.living_members())
            return

        party = self.state_manager.get_party()
        if getattr(ability, "effect_type", None) == "revive":
            # A res is aimed at the fallen, and is the only thing out here that can be.
            self.target_candidates = party.fallen_members()
            if not self.target_candidates:
                self._show_message("Nobody has fallen.", COLOR_RED)
                return
        else:
            self.target_candidates = party.living_members()
        if len(self.target_candidates) == 1:
            self._cast(actor, ability, self.target_candidates[0])
            return
        self.selected_ability = ability
        self.hovered_target = self.target_candidates[0]
        self.picking_target = True

    def _cast(self, actor, ability, target):
        # in_combat=False: this screen is overworld-only, so casts here
        # never start a cooldown - see Ability.use()'s in_combat docstring.
        success, message = actor.ability_book.get_ability(ability.ability_id).use(
            actor, target, in_combat=False)
        self._show_message(message, COLOR_GOLD if success else COLOR_RED)
        self.picking_target = False
        self.selected_ability = None

    def _show_message(self, text, color):
        self.message = text
        self.message_color = color
        self.message_timer = 3.0

    # ------------------------------------------------------------------
    # Input
    # ------------------------------------------------------------------

    def handle_event(self, event):
        picker = getattr(self, "_hand_picker", None)
        if picker is not None:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self._hand_picker = None
                return
            if event.type == pygame.MOUSEMOTION:
                self.mouse_pos = event.pos
                return
            if event.type == pygame.MOUSEBUTTONDOWN:
                answer = picker.click(event.pos)
                if answer in ("main", "off"):
                    self._hand_picker = None
                    from ui.hand_picker import cast_on_hand
                    cast_on_hand(picker.ability, answer, lambda: self._cast(picker.actor, picker.ability, picker.actor))
                elif answer == "cancel":
                    self._hand_picker = None
            return
        if event.type == pygame.KEYDOWN and event.key == pygame.K_TAB and not self.picking_target:
            keys = [k for k, _ in self.CATEGORIES]
            i = keys.index(getattr(self, "category", "all"))
            step = -1 if (event.mod & pygame.KMOD_SHIFT) else 1
            self._set_category(keys[(i + step) % len(keys)])
            return
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.picking_target:
                self.picking_target = False
            else:
                self._close()
            return

        if event.type == pygame.MOUSEWHEEL and not self.picking_target:
            castable = self._listed_abilities(self.selected_caster)
            max_offset = max(0, len(castable) - self.VISIBLE_ROWS)
            self.ability_scroll_offset = max(0, min(max_offset, self.ability_scroll_offset - event.y))
            return

        if event.type == pygame.MOUSEMOTION and self.picking_target:
            self.hovered_target = self._hit_test_target(event.pos)
            return

        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
            self.hovered_ability = None
            for rect, ability in self._ability_hover_rects:
                if rect.collidepoint(event.pos):
                    self.hovered_ability = ability
                    break
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.picking_target:
                target = self._hit_test_target(event.pos)
                if target is not None:
                    self._cast(self.selected_caster, self.selected_ability, target)
                    return
                # Click outside the target list cancels back to the ability list.
                self.picking_target = False
                return

            for rect, callback in self._roster_rects:
                if rect.collidepoint(event.pos):
                    callback()
                    return
            for rect, callback in self._ability_rects:
                if rect.collidepoint(event.pos):
                    callback()
                    return

    def _hit_test_target(self, pos):
        for combatant, rect in self._target_rects:
            if rect.collidepoint(pos):
                return combatant
        return None

    # ------------------------------------------------------------------
    # Update / render
    # ------------------------------------------------------------------

    def update(self, dt):
        # Cooldowns keep draining while this screen is open. They only ever drained in the overworld's update, which
        # doesn't run while Cast is up, so a heal cast here stayed locked until you left (Kyle, 21 Nov 2026: "healing
        # spells having that 1 sec CD out of combat means i cant heal up with them more than once").
        party = self.state_manager.get_party() if hasattr(self.state_manager, "get_party") else None
        for member in getattr(party, "members", None) or []:
            book = getattr(member, "ability_book", None)
            if book is not None and hasattr(book, "tick_all_cooldowns_seconds"):
                book.tick_all_cooldowns_seconds(dt)
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = None

    def _centered(self, text, center_x, y, size="normal"):
        font = (self.renderer.font_large if size == "large"
                else self.renderer.font_normal)
        return (center_x - font.size(text)[0] // 2, y)

    def render(self, screen):
        # the caster's own class painting under a veil (ui/backdrops.py; Kyle, 11 Dec 2026: the screen felt empty)
        from ui import backdrops as _bd
        actor = getattr(self, "selected_caster", None)
        _bd.fill(screen, _bd.class_bg(getattr(actor, "char_class", "")) if actor is not None else "menu_camp",
                 (22, 22, 30))

        title = "Cast"
        self.renderer.draw_text(
            screen, title, self._centered(title, SCREEN_WIDTH // 2, 30, size="large"),
            color=(200, 200, 100), size="large")

        self._render_roster(screen)
        self._render_abilities(screen)
        if self.picking_target:
            self._render_target_overlay(screen)

        if self.message:
            wrapped = self.renderer.wrap_text(self.message, self.ABILITY_WIDTH)
            msg_y = SCREEN_HEIGHT - 20 * len(wrapped) - 50
            for line in wrapped:
                self.renderer.draw_text(screen, line, (self.ABILITY_X, msg_y),
                                        font_size=18, color=self.message_color)
                msg_y += 22

        close_rect = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 40)
        self.renderer.draw_button(screen, close_rect, "Close (Esc)")
        self._roster_rects.append((close_rect, self._close))

        if getattr(self, "_hand_picker", None) is not None:
            self._hand_picker.render(screen, self.renderer, getattr(self, "mouse_pos", None))
        elif self.hovered_ability is not None and not self.picking_target:
            self._render_tooltip(screen, self.hovered_ability, self.mouse_pos)
        elif not self.picking_target:
            # A BUFF'S TOOLTIP (Kyle, 23 Nov 2026: "also let us hover over them to see remaining duration"): the same
            # box the combat screen and the Party screen's Buffs tab draw, with what it does and the time left.
            on_icon = False
            for rect, effect, member in getattr(self, "_effect_hits", ()):
                if rect.collidepoint(self.mouse_pos):
                    from ui.effect_tooltip import draw_effect_tooltip
                    draw_effect_tooltip(self.renderer, screen, effect, self.mouse_pos, holder=member)
                    on_icon = True
                    break
            # EVERYTHING ON THEM (Kyle, 3 Dec 2026: "should be able to hover over party members and see all buffs not
            # the +1 or +4"): hovering the card anywhere else lists every buff and debuff, the panel combat uses.
            if not on_icon:
                for rect, member, effects in getattr(self, "_card_hits", ()):
                    if rect.collidepoint(self.mouse_pos) and effects:
                        from ui.effect_tooltip import draw_holder_effects_panel
                        draw_holder_effects_panel(self.renderer, screen, member, effects, rect, side="right")
                        break

    def _render_tooltip(self, screen, ability, pos):
        """Hover tooltip for an ability. ONE implementation, in ui/ability_tooltip.py -
        this used to be a 40-line copy of the same box drawn in two other screens.
        """
        from ui.ability_tooltip import draw_ability_tooltip
        # the member doing the casting, so the estimate is off their gear
        draw_ability_tooltip(self.renderer, screen, ability, pos,
                             self.selected_caster or getattr(self.state_manager, "player", None))

    def _render_roster(self, screen):
        self._roster_rects = []
        self._effect_hits = []
        self._card_hits = []
        _panel = pygame.Rect(self.ROSTER_X, self.ROSTER_Y, self.ROSTER_WIDTH, self.ROSTER_HEIGHT)
        _shade = pygame.Surface(_panel.size, pygame.SRCALPHA)
        _shade.fill((12, 13, 20, 170))
        screen.blit(_shade, _panel.topleft)
        pygame.draw.rect(screen, (120, 105, 70), _panel, 2)
        self.renderer.draw_text(screen, "Party", (self.ROSTER_X + 10, self.HEADER_Y),
                                color=(200, 200, 100), size="large")

        party = self.state_manager.get_party()
        from combat.abilities import get_class_resource, ResourceType
        for i, member in enumerate(party.living_members()):
            row_y = self.ROSTER_Y + self.ROW_INSET + i * self.ROSTER_ROW_HEIGHT
            rect = pygame.Rect(self.ROSTER_X + self.ROW_INSET, row_y,
                               self.ROSTER_WIDTH - self.ROW_INSET * 2, self.ROSTER_ROW_HEIGHT - 6)

            is_selected = member is self.selected_caster
            pygame.draw.rect(screen, (40, 60, 90) if is_selected else (32, 32, 40), rect)
            pygame.draw.rect(screen, COLOR_GOLD if is_selected else (70, 70, 85), rect, 2 if is_selected else 1)

            text_x = rect.x + 10
            if self.icon_ui_helper:
                class_icon = self.icon_ui_helper.get_class_icon_surface(member.char_class, size=self.ICON_SIZE)
                if class_icon:
                    screen.blit(class_icon, (rect.x + 6, rect.y + 6))
                    text_x = rect.x + self.ICON_SIZE + 16

            self.renderer.draw_text(screen, member.name, (text_x, rect.y + 8),
                                    font_size=18, color=COLOR_WHITE)
            castable_count = len(self._castable_abilities(member))
            self.renderer.draw_text(screen, f"{castable_count} spells", (rect.right - 90, rect.y + 10),
                                    font_size=14, color=COLOR_GOLD)

            # Real HP bar - per Kyle's "see party members' HP" ask. Same
            # green/yellow/red thresholds as the combat screen's own
            # health bars, not a new invented color scheme, so this reads
            # consistently whether you're looking at it here or mid-fight.
            bar_x, bar_y = text_x, rect.y + 36
            bar_w, bar_h = rect.right - bar_x - 10, 12
            hp_pct = (member.current_health / member.health) if member.health else 0
            hp_pct = max(0.0, min(1.0, hp_pct))
            if hp_pct > 0.5:
                hp_color = (80, 200, 90)
            elif hp_pct > 0.25:
                hp_color = (220, 190, 60)
            else:
                hp_color = (210, 70, 70)
            pygame.draw.rect(screen, (20, 20, 24), (bar_x, bar_y, bar_w, bar_h))
            pygame.draw.rect(screen, hp_color, (bar_x, bar_y, int(bar_w * hp_pct), bar_h))
            pygame.draw.rect(screen, (80, 80, 90), (bar_x, bar_y, bar_w, bar_h), 1)
            # Inside the bar, not after it. This used to draw at
            # bar_x + bar_w + 6, and bar_w is itself (rect.right - bar_x - 10),
            # so the text started 4px PAST the panel's right edge and hung in
            # the gap between the two columns.
            hp_text = f"{member.display_health}/{round(member.health)}"
            hp_w = self.renderer._get_font(font_size=12).size(hp_text)[0]
            self.renderer.draw_text(screen, hp_text,
                                    (bar_x + bar_w - hp_w - 4, bar_y - 1),
                                    font_size=12, color=(235, 235, 240))

            # RESOURCE BARS, with their numbers (Kyle, 23 Nov 2026: "we should also indicate how much mana there is an
            # have a spot for secondary resources (rage/energy/static)"): the class's main pool, then its second one
            # (a Stormbringer's Static, a Rogue's combo points) when it has one, each labelled and coloured as in
            # combat.
            from combat.abilities import get_class_secondary_resource
            from ui.screens.combat_screen import CombatScreen
            res_y = bar_y + 15
            pools = [get_class_resource(member.char_class, member), get_class_secondary_resource(member.char_class)]
            colours = {ResourceType.MANA: (90, 130, 230), ResourceType.RAGE: (200, 70, 70),
                       ResourceType.ENERGY: (210, 200, 60)}
            for rtype in pools:
                if rtype is None or not hasattr(member, "get_resource"):
                    continue
                cur = member.get_resource(rtype)
                mx = member.get_resource_max(rtype)
                if not mx:
                    continue
                colour = colours.get(rtype) or CombatScreen.SECONDARY_RESOURCE_COLORS.get(
                    getattr(rtype, "value", rtype), (180, 180, 180))
                if getattr(rtype, "value", rtype) == "runes":
                    from ui.rune_pips import draw_rune_pips
                    draw_rune_pips(screen, member, pygame.Rect(bar_x, res_y, bar_w, 12))
                    res_y += 14
                    continue
                pct = max(0.0, min(1.0, cur / mx))
                pygame.draw.rect(screen, (20, 20, 24), (bar_x, res_y, bar_w, 12))
                pygame.draw.rect(screen, colour, (bar_x, res_y, int(bar_w * pct), 12))
                pygame.draw.rect(screen, (80, 80, 90), (bar_x, res_y, bar_w, 12), 1)
                # the row is 104 tall: name, health, two pools and the buffs fit with 14 a bar
                self.renderer.draw_text(screen, self._pool_name(rtype), (bar_x + 4, res_y - 1),
                                        font_size=11, color=(235, 235, 240))
                from combat.abilities import shows_combo_points, combo_points, COMBO_POINTS_MAX
                txt = (f"{combo_points(cur)}/{COMBO_POINTS_MAX}" if shows_combo_points(member.char_class, rtype)
                       else f"{max(0, round(cur))}/{round(mx)}")
                tw = self.renderer._get_font(font_size=11).size(txt)[0]
                self.renderer.draw_text(screen, txt, (bar_x + bar_w - tw - 4, res_y - 1),
                                        font_size=11, color=(235, 235, 240))
                res_y += 14

            # Active buffs/debuffs - per Kyle's ask. Filtered to BUFF/
            # DEBUFF only (StatusEffectMixin also tracks DOT/HOT ticks,
            # which aren't "buffs" a player is choosing to track here -
            # a DoT on a party member would be unusual/an edge case
            # anyway, but excluding it keeps this row reading as "status
            # effects", not internal combat bookkeeping). Uses the real
            # StatusEffect objects via _effects() (not get_effects_summary,
            # which strips down to (name, duration, effect_type) tuples
            # and loses icon_id) so real icons can render via
            # get_status_effect_icon_surface - falls back to that same
            # helper's own effect_type-based fallback icon for anything
            # without a real icon_id yet, so this never shows a blank gap.
            from combat.status_effects import EffectType, is_displayable_buff
            from combat.form_buff import shown_effects
            buffs = shown_effects(member)
            buff_y = res_y + 2
            BUFF_ICON_SIZE = 20
            if buffs:
                # The same square the combat and party screens draw (ui/effect_tooltip.draw_effect_icon): the
                # buff's own ability art, or the stand-in for its kind, with its coloured border and turns left.
                # This row used the old icon helper, whose fallback for anything without an icon_id was a plain
                # blue tile, so every buff here read as an empty blue box (Kyle, 23 Nov 2026: "icons bro").
                from ui.effect_tooltip import draw_effect_icon
                icon_x = text_x
                for effect in buffs[:6]:
                    icon_rect = pygame.Rect(icon_x, buff_y, BUFF_ICON_SIZE, BUFF_ICON_SIZE)
                    draw_effect_icon(self.renderer, screen, effect, icon_rect, show_count=False)
                    # hover it for what it does and how long it has left (Kyle, 23 Nov 2026)
                    self._effect_hits.append((icon_rect, effect, member))
                    icon_x += BUFF_ICON_SIZE + 4
                if len(buffs) > 6:
                    self.renderer.draw_text(screen, f"+{len(buffs) - 6}", (icon_x, buff_y + 2),
                                            font_size=12, color=(160, 210, 160))
            else:
                self.renderer.draw_text(screen, "No active buffs", (text_x, buff_y),
                                        font_size=13, color=(90, 90, 95))

            self._card_hits.append((rect, member, buffs))
            self._roster_rects.append((rect, lambda m=member: self._pick_caster(m)))

    def _render_tabs(self, screen, everything):
        """Category tabs across the top of the spell panel, each with its count; empty ones are dimmed."""
        counts = {"all": len(everything)}
        for a in everything:
            c = self._category_of(a)
            counts[c] = counts.get(c, 0) + 1
        font = self.renderer._get_font(font_size=16)
        x, y = self.ABILITY_X + self.ROW_INSET, self.ABILITY_Y + 6
        for key, label in self.CATEGORIES:
            n = counts.get(key, 0)
            text = f"{label} ({n})"
            w = font.size(text)[0] + 24
            rect = pygame.Rect(x, y, w, self.TAB_H - 10)
            active = key == self.category
            fill = (70, 64, 40) if active else (34, 34, 44)
            edge = (200, 180, 100) if active else (70, 70, 85)
            pygame.draw.rect(screen, fill, rect, border_radius=8)
            pygame.draw.rect(screen, edge, rect, 1, border_radius=8)
            tcol = (235, 220, 150) if active else ((200, 200, 210) if n else (100, 100, 110))
            self.renderer.draw_text(screen, text, (rect.x + 12, rect.y + (rect.h - font.get_height()) // 2),
                                    font_size=16, color=tcol)
            self._ability_rects.append((rect, lambda k=key: self._set_category(k)))
            x += w + 8
        hint = "Tab to switch"
        hw = font.size(hint)[0]
        self.renderer.draw_text(screen, hint, (self.ABILITY_X + self.ABILITY_WIDTH - hw - 14, y + 4),
                                font_size=16, color=(110, 110, 125))

    def _render_abilities(self, screen):
        self._ability_rects = []
        self._ability_hover_rects = []
        _panel = pygame.Rect(self.ABILITY_X, self.ABILITY_Y, self.ABILITY_WIDTH, self.ABILITY_HEIGHT)
        _shade = pygame.Surface(_panel.size, pygame.SRCALPHA)
        _shade.fill((12, 13, 20, 170))
        screen.blit(_shade, _panel.topleft)
        pygame.draw.rect(screen, (120, 105, 70), _panel, 2)

        actor = self.selected_caster
        if actor is None:
            self.renderer.draw_text(screen, "No party members available.",
                                    (self.ABILITY_X + 10, self.ABILITY_Y + 10),
                                    font_size=16, color=COLOR_DARK_GRAY)
            return

        everything = self._castable_abilities(actor)
        castable = self._listed_abilities(actor)
        self._render_tabs(screen, everything)
        list_y = self.ABILITY_Y + self.TAB_H

        header = f"{actor.name}'s Spells ({len(everything)})"
        if len(castable) > self.VISIBLE_ROWS:
            lo = self.ability_scroll_offset + 1
            hi = min(self.ability_scroll_offset + self.VISIBLE_ROWS, len(castable))
            header += f"  [{lo}-{hi}]"
        self.renderer.draw_text(screen, header, (self.ABILITY_X + 10, self.HEADER_Y),
                                color=(200, 200, 100), size="large")

        resource_label = self._resource_abbrev(actor)
        from combat.abilities import get_class_resource, ResourceType
        resource = get_class_resource(actor.char_class)
        pools = {
            ResourceType.MANA: actor.current_mana,
            ResourceType.RAGE: actor.current_rage,
            ResourceType.ENERGY: actor.current_energy,
        }
        current_resource = pools.get(resource)
        if current_resource is not None and resource_label:
            # Sits on the header's baseline, right-aligned to the panel.
            # Drawn with the font it is actually measured with - it used to
            # be measured with font_normal and drawn at font_size 16, so the
            # right-alignment was computed against the wrong width and the
            # text drifted over the panel's top border.
            pool_text = f"{round(current_resource)} {resource_label}"
            pool_w = self.renderer._get_font(font_size=18).size(pool_text)[0]
            self.renderer.draw_text(
                screen, pool_text,
                (self.ABILITY_X + self.ABILITY_WIDTH - 10 - pool_w, self.HEADER_Y + 12),
                font_size=18, color=(150, 190, 255))

        if everything and not castable:
            label = dict(self.CATEGORIES)[self.category]
            self.renderer.draw_text(screen, f"Nothing under {label} for {actor.name}.",
                                    (self.ABILITY_X + 16, list_y + 20), font_size=18, color=(170, 170, 180))
            return
        if not castable:
            # An empty list here is usually correct rather than broken: this
            # screen casts OUT of combat, so a class with no buffs or heals
            # yet (a level 1 Primalist has only attacks) genuinely has
            # nothing to show. Saying only "Nothing castable." reads like a
            # bug, so say why.
            self.renderer.draw_text(
                screen, f"{actor.name} has no out-of-combat spells yet.",
                (self.ABILITY_X + 16, self.ABILITY_Y + 20), font_size=18,
                color=(170, 170, 180))
            self.renderer.draw_text(
                screen, "Buffs, heals and summons appear here as they are learned."
                        " Attacks are used in combat.",
                (self.ABILITY_X + 16, self.ABILITY_Y + 48), font_size=15,
                color=COLOR_DARK_GRAY)
            return

        max_offset = max(0, len(castable) - self.VISIBLE_ROWS)
        self.ability_scroll_offset = max(0, min(max_offset, self.ability_scroll_offset))
        visible = castable[self.ability_scroll_offset:self.ability_scroll_offset + self.VISIBLE_ROWS]

        for i, ability in enumerate(visible):
            row_y = list_y + self.ROW_INSET + i * self.ABILITY_ROW_HEIGHT
            rect = pygame.Rect(self.ABILITY_X + self.ROW_INSET, row_y,
                               self.ABILITY_WIDTH - self.ROW_INSET * 2,
                               self.ABILITY_ROW_HEIGHT - 4)

            affordable = self._can_afford(actor, ability)
            color = COLOR_WHITE if affordable else COLOR_DARK_GRAY
            pygame.draw.rect(screen, (32, 32, 40), rect)
            pygame.draw.rect(screen, (70, 70, 85), rect, 1)

            icon_pad = 8
            if self.icon_ui_helper:
                surface = self.icon_ui_helper.get_ability_icon_surface(ability, size=self.ICON_SIZE)
                if surface:
                    screen.blit(surface, (rect.x + icon_pad, rect.y + icon_pad))
            text_x = rect.x + self.ICON_SIZE + icon_pad * 2

            self.renderer.draw_text(screen, ability.name, (text_x, rect.y + 6),
                                    font_size=18, color=color)

            cost = ability.talented_cost(actor) if hasattr(ability, "talented_cost") else 0
            if cost:
                cost_color = (150, 150, 160) if affordable else (140, 90, 90)
                self.renderer.draw_text(screen, self._ability_cost_label(actor, ability, cost),
                                        (text_x, rect.y + 28),
                                        font_size=14, color=cost_color)

            self._ability_rects.append((rect, lambda a=ability: self._pick_ability(a)))
            self._ability_hover_rects.append((rect, ability))

    def _render_target_overlay(self, screen):
        """Small floating target list, centered over the ability panel -
        a short-lived overlay rather than a full 3rd screen, since picking
        a target is a quick follow-up choice, not real navigation."""
        self._target_rects = []
        overlay_w, overlay_h = 300, 60 + 44 * min(len(self.target_candidates), 8)
        overlay_x = self.ABILITY_X + (self.ABILITY_WIDTH - overlay_w) // 2
        overlay_y = self.ABILITY_Y + (self.ABILITY_HEIGHT - overlay_h) // 2

        pygame.draw.rect(screen, (18, 18, 26), (overlay_x, overlay_y, overlay_w, overlay_h))
        pygame.draw.rect(screen, COLOR_GOLD, (overlay_x, overlay_y, overlay_w, overlay_h), 2)

        title = f"Target for {self.selected_ability.name}"
        self.renderer.draw_text(screen, title, (overlay_x + 10, overlay_y + 10),
                                font_size=16, color=COLOR_GOLD)

        for i, member in enumerate(self.target_candidates):
            rect = pygame.Rect(overlay_x + 10, overlay_y + 44 + i * 44, overlay_w - 20, 38)
            is_hovered = member is self.hovered_target
            pygame.draw.rect(screen, (28, 40, 28), rect)
            pygame.draw.rect(screen, COLOR_GOLD if is_hovered else COLOR_GREEN, rect, 2 if is_hovered else 1)
            color = COLOR_GOLD if is_hovered else COLOR_GREEN
            self.renderer.draw_text(screen, member.name, (rect.x + 10, rect.y + 8),
                                    font_size=16, color=color)
            self._target_rects.append((member, rect))
