"""
Combat screen Phase 4. Redesigned UI with larger hotbar, better text, and combat flow.
"""
import pygame
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_PADDING,
    COLOR_WHITE, COLOR_DARK_GRAY, COLOR_RED, COLOR_GREEN, COLOR_BLUE, COLOR_GOLD, COLOR_YELLOW
)
from core.game_states import GameState
from ui.sprite_loader import get_creature_sprite
from ui import kit
from combat.combat_engine import CombatEngine
from combat.status_effects import EffectType, is_displayable_buff
from ui.screens.base_screen import BaseScreen


from ui.coin_format import format_coins




def threat_colour(pct):
    """WoW's threat colours: grey-white well clear, yellow from 80%, orange from 95%, red at 100% and over."""
    if pct >= 100:
        return (255, 90, 80)
    if pct >= 95:
        return (255, 150, 60)
    if pct >= 80:
        return (255, 210, 80)
    return (185, 185, 200)

class _ConsumableTip:
    """A hotbar consumable seen through the ability tooltip (ui/ability_tooltip.py reads get_tooltip_lines). The
    slot shows only the icon and the count, so the hover is where its name and what it does live."""

    def __init__(self, consumable, actor=None):
        self.consumable, self.actor = consumable, actor

    def get_tooltip_lines(self, caster=None):
        c = self.consumable
        lines = [c.name, f"{c.quantity} in your bags"]
        import math
        cd = math.ceil(getattr(self.actor, "consumable_cooldown", 0) or 0)
        if cd > 0:
            lines.append(f"Ready in {cd} turn{'s' if cd != 1 else ''}")
        if getattr(c, "description", ""):
            lines.append(c.description)
        return lines

class CombatScreen(BaseScreen):
    """Combat screen with redesigned UI layout."""
    
    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.combat_engine = None
        self.combat_background = None  # scaled Surface, set in _init_combat()
        self.message_log = []
        # SCROLLING THE LOG (Kyle, 16 Nov 2026: "the ability to scroll up in combat log! I just got one-shot and i
        # wanna know why"). log_scroll is how many lines up from the newest the view sits; 0 follows the fight.
        # On the result screen, L (or the button under the panel) puts the panel away so the log can be read.
        self.log_scroll = 0
        self._log_rect = None
        self._log_max_scroll = 0
        self.result_log_view = False
        self._result_log_button = None
        self.selected_target = "enemy"  # "enemy" or "self"
        self.hotbar_positions = []  # Rects for hotbar buttons
        self.extra_slot_positions = []  # Rects for click-only extra ability slots
        self._init_hotbar_positions()
        self.stance_positions = {}  # stance_id -> Rect, Warrior-only selector
        self._init_stance_positions()
        # THE TOTEM BAR (Kyle, 30 Nov 2026: "we need a shaman totem UI"): one slot per element in the stance column,
        # which a Shaman never uses. element -> Rect. _totem_picker is (element, [(Rect, totem_id)]) while open.
        self.totem_positions = {}
        self._totem_picker = None
        self._init_totem_positions()
        # Main Hand or Off Hand, asked when a dual-wielder casts an imbue (ui/hand_picker.py)
        self._hand_picker = None
        self.action_positions = {}  # Attack/Pass/Flee - always available, every class
        self._init_action_positions()

        # Manual targeting mode. When a hotbar slot is clicked, we enter
        # targeting mode and let the player pick who the ability lands on.
        self.targeting_mode = None  # (ability_id, slot_index, ability, actor) while active
        self.targeting_valid_targets = []  # all valid recipients for this ability
        self.targeting_hovered = None  # which recipient is under the mouse now
        self._effect_hits = []         # (rect, effect, holder) for everything drawn this frame
        self.hovered_effect = None

        # Real hover-tooltip state for hotbar abilities (Kyle's ask: hover
        # a hotbar slot mid-combat to see its real pre-modifier info, same
        # as cast_screen.py's tooltip - built off the same shared
        # Ability.get_tooltip_lines() so the wording/numbers are identical
        # wherever they're shown). hovered_ability is the real Ability
        # under the mouse right now (or None); consumables don't get a
        # tooltip here (Consumable has no get_tooltip_lines - only real
        # abilities do).
        self.hovered_ability = None
        self.mouse_pos = (0, 0)
    
    #: Hotbar geometry. Promoted out of _init_hotbar_positions because the enemy strip has to
    #: know where the hotbar starts in order to not push the combat log underneath it, and two
    #: copies of "where the hotbar is" is exactly the kind of split that rots the moment one of
    #: them changes.
    #: 58, from 80, to fit a third row (Ctrl+1-0, 3 Dec 2026) in about the room two took
    HOTBAR_BUTTON_SIZE = 58
    HOTBAR_SPACING = HOTBAR_BUTTON_SIZE + 5
    HOTBAR_X_START = 40

    @classmethod
    def _hotbar_top(cls):
        """Topmost pixel the hotbar occupies - the ceiling everything above it has to live under."""
        return SCREEN_HEIGHT - cls.HOTBAR_BUTTON_SIZE - 40 - 2 * cls.HOTBAR_SPACING

    def _init_hotbar_positions(self):
        """Calculate hotbar button positions (2 rows of 10, larger buttons),
        plus a block of click-only "extra slot" buttons filling the dead
        space that used to sit empty between the last hotbar column and the
        stance buttons on the right (Kyle's screenshot: real wasted real
        estate in the hotbar panel). Extra slots get 2 rows x 4 cols - same
        button size as the hotbar so it reads as one continuous bar, not a
        bolted-on second widget."""
        HOTBAR_BUTTON_SIZE = self.HOTBAR_BUTTON_SIZE
        HOTBAR_SPACING = self.HOTBAR_SPACING
        HOTBAR_X_START = self.HOTBAR_X_START

        # Row 1 (bottom)
        hotbar_y1 = SCREEN_HEIGHT - HOTBAR_BUTTON_SIZE - 40
        for i in range(10):
            rect = pygame.Rect(
                HOTBAR_X_START + (i * HOTBAR_SPACING),
                hotbar_y1,
                HOTBAR_BUTTON_SIZE,
                HOTBAR_BUTTON_SIZE
            )
            self.hotbar_positions.append(rect)
        
        # Row 2 (above row 1)
        hotbar_y2 = hotbar_y1 - HOTBAR_SPACING
        for i in range(10):
            rect = pygame.Rect(
                HOTBAR_X_START + (i * HOTBAR_SPACING),
                hotbar_y2,
                HOTBAR_BUTTON_SIZE,
                HOTBAR_BUTTON_SIZE
            )
            self.hotbar_positions.append(rect)

        # Row 3 (top): Ctrl+1-0
        hotbar_y3 = hotbar_y2 - HOTBAR_SPACING
        for i in range(10):
            self.hotbar_positions.append(pygame.Rect(HOTBAR_X_START + (i * HOTBAR_SPACING), hotbar_y3,
                                                     HOTBAR_BUTTON_SIZE, HOTBAR_BUTTON_SIZE))

        # Extra (click-only) slots. Sit in the gap between the last hotbar
        # column (right edge ~885) and the stance buttons (left edge
        # ~1100) - real available width there is ~215px, room for 2
        # columns of 80px buttons with a small gap either side.
        EXTRA_X_START = HOTBAR_X_START + 10 * HOTBAR_SPACING + 20
        self.extra_slot_positions = []
        # ALL EIGHT (Kyle, 3 Dec 2026, of the skills screen's second row of extras: "i never understood the second row
        # here, its not in combat?"). Combat drew 2 x 2 of the 8; with 58px buttons all 8 fit, 2 rows of 4, the
        # same shape as the skills screen.
        for row in range(2):
            y = hotbar_y2 if row == 0 else hotbar_y1      # top row first, as the skills screen lays them out
            for col in range(4):
                rect = pygame.Rect(
                    EXTRA_X_START + col * HOTBAR_SPACING,
                    y,
                    HOTBAR_BUTTON_SIZE,
                    HOTBAR_BUTTON_SIZE
                )
                self.extra_slot_positions.append(rect)

    #: ALWAYS-AVAILABLE COMBAT ACTIONS, and why they are not hotbar slots.
    #:
    #: Kyle's friend, 2 Nov 2026: "Had to close the game couldn't do anything in combat. Had bear
    #: form but took regular attack off my bar." The hotbar is a convenience the player rearranges
    #: freely; it must never be the only route to a legal action. Attack is also the game's only
    #: rage-generating action, so dragging it off the bar removed a Bear-form druid's entire
    #: economy - and Flee and Pass existed in the engine (CombatAction.FLEE, execute_defend) with
    #: no UI at all, so there was no exit either.
    #:
    #: These sit in the 40px strip BELOW the hotbar row, the one piece of screen nothing else
    #: claims. The right-hand column is not usable for this: the stance buttons own y>=536 there,
    #: and a full party's cards are centred and span x=16..1264, so anything parked at x=1100
    #: above the stances lands under a party card the moment the party is full.
    ACTION_BTN_W = 110
    ACTION_BTN_H = 26
    ACTION_BTN_GAP = 8

    def _init_action_positions(self):
        """Attack / Pass / Flee, laid out left to right under the hotbar.

        Sat 2px off the bottom edge rather than 6: the hotbar panel's own
        bottom border runs at y~690, and a taller button started on top of
        it, drawing the row as if it were clipping the panel.
        """
        y = SCREEN_HEIGHT - self.ACTION_BTN_H - 2
        self.action_positions = {}
        for i, action in enumerate(("attack", "pass", "flee")):
            self.action_positions[action] = pygame.Rect(
                self.HOTBAR_X_START + i * (self.ACTION_BTN_W + self.ACTION_BTN_GAP),
                y, self.ACTION_BTN_W, self.ACTION_BTN_H,
            )

    #: Keybinds for the three, so a player who never finds the buttons still has a way out.
    ACTION_KEYS = {pygame.K_a: "attack", pygame.K_s: "pass", pygame.K_f: "flee"}
    ACTION_LABELS = {"attack": "Attack [A]", "pass": "Pass [S]", "flee": "Flee [F]"}

    def _do_action(self, action):
        """Run one of the always-available actions for whoever is acting."""
        actor = self._acting_member()
        if actor is None:
            self.message_log.append("It's not your party's turn!")
            return

        if getattr(self.combat_engine, "_coop_mirror", False):
            # a friend's fight: Attack and Pass go to the host; only the host can lead a retreat
            if action == "flee":
                self.message_log.append("Only the player whose fight this is can lead a retreat.")
                return
            self._coop_mirror_send(action)
            return

        if action == "flee":
            fled, msg = self.combat_engine.execute_flee(actor)
            self.message_log.append(msg)
            return

        if action == "pass":
            self.combat_engine.execute_defend(actor)
            self.message_log.append(f"{actor.name} waits.")
            return

        basic = actor.get_basic_attack_id() if hasattr(actor, "get_basic_attack_id") else None
        if not basic:
            self.message_log.append(f"{actor.name} has no basic attack!")
            return
        target = self.combat_engine.default_target_for(actor)
        if target is None:
            self.message_log.append("Nothing to attack!")
            return
        ok, msg = self.combat_engine.execute_ability(actor, basic, target)
        self.message_log.append(msg)

    def _draw_action_buttons(self, screen):
        """Always drawn, for every class, every turn - that is the point."""
        actor = self._acting_member()
        enabled = actor is not None
        for action, rect in self.action_positions.items():
            if action == "flee":
                bg, border = ((50, 30, 30), (200, 120, 120)) if enabled else ((22, 18, 18), (70, 50, 50))
            else:
                bg, border = ((30, 34, 44), COLOR_WHITE) if enabled else ((20, 20, 24), (70, 70, 70))
            pygame.draw.rect(screen, bg, rect)
            pygame.draw.rect(screen, border, rect, 1)
            label = self.ACTION_LABELS[action]
            tw = self.renderer.font_small.size(label)[0]
            self.renderer.draw_text(
                screen, label,
                (rect.centerx - tw // 2, rect.y + 6),
                size="small",
                color=COLOR_WHITE if enabled else (110, 110, 110),
            )

    def _init_stance_positions(self):
        """Three stacked buttons on the right edge, clear of the hotbar
        (which only spans x=40 to ~890) and the enemy/log area above it.
        Rendered/clickable only when the acting character actually has a
        stance (see _draw_stance_selector) - built once here regardless,
        same as hotbar_positions, since layout math doesn't depend on who's
        acting."""
        from combat.stances import STANCES
        BTN_W, BTN_H = 150, 40
        x = SCREEN_WIDTH - BTN_W - 30
        y0 = SCREEN_HEIGHT - (BTN_H + 8) * len(STANCES) - 40
        for i, stance_id in enumerate(STANCES.keys()):
            self.stance_positions[stance_id] = pygame.Rect(
                x, y0 + i * (BTN_H + 8), BTN_W, BTN_H
            )
    
    def _init_totem_positions(self):
        """Four stacked slots, Earth to Air, in the stance column on the right edge."""
        from combat.totems import ELEMENTS
        BTN_W, BTN_H, GAP = 150, 36, 6
        x = SCREEN_WIDTH - BTN_W - 30
        y0 = SCREEN_HEIGHT - (BTN_H + GAP) * len(ELEMENTS) - 34
        for i, element in enumerate(ELEMENTS):
            self.totem_positions[element] = pygame.Rect(x, y0 + i * (BTN_H + GAP), BTN_W, BTN_H)

    @staticmethod
    def _has_totems(actor):
        return actor is not None and getattr(actor, "char_class", None) == "Shaman" and hasattr(actor, "totem_loadout")

    def _learned_totems(self, actor, element):
        from combat.totems import totems_for_element
        out = []
        for tid in totems_for_element(element):
            ab = actor.ability_book.get_ability(tid) if hasattr(actor, "ability_book") else None
            if ab is not None and getattr(ab, "is_learned", False):
                out.append((tid, ab))
        return out

    def _open_totem_picker(self, actor, element):
        """The element's learned totems, listed to the left of its slot. Picking one sets the slot (no turn spent)."""
        rect = self.totem_positions[element]
        options = self._learned_totems(actor, element)
        if not options:
            from combat.totems import ELEMENT_LABELS
            self.message_log.append(f"{actor.name} knows no {ELEMENT_LABELS[element]} totems yet.")
            self._totem_picker = None
            return
        W, H = 210, 30
        rows = []
        top = min(rect.bottom - H * len(options), SCREEN_HEIGHT - 10 - H * len(options))
        for i, (tid, _ab) in enumerate(options):
            rows.append((pygame.Rect(rect.left - W - 6, top + i * H, W, H), tid))
        self._totem_picker = (element, rows)

    def _click_totem_bar(self, actor, pos, button):
        """True if the click landed on the totem bar or its picker. Left click casts the slot's totem (the normal
        targeting flow, so it costs the turn like any cast); right click opens the picker."""
        if self._totem_picker is not None:
            element, rows = self._totem_picker
            for rect, tid in rows:
                if rect.collidepoint(pos):
                    ok, _msg = actor.set_totem(tid)
                    ab = actor.ability_book.get_ability(tid)
                    if ok and ab is not None:
                        self.message_log.append(f"{actor.name}'s {element} slot: {ab.name}.")
                    self._totem_picker = None
                    return True
            self._totem_picker = None
            if not any(r.collidepoint(pos) for r in self.totem_positions.values()):
                return False
        for element, rect in self.totem_positions.items():
            if not rect.collidepoint(pos):
                continue
            tid = actor.totem_loadout.get(element)
            if button == 3 or not tid:
                self._open_totem_picker(actor, element)
                return True
            ab = actor.ability_book.get_ability(tid)
            if ab is None:
                return True
            self._enter_targeting_mode(tid, f"totem:{element}", ab, actor)
            return True
        return False

    def _draw_totem_bar(self, screen, actor):
        """Each element's slot: the totem down right now and its turns left, or the slotted one waiting to be cast."""
        if not self._has_totems(actor):
            return
        from combat.totems import ELEMENT_COLORS, ELEMENT_LABELS
        active = getattr(actor, "active_totems", {}) or {}
        for element, rect in self.totem_positions.items():
            colour = ELEMENT_COLORS[element]
            down = active.get(element)
            tid = down["id"] if down else actor.totem_loadout.get(element)
            ab = actor.ability_book.get_ability(tid) if tid else None
            bg = tuple(int(c * 0.35) for c in colour) if down else (24, 24, 30)
            pygame.draw.rect(screen, bg, rect, border_radius=3)
            pygame.draw.rect(screen, colour if down else (90, 90, 100), rect, 2 if down else 1, border_radius=3)
            pygame.draw.rect(screen, colour, (rect.x, rect.y, 5, rect.h), border_top_left_radius=3,
                             border_bottom_left_radius=3)
            x = rect.x + 9
            if ab is not None:
                icon = self._ability_icon(ab, rect.h - 8)
                if icon is not None:
                    screen.blit(icon, (x, rect.y + 4))
                    x += rect.h - 4
            name = ab.name.replace(" Totem", "") if ab is not None else f"{ELEMENT_LABELS[element]}: none"
            self.renderer.draw_text(screen, name[:16], (x, rect.y + 3), font_size=13,
                                    color=COLOR_WHITE if ab is not None else (130, 130, 140))
            if down:
                sub, sub_col = f"{down['turns']} turn{'s' if down['turns'] != 1 else ''} left", COLOR_GOLD
            elif ab is not None and not ab.is_available():
                sub, sub_col = f"cooldown {ab.turns_remaining}", COLOR_RED
            elif ab is not None:
                sub, sub_col = "click to drop", (150, 200, 150)
            else:
                sub, sub_col = "right-click to choose", (130, 130, 140)
            self.renderer.draw_text(screen, sub, (x, rect.y + 19), font_size=11, color=sub_col)
        if self._totem_picker is not None:
            element, rows = self._totem_picker
            colour = ELEMENT_COLORS[element]
            for rect, tid in rows:
                ab = actor.ability_book.get_ability(tid)
                chosen = actor.totem_loadout.get(element) == tid
                pygame.draw.rect(screen, (50, 42, 18) if chosen else (22, 22, 30), rect)
                pygame.draw.rect(screen, COLOR_GOLD if chosen else colour, rect, 1)
                icon = self._ability_icon(ab, rect.h - 6) if ab is not None else None
                tx = rect.x + 6
                if icon is not None:
                    screen.blit(icon, (tx, rect.y + 3))
                    tx += rect.h
                self.renderer.draw_text(screen, ab.name if ab is not None else tid, (tx, rect.y + 7), font_size=13,
                                        color=COLOR_GOLD if chosen else COLOR_WHITE)

    #: how long one painting takes to turn into the next, in milliseconds
    SCENE_FADE = 1400

    def _draw_backdrop(self, screen):
        """Behind everybody: the painting, and whatever's coming down out of the sky there (world/daylight.py), except where a boss has a painting of its own."""
        screen.blit(self._backdrop(), (0, 0))
        zm = getattr(self.state_manager, "zone_manager", None)
        if zm is not None and zm.current_zone and not getattr(self.combat_engine, "backdrop", None):
            from ui.sky_light import falling
            falling(screen, zm.current_zone.name, pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))

    def _backdrop(self):
        """What to draw behind the fight this frame: wherever it is, or what the boss has turned it into (RaidBoss.SCENES), fading from the one to the other."""
        want = getattr(self.combat_engine, "backdrop", None)
        was = getattr(self, "_scene", None)
        if was is None or was["home"] is not self.combat_background:                         # a new fight, or a new place
            was = self._scene = {"home": self.combat_background, "name": None, "now": self.combat_background, "old": None, "at": 0}
        if want != was["name"]:
            from ui.combat_background_loader import get_scene
            new = (get_scene(want, (SCREEN_WIDTH, SCREEN_HEIGHT)) if want else None) or self.combat_background
            fresh = was["name"] is None and self.combat_engine is not was.get("engine")       # it opens on its own painting, with nothing to fade from
            was.update(name=want, old=None if fresh else self._backdrop_now(was), now=new, at=pygame.time.get_ticks())
        was["engine"] = self.combat_engine
        return self._backdrop_now(was)

    def _backdrop_now(self, scene):
        if scene["old"] is None:
            return scene["now"]
        k = (pygame.time.get_ticks() - scene["at"]) / self.SCENE_FADE
        if k >= 1:
            scene["old"] = None
            return scene["now"]
        out = scene["old"].copy()
        top = scene["now"].copy()
        top.set_alpha(int(255 * k * k * (3 - 2 * k)))
        out.blit(top, (0, 0))
        return out

    def _resolve_background(self):
        """The combat backdrop for wherever the fight is (sets self.combat_background); returns the zone key."""
        self.combat_background = None
        self._scene = None
        zone_manager = getattr(self.state_manager, "zone_manager", None)
        combat_zone_key = None
        if zone_manager and zone_manager.current_zone:
            from ui.combat_background_loader import get_background_for_zone
            is_cave = zone_manager.is_in_cave()
            zone_name = zone_manager.current_zone.name
            # get_location_name() returns the SUBZONE when the player is
            # standing in one and the zone name otherwise, which is exactly
            # the "where is this fight" the loader wants. Without it every
            # subzone inherited its parent zone's backdrop - Kyle, 7 Nov:
            # "Slug fens (water) shouldnt look like a desert!"
            place = zone_manager.get_location_name() or zone_name
            self.combat_background = get_background_for_zone(
                zone_name, is_cave=is_cave, size=(SCREEN_WIDTH, SCREEN_HEIGHT),
                subzone_name=None if place == zone_name else place)
            from ui.sky_light import dress
            self.combat_background = dress(self.combat_background, zone_name)          # the hour, and the weather
            # Same slug normalization every other NPC/quest lookup uses
            # (VendorManager._zone_key, race_registry.get_zone_default_race)
            # - current_zone.name is already the RIGHT specific location
            # whether it's an open zone or a cave (is_in_cave() checks
            # this exact name against the cave-name set), so no separate
            # "which cave am I in" lookup is needed here.
            combat_zone_key = zone_name.lower().replace(" ", "_").replace("'", "")

        return combat_zone_key

    def _init_combat(self):
        """Initialize combat when entering screen."""
        # A hover from the last fight isn't a hover in this one: its tooltip stayed up over the new bar until the
        # mouse moved (found 18 Nov 2026 by tools/qa_hotbar_icons.py).
        self.hovered_ability = None
        # Always create a fresh combat engine (fixes instant loss on new fight bug)
        player = self.state_manager.player
        enemy = self.state_manager.current_enemy
        party = self.state_manager.get_party()
        enemies = getattr(self.state_manager, "current_enemies", None) or [enemy]

        # Resolve a combat background for wherever the fight is actually
        # happening. Zone name comes from the live ZoneManager the overworld
        # owns - is_in_cave() picks the cave-name lookup the same way
        # TilemapRenderer._biome_for() already does, so the combat backdrop
        # always agrees with whatever biome the overworld tiles were showing
        # right before the fight triggered. Best-effort: None here just
        # means render() falls back to its existing flat background.
        combat_zone_key = self._resolve_background()
        # CO-OP: a pack a group mate pulled in another part of our dungeon run counts where it stood, so a quest tied
        # to that part gets its kills (coop/dungeon.py; "NEVER punish group questing")
        _pulled = self.state_manager.__dict__.pop("coop_fight_zone", None)
        self._coop_pulled_zone = _pulled
        if _pulled:
            combat_zone_key = str(_pulled).lower().replace(" ", "_").replace("'", "")
        # CO-OP: grouped friends who answered the call fight in this party (coop/fight.py)
        _h = self._coop_host()
        _coop_names = []
        if _h is not None and _h.engine is None and getattr(self, "_coop_gather_done", False):
            try:
                from coop.group import get_groups
                _coop_names = _h.assemble(party, get_groups().leader())
            except Exception as exc:                            # noqa: BLE001
                print(f"co-op fight: couldn't add the group: {exc}")
        from combat import autoplay
        autoplay.get_ready(party)                       # whoever's on Auto-Battle has put their own stances and blessings up
        self.combat_engine = CombatEngine(player, enemy, party=party,
                                          enemies=enemies, zone=combat_zone_key)  # loot_dropped resets to None here
        self.combat_engine.loot_window = _h is None     # and to pick up what dropped (ui/victory_window.py)
        from combat import fight_meter
        fight_meter.start(self.combat_engine)       # who did what, for the window at the end
        self.combat_engine.asks_player = True       # there's a player here to answer a boss's question (_render_choice)
        if _h is not None and _h.engine is None:
            _h.engine = self.combat_engine
            self._coop_fights().screen = self
            try:
                _h.send_roster()
            except Exception as exc:                            # noqa: BLE001
                print(f"co-op roster: {exc}")
        self.message_log = []  # Clear old messages
        self.log_scroll = 0
        self.result_log_view = False
        if getattr(self, "_log_viewer", None) is not None:
            self._log_viewer.close()

        foes = enemy.name if len(enemies) <= 1 else f"{len(enemies)} enemies ({', '.join(e.name for e in enemies)})"
        if _coop_names:
            self.message_log.append(f"{' and '.join(_coop_names)} join{'s' if len(_coop_names) == 1 else ''} "
                                    f"the fight.")
        _synced = [m.name for m in party.members if getattr(m, "_coop_synced", False)]
        if _synced and _h is not None and _h.sync_cap:
            # level sync (coop/levelsync.py); the friends see this line too, in the log their snapshots carry
            _who = _synced[0] if len(_synced) == 1 else f"{', '.join(_synced[:-1])} and {_synced[-1]}"
            self.message_log.append(f"Level sync: {_who} {'fights' if len(_synced) == 1 else 'fight'} at level "
                                    f"{_h.sync_cap}, the group leader's level. Rewards are at your real level.")
        if len(party.members) > 1:
            self.message_log.append(
                f"Combat started: {len(party.members)} party members vs {foes}!")
        else:
            self.message_log.append(f"Combat started: {player.name} vs {foes}!")
        # A TESTING SWITCH THAT'S STILL ON says so in every fight (Kyle, 27 Dec 2026: "why is salt lash one-shotting things at lvl1"): it's kept outside the characters, so it's on for a new one too
        from world import testing as _testing
        if _testing.on("one_hit"):
            self.message_log.append("One-hit kills is on. You can turn it off in the Testing menu (F10).")
        # the next wave of a scripted quest fight comes in with its line (world/quest_fights.py)
        wave_line = getattr(self, "_wave_line", None)
        if wave_line:
            self.message_log.append(wave_line)
            self._wave_line = None
        self.message_log.append("---")
        
        # Auto-slot abilities if the hotbar is completely empty (first
        # encounter, or a save from before autofill existed).
        #
        # Uses get_learned_abilities() rather than get_all_abilities() - the
        # latter returns the whole class kit regardless of level, so this
        # would happily slot a level 30 ability onto a level 1 character's
        # bar, where it would then refuse to fire. Character._autofill_hotbar()
        # normally handles this already; this stays as a safety net for old
        # saves.
        if all(slot is None for slot in player.hotbar):
            abilities = (player.get_learned_abilities()
                         if hasattr(player, "get_learned_abilities")
                         else player.ability_book.get_all_abilities())
            for i, ability in enumerate(abilities[:10]):
                player.hotbar[i] = ability.ability_id
            self.message_log.append("Auto-slotted abilities! Edit them on the Skills screen.")
        
        # Reset overworld movement keys (prevent continued movement in combat)
        overworld = self.state_manager.states.get(GameState.OVERWORLD)
        if hasattr(overworld, 'keys_pressed'):
            self.state_manager.states[GameState.OVERWORLD].keys_pressed = {
                'W': False, 'S': False, 'A': False, 'D': False
            }
    
    def handle_event(self, event):
        """Handle input."""
        # A FRIEND'S FIGHT (coop/mirror.py): the screen is the mirror, and nothing here builds a fight of its own
        _g = self._coop_guest()
        if _g is not None and self.combat_engine is not _g.mirror:
            return
        # ALWAYS reinitialize combat on entry (fresh engine each time)
        if self.combat_engine is None or not hasattr(self.combat_engine, 'is_active'):
            if self._coop_gathering():
                return
            self._init_combat()
        # CO-OP: a Need/Greed roll's buttons (ui/coop_rolls.py)
        if self.__dict__.get("_coop_rframes") is not None and self._coop_rframes.handle_event(event):
            return
        
        # A boss asking the party to choose somebody (combat/encounters/base.ask): it owns the input until it's answered
        if self._encounter_choice() is not None:
            self._choice_event(event)
            return

        # The weapon question, while it's open, owns the input.
        if self._hand_picker is not None:
            picker = self._hand_picker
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
                    cast_on_hand(picker.ability, answer,
                                 lambda: self._execute_ability(picker.actor, getattr(picker.ability, "bar_id", picker.ability.ability_id), picker.actor))
                elif answer == "cancel":
                    self._hand_picker = None
            return

        # Targeting mode takes precedence - mouse clicks and ESC apply to targeting
        if self.targeting_mode:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.targeting_mode = None
                self.targeting_valid_targets = []
                self.targeting_hovered = None
                self.message_log.append("Targeting cancelled.")
                return
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.targeting_hovered:
                    ability_id, slot_index, ability, actor = self.targeting_mode
                    self._execute_ability(actor, ability_id, self.targeting_hovered)
                return
            # Track which target is hovered
            if event.type == pygame.MOUSEMOTION:
                self.mouse_pos = event.pos      # effect tooltips work while choosing a target too
                self.targeting_hovered = self._get_hovered_target(event.pos)
            return
        
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
            self.hovered_ability = None
            # HOVER THE BAR THAT IS ACTUALLY DRAWN. Kyle, 2026-10-31: "When it is an allies'
            # turn, i can ONLY hover over the spells that I currently have on my hotbar. So if i
            # hover over heal (slot 3) nothing gets pulled up as I dont have it on my shaman's
            # bar." The render loop draws _acting_member()'s hotbar; this read
            # state_manager.player's. Two different characters indexed by the same slot number,
            # so on an ally's turn the button said "Heal" and the tooltip said "Healing Wave" -
            # the player's own slot 1 - or said nothing at all where the player's bar was empty.
            # One actor, asked the same way in both places.
            actor = self._acting_member() or self.state_manager.player
            from entities.consumable import NOT_IN_A_FIGHT, Consumable
            # The click-only extra slots are hovered too - they are drawn from the same actor's
            # extra_slots and had no hover handling at all, so an ability parked there (a weapon
            # imbue, say) was the one button on screen you could not read.
            for rects, slots in ((self.hotbar_positions, getattr(actor, "hotbar", [])),
                                 (self.extra_slot_positions, getattr(actor, "extra_slots", []) or [])):
                hit = False
                for i, rect in enumerate(rects):
                    if rect.collidepoint(event.pos):
                        slot_content = slots[i] if i < len(slots) else None
                        if getattr(slot_content, "consumable_type", None) in NOT_IN_A_FIGHT:
                            slot_content = None
                        if isinstance(slot_content, Consumable):
                            # an icon has no name on it, so a potion says what it is on hover too
                            self.hovered_ability = _ConsumableTip(slot_content, actor)
                        elif slot_content:
                            self.hovered_ability = actor.ability_book.get_ability(slot_content)
                        hit = True
                        break
                if hit:
                    break
            # the totem bar and its picker say what each totem does on hover too
            if self.hovered_ability is None and self._has_totems(actor):
                spots = [(r, actor.totem_loadout.get(el) or (actor.active_totems.get(el) or {}).get("id"))
                         for el, r in self.totem_positions.items()]
                if self._totem_picker is not None:
                    spots = list(self._totem_picker[1]) + spots
                for r, tid in spots:
                    if tid and r.collidepoint(event.pos):
                        self.hovered_ability = actor.ability_book.get_ability(tid)
                        break

        if event.type == pygame.MOUSEWHEEL and self._log_rect is not None \
                and self._log_rect.collidepoint(getattr(self, "mouse_pos", None) or pygame.mouse.get_pos()):
            self.log_scroll = max(0, min(self._log_max_scroll, self.log_scroll + 3 * event.y))
            return

        if not self.combat_engine.is_active:
            # THE WHOLE FIGHT'S LOG, full screen (ui/combat_log_viewer.py; Kyle, 5 Dec 2026, after a wipe: "Does it
            # not allow you to see it on a wipe"). L or the button opens it; it scrolls, L or Escape closes it, and
            # Space still moves on.
            viewer = self._result_viewer()
            if viewer.is_open:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    viewer.close()
                    self.result_log_view = False
                elif viewer.handle_event(event):
                    self.result_log_view = viewer.is_open
                    return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                self._toggle_result_log()
                return
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self._result_log_button is not None \
                    and self._result_log_button.collidepoint(event.pos):
                self._toggle_result_log()
                return
            if event.type == pygame.MOUSEBUTTONDOWN and event.button in (4, 5):
                return          # a wheel turn is not "continue"
            window = self._victory_window()
            window.open(self.combat_engine)
            said = window.handle_event(event) if _g is None else None
            if said == "log":
                self._toggle_result_log()
                return
            if said == "used":
                return
            shut = said == "close"
        if not self.combat_engine.is_active:
            # Combat over - click or Space to return. Space is the natural
            # "continue" key (same finger players are already using for
            # interactions everywhere else), so requiring a mouse click here
            # specifically broke the keyboard-only flow.
            if shut or event.type == pygame.MOUSEBUTTONDOWN or (
                event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE
            ):
                if shut:
                    self._victory_window().finish()
                if _g is not None:
                    self._coop_mirror_close(_g)
                    return
                # WHO GETS UP. Nobody, unless the whole group went down.
                #
                # This used to stand every fallen member back up at full health on the way
                # out of any fight, won or lost, which made death cost nothing. Kyle, 12 Nov
                # 2026: a win leaves the dead dead ("they better hope to hell they have a
                # res"), and a wipe costs the group 15% of its experience and sends it back
                # to the start of the dungeon or the nearest town entrance.
                engine = self.combat_engine
                party = self.state_manager.get_party()
                _h = self._coop_host()
                _coop_fight = _h is not None and _h.engine is engine
                if _coop_fight:
                    _h.finish(self)
                    _h.restore(party)
                    self._coop_fights().hosting = None
                    self._coop_fights().screen = None
                self._coop_gather_started = self._coop_gather_done = False
                if engine.victory:
                    # A RAID remembers the week's kills, and its final boss gives the account's key until it's learned (world/raid.py)
                    try:
                        zm = self.state_manager._live_zone_manager()
                        if zm is not None and getattr(zm, "pending_spawn", None) is not None:
                            from world.raid import record_kill as _raid_kill
                            for kind, item in _raid_kill(zm, zm.pending_spawn, zone=getattr(self, "_coop_pulled_zone", None)):
                                if kind == "part":
                                    from world.raid import give_part
                                    said = give_part(self.state_manager.player, item)
                                    if said:
                                        self.message_log.append(said)
                                elif kind == "key" and item is not None:
                                    self.state_manager.player.add_to_inventory(item) \
                                        if hasattr(self.state_manager.player, "add_to_inventory") \
                                        else self.state_manager.player.inventory.append(item)
                                    self.message_log.append(f"{item.name} drops for you. Learn it from your "
                                                            "bags and the raid opens for all your characters.")
                    except Exception as exc:        # noqa: BLE001
                        print(f"WARNING: raid kill not recorded: {exc}")
                if not engine.victory:
                    # A FIGHT NOT WON LEAVES ITS ENEMIES THERE. A dungeon pack was spent the moment it was pulled,
                    # so fleeing or wiping made it vanish, boss and all. The ones still standing go back to their
                    # spot (world/cave_spawns.restore), before the wipe moves the party.
                    try:
                        zm = self.state_manager._live_zone_manager()
                        alive = [e.name for e in (getattr(engine, "enemies", None) or []) if e.is_alive()]
                        if zm is not None and getattr(zm, "pending_spawn", None) is not None:
                            zm.cave_spawns.restore(zm.pending_spawn, alive)
                            zm.pending_spawn = None
                    except Exception:
                        pass
                # A SCRIPTED QUEST FIGHT (world/quest_fights.py): a won wave brings the next one straight in, no
                # rest; the last one credits the quest. Lost or fled, it goes back to wave 1 and waits.
                from world.quest_fights import runner as _fights
                next_wave = None
                if _fights().active:
                    fid = _fights().fight_id
                    if engine.victory:
                        zm = self.state_manager._live_zone_manager()
                        next_wave = _fights().won_wave(zm.creature_manager) if zm is not None else None
                        if next_wave is None and not _fights().active:
                            self._fight_won_line = _fights().won_text(fid)
                            if getattr(_fights(), "raid_won", False):
                                # a raid on your town, beaten: the spoils come by mail (world/town/raids.py)
                                _fights().raid_won = False
                                from world.town.raids import won as _raid_won
                                from world.town.works import now as _now
                                _raid_won(_now(), party, getattr(party, "mail", None))
                    else:
                        _fights().lost(fled=bool(getattr(engine, "fled", False)))
                from world.roaming import get_roaming
                get_roaming().fight_over(engine.victory)     # a giant that walks: gone for a while, or back to its walk
                wiped = not engine.victory and not getattr(engine, "fled", False) and \
                    (_coop_fight or party.is_wiped())
                if wiped:
                    self.state_manager.resolve_wipe()
                # the fight's log outlives the fight: the spirit healer and anyone after can read it back
                self.state_manager.last_combat = self._log_snapshot()
                # Clear combat engine so next combat reinitializes
                self.combat_engine = None
                if next_wave:
                    self.state_manager.current_enemy = next_wave[0]
                    self.state_manager.current_enemies = next_wave
                    self._wave_line = _fights().line()
                    self.state_manager.transition_to(GameState.COMBAT)
                    return

                # Autosave on leaving combat. This is the natural checkpoint:
                # XP, loot and levels have all just been awarded, and it means
                # progress survives a crash or an alt-F4 without the player
                # having to remember F5.
                self.state_manager.save_game()

                won_line = getattr(self, "_fight_won_line", None)
                if won_line:
                    self._fight_won_line = None
                    ow = self.state_manager.states.get(GameState.OVERWORLD)
                    if ow is not None and hasattr(ow, "_notify"):
                        ow._notify(won_line, (240, 210, 140), duration=6.0)
                # a wipe wakes at the spirit healer's first (ui/screens/spirit_rest_screen.py)
                self.state_manager.transition_to(GameState.SPIRIT_REST if wiped else GameState.OVERWORLD)
            return
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            player = self.state_manager.player
            
            if self._click_auto_tag(mouse_pos):
                return

            # The player controls EVERY party member (FF-style), so the gate
            # is "is an ally acting", not "is the player acting".
            if not self._acting_member():
                self.message_log.append("It's not your party's turn!")
                return
            
            # Attack/Pass/Flee first - these have to work even when every
            # other route is blocked, which is the whole reason they exist.
            for action, rect in self.action_positions.items():
                if rect.collidepoint(mouse_pos):
                    self._do_action(action)
                    return

            # The totem bar (and its picker) before the hotbar: the picker can sit over other buttons.
            _acting = self._acting_member()
            if self._has_totems(_acting) and self._click_totem_bar(_acting, mouse_pos, getattr(event, "button", 1)):
                return

            # Check hotbar clicks
            for i, rect in enumerate(self.hotbar_positions):
                if rect.collidepoint(mouse_pos):
                    self._use_hotbar_slot(i)
                    return

            # Check extra (click-only) slot clicks - same flow as hotbar,
            # just no keybind, so this is mouse-only by design.
            for i, rect in enumerate(self.extra_slot_positions):
                if rect.collidepoint(mouse_pos):
                    self._use_extra_slot(i)
                    return

            # Stance selector - only the acting character can switch, and
            # only if they actually have a stance (non-Warriors have
            # current_stance=None and can_use_stance() correctly refuses
            # everything for them, so this is a safe no-op click for the
            # other 8 classes rather than needing a class check here too).
            actor = self._acting_member()
            if actor is not None:
                for stance_id, rect in self.stance_positions.items():
                    if rect.collidepoint(mouse_pos):
                        success, msg = actor.set_stance(stance_id)
                        self.message_log.append(msg)
                        return

        if event.type == pygame.KEYDOWN:
            player = self.state_manager.player

            # Number-key hotbar shortcuts: 1-0 trigger the lower row (slots 0-9),
            # Shift+1-0 trigger the upper row (slots 10-19). "0" maps to the
            # 10th slot in each row (index 9 / 19), matching standard keyboard
            # number-row convention (1,2,...,9,0).
            if event.key in self.ACTION_KEYS:
                self._do_action(self.ACTION_KEYS[event.key])
                return

            slot_index = self._key_to_hotbar_slot(event.key, shift_held=(event.mod & pygame.KMOD_SHIFT),
                                                  ctrl_held=(event.mod & pygame.KMOD_CTRL))
            if slot_index is not None:
                if not self._acting_member():
                    self.message_log.append("It's not your party's turn!")
                    return
                self._use_hotbar_slot(slot_index)

    def _get_hovered_target(self, mouse_pos):
        """Which target is under the mouse, if any.

        Reads the rects the targeting overlay ACTUALLY drew (_targeting_rects,
        appended row by row in _render_targeting_overlay). It used to re-derive
        them from a position guess instead - left half means ally, index into
        combat_engine.allies - which was wrong twice over:

          - it crashed on a pet. is_ally() counts pets, combat_engine.allies
            does not (pets live in .pets), so .index() raised ValueError and
            took the whole game down the moment you hovered a summon while
            picking a heal target. That is the traceback Kyle hit casting a
            Chronomancer heal with a pet out.
          - even for a party member it was a second, drifting copy of a layout
            the renderer already knows exactly.
        """
        for combatant, rect in getattr(self, "_targeting_rects", ()):
            if combatant in self.targeting_valid_targets and rect.collidepoint(mouse_pos):
                return combatant
        return None

    def _rect_for_combatant(self, combatant):
        """The rect this combatant was last drawn at, or None if it was not drawn.

        Returns None rather than guessing. A caller that cannot find a rect has
        nothing to hit-test and should skip the combatant; inventing a rectangle
        for something off-screen is how the old version turned a pet into a crash.
        """
        for drawn, rect in getattr(self, "_targeting_rects", ()):
            if drawn is combatant:
                return rect
        return None

    def _acting_member(self):
        """
        The party member currently taking their turn, or None if an enemy
        (or a pet - see the pet-routing fix in update()) is.

        The player controls all five party members, so every ally's turn
        is a turn the human takes - EXCEPT pets, which are also allies
        for is_ally()'s purposes but are always AI-controlled (real bug
        fixed alongside execute_pet_action - a pet has no hotbar slot in
        the player's party UI to click, so returning one here would
        stall the turn waiting for input that can never come).
        """
        actor = self.combat_engine.current_actor
        if actor is not None and actor in self.combat_engine.pets:
            return None
        if actor is not None and self.combat_engine.is_ally(actor):
            # CO-OP: a friend's character is played from the friend's game (coop/fight.py); while their game is
            # connected, the turn isn't ours to take here, except while coop/fight.py is doing their choice
            if self._coop_friend_turn(actor):
                return None
            from combat import autoplay
            if autoplay.acting_auto(self.combat_engine, actor):
                return None                 # a companion who's playing their own turn (combat/autoplay.py)
            return actor
        return None

    #: how long somebody on Auto-Battle thinks about it, so that you can follow what's going on
    AUTO_SECONDS = 0.7

    def _take_auto_turn(self, actor, dt):
        """A companion on Auto-Battle takes the turn. True while it's theirs."""
        from combat import autoplay
        engine = self.combat_engine
        if actor is None or not engine.is_active or not engine.is_ally(actor) or not autoplay.acting_auto(engine, actor) \
                or self._coop_friend_turn(actor):
            self._auto_wait = 0.0
            return False
        self._auto_wait = getattr(self, "_auto_wait", 0.0) + dt
        if self._auto_wait < self.AUTO_SECONDS:
            return True
        self._auto_wait = 0.0
        before = len(engine.combat_log)
        autoplay.take_turn(engine, actor)
        self.message_log.extend(engine.combat_log[before:])
        return True

    def _click_auto_tag(self, pos):
        """The tag on a companion's card: play them yourself for this fight, or hand them back."""
        for rect, member in getattr(self, "_auto_tags", []):
            if rect.collidepoint(pos):
                from combat import autoplay
                yours = autoplay.take_back(self.combat_engine, member)
                self.targeting_mode = None
                self.message_log.append(f"You're playing {member.name} for the rest of this fight." if yours else f"{member.name} is on Auto-Battle again.")
                return True
        return False

    # ------------------------------------------------------------ co-op group fights (coop/fight.py)
    def _coop_fights(self):
        """This game's group fights (coop/fight.py): the state manager's own when it has one, else the game's."""
        f = getattr(self.state_manager, "coop_fights", None)
        if f is not None:
            return f
        from coop.fight import get_fights
        return get_fights()

    def _coop_host(self):
        try:
            return self._coop_fights().hosting
        except Exception:                                       # noqa: BLE001
            return None

    def _coop_friend_turn(self, actor):
        """True while `actor` isn't ours to play here: on the fight's host, a connected friend's character; in a
        friend's mirror of someone else's fight, anyone but our own character whose turn the host has given us."""
        if getattr(self, "_coop_acting", False):
            return False
        g = self._coop_mirror()
        if g is not None:
            mine = any(actor is c for c in g.mine)
            given = g.turn is not None and g.sent != g.turn.get("turn") and g.end is None
            return not (mine and given and g.mirror.current_actor is actor)
        h = self._coop_host()
        return h is not None and h.owner_of(actor) is not None

    # ------------------------------------------------------------ in a friend's fight: the mirror (coop/mirror.py)
    def _coop_guest(self):
        try:
            return self._coop_fights().guest
        except Exception:                                       # noqa: BLE001
            return None

    def _coop_mirror(self):
        g = self._coop_guest()
        return g if g is not None and g.mirror is not None else None

    def _coop_mirror_start(self, g):
        """Open the screen on the mirror of a friend's fight, as _init_combat opens it on a fight of our own."""
        self.hovered_ability = None
        self._resolve_background()
        self.combat_engine = g.mirror
        # the fight stands in for our party while it's on (the party strip, the threat lines and every other
        # "the party" read see who's really fighting); our own list comes back in Fights.guest_done
        party = self.state_manager.get_party()
        if getattr(party, "_coop_home", None) is None:
            party._coop_home = list(party.members)
        party.members = list(g.mirror.allies)
        self.message_log = []
        self.log_scroll = 0
        self.result_log_view = False
        self.targeting_mode = None
        self.targeting_valid_targets = []
        self._hand_picker = None
        if getattr(self, "_log_viewer", None) is not None:
            self._log_viewer.close()
        overworld = self.state_manager.states.get(GameState.OVERWORLD)
        if hasattr(overworld, 'keys_pressed'):
            overworld.keys_pressed = {'W': False, 'S': False, 'A': False, 'D': False}

    def _coop_mirror_update(self, g):
        """Once a frame in a friend's fight: set the mirror to the host's latest, put up a target the host asks
        for, and show the end when it comes. The mirror itself never runs a turn."""
        if g.mirror is None:
            if g.end is not None:                       # it never got going: back to the map, saying why
                self._coop_fights().guest_done()
                self.combat_engine = None
                self.state_manager.transition_to(GameState.OVERWORLD)
                ow = self.state_manager.states.get(GameState.OVERWORLD)
                if ow is not None and hasattr(ow, "_notify") and g.payout:
                    ow._notify(g.payout[0][0], (235, 200, 140), duration=6.0)
            return
        if self.combat_engine is not g.mirror:
            self._coop_mirror_start(g)
        eng = self.combat_engine
        if g.snap_new and g.snap:
            g.snap_new = False
            from coop.mirror import apply
            try:
                if g.end is None:                   # once it's over, our own game has set our characters
                    apply(eng, g.snap)
            except Exception as exc:                            # noqa: BLE001
                print(f"co-op mirror: {exc}")
            self.message_log = list(g.snap.get("log") or [])
            if g.notes:
                self.message_log.append(g.notes[-1])
        if g.pick is not None and g.pick is not g.pick_shown and g.end is None:
            g.pick_shown = g.pick
            actor = eng.current_actor
            book = getattr(actor, "ability_book", None)
            ab = book.get_ability(g.pick.get("do")) if book is not None else None
            if ab is not None and g.pick.get("kind") == "hand":
                from ui.hand_picker import HandPicker
                self._hand_picker = HandPicker(actor, ab, SCREEN_WIDTH, SCREEN_HEIGHT)
            elif ab is not None:
                valid = [eng._coop_objs[n] for n in g.pick.get("valid") or [] if n in eng._coop_objs]
                if valid:
                    self.targeting_mode = (getattr(ab, "bar_id", ab.ability_id), 0, ab, actor)
                    self.targeting_valid_targets = valid
                    self.targeting_hovered = valid[0]
        if g.end is not None and eng.is_active:
            self._coop_mirror_end(g)

    def _coop_mirror_end(self, g):
        """The host's fight is over: the result panel shows what OUR game paid us (coop/payout.py)."""
        eng = self.combat_engine
        result = g.end.get("result")
        eng.is_active = False
        eng.current_actor = None
        eng.victory = result == "won"
        eng.fled = result in ("fled", "lost touch")
        paid = getattr(g, "paid_engine", None)
        eng.exp_earned = getattr(paid, "exp_earned", 0) if paid is not None else 0
        eng.copper_earned = getattr(paid, "copper_earned", 0) if paid is not None else 0
        eng.loot_gained = list(getattr(paid, "loot_gained", []) or []) if paid is not None else []
        eng.loot_missed = list(getattr(paid, "loot_missed", []) or []) if paid is not None else []
        eng.loot_posted = list(getattr(paid, "loot_posted", []) or []) if paid is not None else []
        eng.trash_gained = getattr(paid, "trash_gained", 0) if paid is not None else 0
        eng.trash_value = getattr(paid, "trash_value", 0) if paid is not None else 0
        for text, _c in (g.payout or [])[1:]:
            self.message_log.append(text)
        self.targeting_mode = None
        self._hand_picker = None

    def _coop_mirror_close(self, g):
        """Leaving a friend's fight: our party as it came out of it, a wipe to the spirit healer, and a save."""
        wiped = getattr(g, "wiped", False)
        try:
            self._coop_fights().guest_done()
        except Exception:                                       # noqa: BLE001
            pass
        party = self.state_manager.get_party()
        try:
            party.restore_after_combat()
        except Exception:                                       # noqa: BLE001
            pass
        self.state_manager.last_combat = self._log_snapshot()
        self.combat_engine = None
        if wiped:
            # out in the world, everyone in the fight wakes at its host's spirit healer (coop/fight.finish)
            wake = (g.end or {}).get("wake")
            zm = self.state_manager._live_zone_manager()
            if zm is not None and isinstance(wake, list) and len(wake) == 4:
                zm.coop_wake = wake
            self.state_manager.resolve_wipe()
        self.state_manager.save_game()
        self.state_manager.transition_to(GameState.SPIRIT_REST if wiped else GameState.OVERWORLD)

    def _coop_mirror_item(self, where, index, target=None):
        """A potion, food or bomb from our bar in a friend's fight: the host uses its copy, and our own stack goes
        down when the fight's over (coop/payout.py)."""
        g = self._coop_mirror()
        if g is None:
            return
        n = None
        if target is not None:
            from coop.mirror import num_of
            n = num_of(g.mirror, target)
        self._coop_fights().act("item", item=(where, int(index)), target=n)

    def _coop_mirror_send(self, do, target=None, hand=None):
        """Our choice in a friend's fight goes to the host to be done."""
        g = self._coop_mirror()
        if g is None:
            return
        n = None
        if target is not None and not isinstance(target, (list, tuple)):
            from coop.mirror import num_of
            n = num_of(g.mirror, target)
        self._coop_fights().act(do, target=n, hand=hand)
        self.targeting_mode = None
        self.targeting_valid_targets = []
        self.targeting_hovered = None
        self._hand_picker = None

    def _coop_own_party(self, _player=None):
        """This game's own party (never a friend's character, even in the middle of a group fight)."""
        party = self.state_manager.get_party()
        members = getattr(party, "_coop_home", None) or party.members
        return [m for m in members if not getattr(m, "_coop_owner", None)]

    def _coop_gathering(self):
        """Before a fight is built: call grouped friends standing nearby and wait (briefly) for them. True while
        still waiting."""
        if getattr(self, "_coop_gather_done", False):
            return False
        h = self._coop_host()
        if not getattr(self, "_coop_gather_started", False):
            self._coop_gather_started = True
            h = None
            try:
                if self._coop_fights().co.connected:
                    zm = self.state_manager._live_zone_manager()
                    zone = getattr(getattr(zm, "current_zone", None), "name", None)
                    if zone:
                        x, y = zm.get_player_pos()
                        foes = getattr(self.state_manager, "current_enemies", None) or \
                            [self.state_manager.current_enemy]
                        h = self._coop_fights().start(zone, x, y, [f for f in foes if f is not None])
            except Exception as exc:                            # noqa: BLE001
                print(f"co-op fight: couldn't call the group: {exc}")
                h = None
        if h is None or h.ready():
            self._coop_gather_done = True
            return False
        return True

    def _render_coop_friend_turn(self, screen):
        """While a friend's character is up, their game chooses: say so over the hotbar, which isn't ours to use."""
        eng = self.combat_engine
        actor = eng.current_actor if eng is not None and eng.is_active else None
        if actor is None or not eng.is_ally(actor) or actor in eng.pets or not self._coop_friend_turn(actor):
            return
        from ui import frontier_kit as K
        top = self._hotbar_top() - 8
        box = pygame.Rect(self.HOTBAR_X_START - 10, top, SCREEN_WIDTH - 2 * (self.HOTBAR_X_START - 10),
                          SCREEN_HEIGHT - top - 4)
        box.h = min(box.h, 120)
        box.bottom = SCREEN_HEIGHT - 40
        K.toast_box(self.renderer, screen, box)
        K.frame(screen, box)
        who = getattr(actor, "_coop_player", None) or "your friend"
        dots = "." * (1 + (pygame.time.get_ticks() // 400) % 3)
        g = self._coop_mirror()
        if g is not None and any(actor is c for c in g.mine):
            line = f"Waiting for {g.host_name}'s game to play it{dots}"
        else:
            line = f"Waiting for {who} to choose{dots}"
        self.renderer.draw_text_shadow(screen, f"{actor.name}'s turn", (box.centerx, box.y + 30),
                                       K.title_font(self.renderer, 22), color=K.FRIEND, center=True)
        self.renderer.draw_text(screen, line, (box.centerx, box.y + 58), size="small", color=(185, 190, 205),
                                center=True)

    def _render_coop_rolls(self, screen):
        """A group fight's Need/Greed rolls (coop/rolls.py), from the moment it's won."""
        try:
            from coop.rolls import get_rolls
            if not get_rolls().mine:
                return
            if self.__dict__.get("_coop_rframes") is None:
                from ui.coop_rolls import RollFrames
                self._coop_rframes = RollFrames(party_of=self._coop_own_party)
            self._coop_rframes.draw(screen, self.renderer, getattr(self.state_manager, "icon_ui_helper", None),
                                    self.state_manager.player, top=110)
        except Exception as exc:                                # noqa: BLE001
            print(f"co-op rolls: {exc}")

    def _render_coop_gathering(self, screen):
        from ui import frontier_kit as K
        h = self._coop_host()
        screen.fill((10, 12, 22))
        box = pygame.Rect(SCREEN_WIDTH // 2 - 260, SCREEN_HEIGHT // 2 - 60, 520, 120)
        K.toast_box(self.renderer, screen, box)
        K.frame(screen, box)
        self.renderer.draw_text_shadow(screen, "Your group is joining the fight.", (box.centerx, box.y + 36),
                                       K.title_font(self.renderer, 20), color=K.GOLD_TEXT, center=True)
        names = ", ".join(h.waiting_on()) if h is not None else ""
        if names:
            self.renderer.draw_text(screen, f"Waiting for {names}.", (box.centerx, box.y + 70), size="small",
                                    color=(170, 175, 190), center=True)

    # ------------------------------------------------------------ the fight's log, after it
    def _result_viewer(self):
        if getattr(self, "_log_viewer", None) is None:
            from ui.combat_log_viewer import CombatLogViewer
            self._log_viewer = CombatLogViewer(self.renderer)
        return self._log_viewer

    def _log_snapshot(self):
        from ui.combat_log_viewer import snapshot
        eng = self.combat_engine
        allies = [c.name for c in list(getattr(eng, "allies", [])) + list(getattr(eng, "pets", []))]
        enemies = [e.name for e in getattr(eng, "enemies", [])]
        foes = list(dict.fromkeys(enemies))
        if getattr(eng, "victory", False):
            how = "Victory"
        elif getattr(eng, "fled", False):
            how = "Fled"
        else:
            how = "Defeat"
        title = f"{how}: {', '.join(foes[:3])}{' and more' if len(foes) > 3 else ''}" if foes else how
        return snapshot(self.message_log, allies, enemies, title)

    def _toggle_result_log(self):
        viewer = self._result_viewer()
        if viewer.is_open:
            viewer.close()
        else:
            viewer.open(self._log_snapshot())
        self.result_log_view = viewer.is_open

    def _key_to_hotbar_slot(self, key, shift_held, ctrl_held=False):
        """
        Map a pygame key (number row 1-9,0) to a hotbar slot index (0-19).
        Returns None if the key isn't a hotbar shortcut.
        """
        number_keys = [
            pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5,
            pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9, pygame.K_0,
        ]
        if key not in number_keys:
            return None

        row_index = number_keys.index(key)  # 0-9, where "0" key is index 9
        if ctrl_held:
            return row_index + 20
        return row_index + 10 if shift_held else row_index

    def _hotbar_slot_to_key_label(self, slot_index):
        """Convert a hotbar slot index (0-19) to its display keybind label,
        e.g. slot 0 -> '1', slot 9 -> '0', slot 10 -> 'Shift+1', slot 19 -> 'Shift+0'."""
        row_index = slot_index % 10
        key_char = str(row_index + 1) if row_index < 9 else "0"
        if slot_index >= 20:
            return f"Ctrl+{key_char}"
        if slot_index >= 10:
            return f"Shift+{key_char}"
        return key_char
    
    def _use_hotbar_slot(self, hotbar_slot):
        """Attempt to use a hotbar slot. Consumables fire immediately; abilities
        enter targeting mode."""
        if hotbar_slot < 0 or hotbar_slot >= len(self.hotbar_positions):
            return

        actor = self._acting_member() or self.state_manager.player
        if hotbar_slot >= len(getattr(actor, "hotbar", None) or []):
            return
        hotbar_content = actor.hotbar[hotbar_slot]
        
        if not hotbar_content:
            self.message_log.append(f"Slot {hotbar_slot + 1} is empty!")
            return
        
        # Consumables fire immediately without targeting
        from entities.consumable import Consumable
        if isinstance(hotbar_content, Consumable) and getattr(self.combat_engine, "_coop_mirror", False):
            if self._no_time_for(hotbar_content):
                return
            if hotbar_content.consumable_type != "bandage" and not hotbar_content.can_use(actor):
                self.message_log.append("Can't use that consumable now!")
                return
            self._use_bandage(actor, hotbar_content, "hotbar", hotbar_slot) if self._picks_who(hotbar_content) else self._coop_mirror_item("hotbar", hotbar_slot)        # a friend's fight: the host uses it
            return
        if isinstance(hotbar_content, Consumable):
            consumable = hotbar_content
            if self._no_time_for(consumable):
                return
            if not consumable.can_use(actor, self._bandage_party(consumable)):
                self.message_log.append("Everybody's been bandaged too recently." if consumable.consumable_type == "bandage" else "Can't use that consumable now!")
                return
            if self._picks_who(consumable):
                self._use_bandage(actor, consumable, "hotbar", hotbar_slot)
                return
            success = self._use_consumable(actor, consumable)
            if success:
                self._used_up(actor, consumable)
                if consumable.consumable_type != "bandage":
                    actor.consumable_cooldown = consumable.cooldown_seconds
            return
        
        # Abilities require targeting
        ability_id = hotbar_content
        ability = actor.ability_book.get_ability(ability_id)
        if not ability:
            self.message_log.append("Ability not found!")
            return
        self._enter_targeting_mode(ability_id, hotbar_slot, ability, actor)

    def _use_consumable(self, actor, consumable):
        """Use a consumable from a slot. An Engineering EXPLOSIVE is thrown at every living enemy and spends the
        turn, like an attack; everything else is used as before (a potion does not spend the turn)."""
        engine = self.combat_engine
        if engine is not None and getattr(engine, "_unmapped_no_consumables", False):
            self.message_log.append("Curse of Empty Pockets: you can't use potions or bandages on this run.")
            return False
        if getattr(consumable, "consumable_type", None) == "explosive":
            enemies = engine.enemies_in_reach(actor) if engine is not None else []
            ok = consumable.use(actor, self.message_log, enemies=enemies)
            if ok and engine is not None and engine.current_actor is actor:
                engine._end_turn(actor)
            elif not ok:
                self.message_log.append(f"{consumable.name} needs an enemy to throw it at.")
            return ok
        # the whole party goes with it: a Storied item that heals "everyone in your party" only healed whoever used it (1 Jan 2027)
        party = [a for a in engine.living_allies() if a not in engine.pets] if engine is not None else None
        ok = consumable.use(actor, self.message_log, party=self._bandage_party(consumable) or party)
        if not ok:
            self.message_log.append(consumable.why_not(in_a_fight=True))
        return ok

    def _used_up(self, actor, consumable):
        """The last of a stack comes off every bar it's on and out of the bags: two people can share one stack."""
        if consumable.quantity > 0 or getattr(consumable, "storied", None):
            return
        everybody = {id(m): m for m in [actor, self.state_manager.player, *(self.combat_engine.allies if self.combat_engine is not None else [])] if m is not None}
        for m in everybody.values():
            for bar in (getattr(m, "hotbar", None) or [], getattr(m, "extra_slots", None) or []):
                for i, c in enumerate(bar):
                    if c is consumable:
                        bar[i] = None
            if consumable in (getattr(m, "consumables", None) or []):
                m.consumables.remove(consumable)

    def _picks_who(self, consumable):
        """A bandage asks who it's for (Kyle, 31 Dec 2026: "Don't make them smart heal"). A field kit is for everybody."""
        return getattr(consumable, "consumable_type", None) == "bandage" and not consumable.whole_party()

    def _use_bandage(self, actor, consumable, where, slot, target=None):
        """A bandage off the bar: pick somebody, the way a heal does. target: a co-op friend has picked already."""
        if getattr(self.combat_engine, "_unmapped_no_consumables", False):
            self.message_log.append("Curse of Empty Pockets: you can't use potions or bandages on this run.")
            return
        party = self._bandage_party(consumable)
        valid = [m for m in party if consumable.can_have_a_bandage(m)]
        if not valid:
            self.message_log.append("Everybody's been bandaged too recently.")
        elif target is not None or party == [actor]:
            self._put_bandage_on((where, slot), actor, target or actor)
        else:
            self.targeting_mode = (("bandage", where, slot), slot, consumable, actor)
            self.targeting_valid_targets = valid
            self.targeting_hovered = actor if actor in valid else valid[0]
            self.message_log.append(f"{consumable.name}: choose who to bandage.")

    def _put_bandage_on(self, spot, actor, target):
        self.targeting_mode, self.targeting_valid_targets, self.targeting_hovered = None, [], None
        where, slot = spot
        if getattr(self.combat_engine, "_coop_mirror", False):
            self._coop_mirror_item(where, slot, target)
            return
        bar = actor.extra_slots if where == "extra" else actor.hotbar
        bandage = bar[slot]
        if target not in (self._bandage_party(bandage) or []) or not bandage.use(actor, self.message_log, on=target):
            self.message_log.append(f"{target.name} can't be bandaged right now.")
        self._used_up(actor, bandage)

    def _bandage_party(self, consumable):
        """Everybody a bandage could go on in this fight, or None for anything that isn't one."""
        if getattr(consumable, "consumable_type", None) != "bandage" or self.combat_engine is None:
            return None
        return [a for a in self.combat_engine.living_allies() if a not in self.combat_engine.pets]

    def _no_time_for(self, consumable):
        """Food and drink are for between fights (Kyle, 31 Dec 2026: "remove food from combat")."""
        from entities.consumable import NOT_IN_A_FIGHT
        if getattr(consumable, "consumable_type", None) not in NOT_IN_A_FIGHT:
            return False
        self.message_log.append("You can't pitch a tent in a fight." if consumable.consumable_type == "tent" else "You can't eat or drink in a fight.")
        return True

    def _use_extra_slot(self, extra_slot):
        """Attempt to use a click-only extra slot. Mirrors _use_hotbar_slot
        exactly except it reads/writes actor.extra_slots instead of
        actor.hotbar - kept as a separate method rather than a shared one
        with a "which list" flag since the two are genuinely different
        arrays on Character (see Character.__init__)."""
        if extra_slot < 0 or extra_slot >= len(self.extra_slot_positions):
            return

        actor = self._acting_member() or self.state_manager.player
        if extra_slot >= len(actor.extra_slots):
            return
        slot_content = actor.extra_slots[extra_slot]

        if not slot_content:
            self.message_log.append("That slot is empty!")
            return

        from entities.consumable import Consumable
        if isinstance(slot_content, Consumable) and getattr(self.combat_engine, "_coop_mirror", False):
            if self._no_time_for(slot_content):
                return
            if slot_content.consumable_type != "bandage" and not slot_content.can_use(actor):
                self.message_log.append("Can't use that consumable now!")
                return
            self._use_bandage(actor, slot_content, "extra", extra_slot) if self._picks_who(slot_content) else self._coop_mirror_item("extra", extra_slot)
            return
        if isinstance(slot_content, Consumable):
            consumable = slot_content
            if self._no_time_for(consumable):
                return
            if not consumable.can_use(actor, self._bandage_party(consumable)):
                self.message_log.append("Everybody's been bandaged too recently." if consumable.consumable_type == "bandage" else "Can't use that consumable now!")
                return
            if self._picks_who(consumable):
                self._use_bandage(actor, consumable, "extra", extra_slot)
                return
            success = self._use_consumable(actor, consumable)
            if success:
                self._used_up(actor, consumable)
                if consumable.consumable_type != "bandage":
                    actor.consumable_cooldown = consumable.cooldown_seconds
            return

        ability_id = slot_content
        ability = actor.ability_book.get_ability(ability_id)
        if not ability:
            self.message_log.append("Ability not found!")
            return
        # slot_index is tagged with a "extra:" prefix distinct from the
        # plain int hotbar uses, purely so nothing downstream could ever
        # mistake an extra-slot index for a real hotbar index if this
        # tuple shape gets reused/extended later - _render_targeting and
        # friends only ever read it back for display, never re-index
        # actor.hotbar with it, so this is a safety label, not a
        # functional requirement today.
        self._enter_targeting_mode(ability_id, f"extra:{extra_slot}", ability, actor)

    def _targeting_for(self, actor, ability):
        """What casting `ability` needs, by the targeting rules: ("hand", None) for an imbue that has to ask which
        weapon, ("cast", target) when there's no choice to make, ("pick", {"valid", "hint"}) when someone has to be
        chosen, or ("fail", line). The screen's own targeting (_enter_targeting_mode) and a co-op friend's turn
        (coop/fight.py) both come here, so the two can never follow different rules."""
        # A dual-wielder's imbue asks which weapon first (ui/hand_picker.py).
        from ui.hand_picker import needs_hand_pick
        if needs_hand_pick(actor, ability):
            return "hand", None
        # Determine which combatants are valid targets based on target_type
        target_type = getattr(ability, "target_type", "enemy")
        
        if target_type in ("self", "pet"):
            # No choice - cast on self (or the caster's pets) immediately
            return "cast", actor

        if target_type == "party":
            # Party-wide - no choice, cast on everyone
            return "cast", self.combat_engine.living_allies()

        if target_type == "all_enemies":
            # Nothing to aim: it lands on every enemy standing.
            targets = self.combat_engine.enemies_in_reach(actor)
            if not targets:
                return "fail", "No valid targets!"
            return "cast", targets

        if target_type == "enemy_aoe":
            # Real UX bug fix: this used to fall through to the manual
            # single-enemy click path below, forcing a target pick before
            # casting even though CombatEngine.execute_ability ALREADY
            # unconditionally overrides target to living_enemies() for
            # any enemy_aoe ability (see its own real code - the pick
            # made here was always discarded and replaced). So the actual
            # damage was never wrong, just the UI made you click a
            # meaningless "target" first. Skips straight to casting, same
            # "no choice needed" treatment as "party" just above - the
            # list passed here doesn't even need to be the full enemy
            # list since execute_ability replaces it anyway, but passing
            # it explicitly keeps this branch's intent honest rather than
            # relying on a downstream override to paper over a nonsense
            # single target.
            # AIM IT AT A ROW. This used to skip targeting entirely and cast
            # on every living enemy, because execute_ability overrode the
            # pick anyway - true at the time and no longer true: an AoE now
            # hits ONE row and the row comes from whoever was clicked (see
            # the enemy_aoe branch in CombatEngine.execute_ability).
            #
            # So the click is meaningful again. targetable_rows decides which
            # rows this caster may aim at - a melee cleave is stuck on the
            # front rank until it is dead, a spell may pick either - and the
            # selectable enemies are everyone standing in one of them.
            from combat import rows as rowrules
            living = self.combat_engine.enemies_in_reach(actor)
            if not living:
                return "fail", "No valid targets!"
            allowed = rowrules.targetable_rows(actor, ability, living)
            valid = [c for c in living if rowrules.row_of(c) in allowed] or living
            # Only one row occupied, or one enemy left: nothing to choose.
            if len({rowrules.row_of(c) for c in valid}) <= 1:
                return "cast", valid[0]
            return "pick", {"valid": valid, "hint": f"{ability.name}: click an enemy to hit their row (ESC to cancel)"}

        # Manually targetable: pick between allies or enemies
        if target_type == "ally" and getattr(ability, "effect_type", None) == "revive":
            # A res is the one ally spell aimed at somebody who is NOT standing. This branch
            # did not exist, so the three revives in the game could only ever be offered the
            # living and answered "is not dead!" every time.
            valid = [m for m in self.state_manager.get_party().members if not m.is_alive()]
            if not valid:
                return "fail", "Nobody has fallen."
        elif target_type == "ally":
            valid = self.combat_engine.living_allies() + [
                e for e in self.combat_engine.enemies_in_reach(actor) if getattr(e, "_heal_hurts", 0)]
        else:  # "enemy"
            valid = self.combat_engine.enemies_in_reach(actor)
            # ROWS APPLY TO THE PLAYER TOO. Kyle's spec: "melee in front,
            # ranged in back. Melee cant target ranged/back row until ALL
            # front is wiped out. Ranged and casters can target anyone."
            #
            # Only the ENEMY half of that was ever wired up -
            # CombatEngine.threat_weighted_target gates a monster by reach,
            # but combat/rows.reachable was never called on a player cast,
            # so a melee character could click straight past the front line
            # onto the caster behind it. The rule existed and applied to one
            # side of the fight.
            from combat import rows as rowrules
            reachable = rowrules.reachable(actor, ability, valid)
            if reachable:
                valid = reachable

        if not valid:
            return "fail", "No valid targets!"

        # Only one target — cast immediately without targeting UI
        if len(valid) == 1:
            return "cast", valid[0]
        return "pick", {"valid": valid, "hint": f"{ability.name}: click a target (ESC to cancel)"}

    def _enter_targeting_mode(self, ability_id, slot_index, ability, actor):
        """Switch to manual targeting mode for this ability (the rules are _targeting_for's)."""
        kind, info = self._targeting_for(actor, ability)
        if kind == "hand":
            from ui.hand_picker import HandPicker
            self._hand_picker = HandPicker(actor, ability, SCREEN_WIDTH, SCREEN_HEIGHT)
            return
        if kind == "fail":
            self.message_log.append(info)
            return
        if kind == "cast":
            self._execute_ability(actor, ability_id, info)
            return
        self.targeting_mode = (ability_id, slot_index, ability, actor)
        self.targeting_valid_targets = info["valid"]
        self.targeting_hovered = info["valid"][0]
        self.message_log.append(info["hint"])

    def _execute_ability(self, actor, ability_id, target):
        """Cast an ability after targeting is done."""
        if isinstance(ability_id, tuple):                       # a bandage, and who it's for
            self._put_bandage_on(ability_id[1:], actor, target)
            return
        if getattr(self.combat_engine, "_coop_mirror", False):
            # a friend's fight: the host casts it (the weapon hand, if an imbue asked, rides along)
            ab = actor.ability_book.get_ability(ability_id) if hasattr(actor, "ability_book") else None
            self._coop_mirror_send(ability_id, target, getattr(ab, "_imbue_hand", None))
            return
        success, message = self.combat_engine.execute_ability(actor, ability_id, target)
        if success:
            self.message_log.append(message)
            self.targeting_mode = None
            self.targeting_valid_targets = []
            self.targeting_hovered = None
        else:
            self.message_log.append(message)
            # Don't exit targeting mode on failure - let them retry
    
    def _resolve_target(self, actor, ability, default_enemy):
        """
        Pick who an ability should hit, given its target_type.

          self   -> the actor
          party  -> every living ally (returned as a list)
          ally   -> smart pick, see below
          enemy  -> the default enemy

        The "ally" smart pick differs by what the ability does. A heal wants
        whoever is closest to dying. A buff wants whoever does not already
        have it - re-applying Fortitude to the same person while a companion
        stands unbuffed is the more likely misclick, and it also stops a buff
        from being wasted refreshing itself every turn.
        """
        allies = self.combat_engine.living_allies()
        target_type = getattr(ability, "target_type", None)

        if target_type in ("self", "pet"):
            return actor
        if target_type == "party":
            return allies or [actor]
        if target_type == "ally":
            if not allies:
                return actor
            if ability.effect_type in ("heal", "hot"):
                return min(allies,
                           key=lambda a: a.current_health / max(1, a.health))
            # Buff: prefer someone who doesn't already have it.
            unbuffed = [a for a in allies
                        if not self._has_effect(a, ability.ability_id)]
            pool = unbuffed or allies
            # Among equals, put a defensive buff on whoever is worst off.
            return min(pool,
                       key=lambda a: a.current_health / max(1, a.health))
        return default_enemy

    @staticmethod
    def _has_effect(combatant, effect_id):
        """True if this combatant already carries the given status effect."""
        effects = getattr(combatant, "_effects", None)
        if not callable(effects):
            return False
        return any(getattr(e, "effect_id", None) == effect_id
                   for e in effects())

    def update(self, dt):
        """Update combat."""
        _g = self._coop_guest()
        if _g is not None:
            self._coop_mirror_update(_g)            # a friend's fight: the host runs it, we mirror it
            return
        if not self.combat_engine:
            if self._coop_gathering():
                return
            self._init_combat()
        
        # Consumable cooldowns and buff timers tick for every party member,
        # not just the player - a companion's elixir has to expire too.
        # Ability-cast buffs (Fortitude, Battle Shout, ...) tick on the same
        # real-time clock via tick_seconds() - they run down at the same
        # rate whether the party is in combat or walking the overworld.
        # The potion cooldown is NOT on this clock: it counts the member's own turns (combat_engine, at the end of
        # each turn). Kyle, 3 Dec 2026: "i can use one and just sit here and the cooldown counts down".
        for member in self.state_manager.get_party().members:
            member.update_buff_timers(dt)
            if hasattr(member, "tick_seconds"):
                member.tick_seconds(dt)

        # Enemy buffs/debuffs (e.g. a boss's self-buff, or a debuff the party
        # landed on an enemy) tick the same way so they expire correctly
        # even across a long fight.
        if self.combat_engine:
            for foe in self.combat_engine.enemies:
                if hasattr(foe, "tick_seconds"):
                    foe.tick_seconds(dt)
        
        # Update combat state. Wrapped with a before/after combat_log
        # diff (same pattern the monster-turn branch below already uses)
        # because THIS is the real, single call site where
        # CombatEngine._check_combat_end()/_resolve_victory() actually
        # fire - not inside execute_ability itself. Victory resolves one
        # frame after the killing blow, once update(dt) notices no
        # living enemies remain, so victory/XP/gold/gear-drop/quest-item
        # lines were never making it into message_log regardless of
        # whether the killing blow was a player action or a monster
        # action - reported live as "quest items land in inventory but
        # no drop notification shows".
        if self._encounter_choice() is not None:
            return                                   # the fight waits for the answer
        log_before_update = len(self.combat_engine.combat_log)
        self.combat_engine.update(dt)
        new_update_lines = self.combat_engine.combat_log[log_before_update:]
        if new_update_lines:
            self.message_log.extend(new_update_lines)

        # CO-OP: snapshots to the friends in this fight, their turns asked for, and the result sent at the end
        _h = self._coop_host()
        if _h is not None and _h.engine is self.combat_engine:
            try:
                _h.tick(self)
                if not self.combat_engine.is_active:
                    _h.finish(self)
            except Exception as exc:                            # noqa: BLE001 - co-op never takes a fight down
                print(f"co-op fight: {exc}")
        
        # If it's an enemy's turn, run their AI. Checks "not an ally" rather
        # than comparing against a single stored enemy, so multi-enemy fights
        # advance correctly.
        #
        # Pets are real bug found here (Kyle, 2026-09-06: "SHOULD have
        # pets"): is_ally(actor) returns True for a Pet (correctly - pets
        # ARE allies for targeting/threat purposes, see CombatEngine.
        # is_ally), which meant a pet's turn fell through to
        # _acting_member()'s "wait for human hotbar input" path below -
        # but pets have their OWN separate hotbar (pet.hotbar), not a
        # slot in the player's party hotbar UI, so a pet's turn had
        # nothing to click and would simply stall forever. Pets must
        # always be AI-controlled like a real hunter/warlock pet, never
        # waiting on human input - checked explicitly here BEFORE the
        # generic is_ally() branch so a pet's turn routes to
        # execute_pet_action() instead of the player's hotbar wait.
        actor = self.combat_engine.current_actor
        if (actor is not None and actor in self.combat_engine.pets
                and self.combat_engine.is_active):
            before = len(self.combat_engine.combat_log)
            self.combat_engine.execute_pet_action()
            new_lines = self.combat_engine.combat_log[before:]
            self.message_log.extend(new_lines)
            return

        if (actor is not None and not self.combat_engine.is_ally(actor)
                and self.combat_engine.is_active):
            before = len(self.combat_engine.combat_log)
            self.combat_engine.execute_monster_action()
            new_lines = self.combat_engine.combat_log[before:]
            self.message_log.extend(new_lines)
            return

        self._take_auto_turn(actor, dt)
    
    # ------------------------------------------------------------------
    # STATUS EFFECT DISPLAY
    # ------------------------------------------------------------------
    # DoTs, HoTs, buffs and debuffs tick correctly and write to the combat
    # log, but until now there was no persistent on-screen indicator - the
    # only way to know a 4-turn Corruption was running was to scroll back
    # through log messages. Character/Monster expose get_effects_summary()
    # returning (name, turns_left, effect_type) tuples; this renders them as
    # a compact colour-coded row under each combatant's health bar.

    EFFECT_COLORS = {
        "dot": (210, 90, 90),      # red - damage over time
        "hot": (90, 200, 120),     # green - heal over time
        "buff": (110, 170, 235),   # blue - beneficial
        "debuff": (200, 150, 60),  # amber - detrimental
    }

    #: Bar colours for secondary resources, keyed by ResourceType.value.
    SECONDARY_RESOURCE_COLORS = {
        "static": (120, 200, 255),
        "insanity": (170, 80, 200),
        "solar_power": (255, 200, 60),
        "deathfire": (230, 90, 40),
        "souls": (150, 220, 200),
        "runes": (100, 180, 255),
        "felfury": (150, 240, 60),
        "combo": (255, 160, 60),
        "archery_points": (200, 180, 120),
        "vitality": (200, 60, 60),
        "tide": (90, 200, 190),
        "force": (222, 150, 64),
    }

    #: Human-readable resource names for ability-cost display (Kyle: "cost
    #: 20" alone doesn't say which pool - Mana, Rage, Energy, or a
    #: class-specific one like Insanity/Static/Solar Power). Covers every
    #: ResourceType.value in the game; anything missing falls back to a
    #: title-cased version of the raw value in the call site.
    RESOURCE_DISPLAY_NAMES = {
        "mana": "Mana",
        "rage": "Rage",
        "energy": "Energy",
        "health": "Health",
        "static": "Static",
        "insanity": "Insanity",
        "solar_power": "Solar Power",
        "runes": "Runes",
        "rounds": "Rounds",
        "deathfire": "Deathfire",
        "souls": "Souls",
        "felfury": "Felfury",
        "archery_points": "Archery Points",
        "vitality": "Vitality",
        "tide": "Tide",
        "force": "Force",
    }

    #: Text keeps this far inside a button's border on each side.
    SLOT_TEXT_PAD = 4

    def _fit_slot_label(self, rect, name, sub=None, hotkey=None):
        """Lay out a hotbar button's text so that EVERY line fits inside it.

        Returns [(text, (x, y), size)] - the name on up to two lines, then the cost/cooldown
        line under it, then the hotkey in the bottom-right corner.

        Kyle has flagged this more than once; 10 Nov: "we need to fix wrap around text for
        skills as they STILL go off the side of the box." Three things were wrong, and
        wrapping alone fixed none of them:
          - a wrap cannot break a single word, so "Decomposition" in an 80px button simply
            ran out through the border. A line that is still too wide is now drawn smaller,
            and truncated if even that does not fit.
          - "Cost: 35 Mana" is wider than the button on its own. The label is dropped - the
            gold number under an ability's name is plainly its cost - leaving "35 Mana".
          - the cost was drawn at a fixed y that a two-line name ran straight into. It now
            sits under however many name lines there are.
        Measured with the fonts it is drawn in, against the button's real inner width.
        """
        pad = self.SLOT_TEXT_PAD
        inner = rect.width - pad * 2
        font_n, font_s = self.renderer.font_normal, self.renderer.font_small
        out = []
        y = rect.y + pad

        lines = self.renderer.wrap_text(name, inner, size="normal")
        size = "normal"
        if len(lines) > 2 or any(font_n.size(l)[0] > inner for l in lines):
            lines = self.renderer.wrap_text(name, inner, size="small")
            size = "small"
        if len(lines) > 2:
            lines = [lines[0], " ".join(lines[1:])]
        # ONE WORD TOO LONG FOR THE BUTTON EVEN SMALL ("Decomposition"): break it across the
        # two lines with a hyphen rather than cutting it to "Decomposi..". Only when it is the
        # whole name, so there is a second line free to take the rest.
        if len(lines) == 1 and font_s.size(lines[0])[0] > inner and " " not in lines[0]:
            word = lines[0]
            cut = len(word) - 1
            while cut > 1 and font_s.size(word[:cut] + "-")[0] > inner:
                cut -= 1
            lines = [word[:cut] + "-", word[cut:]]
        # Step by the glyphs' real height (ascent + descent), not a guessed 16 or 18: two name
        # lines, a cost line and the hotkey have to stack inside 80px with nothing to spare,
        # and a guess that is 2px short puts the second line into the first.
        def glyph_h(font):
            return font.get_ascent() - font.get_descent()

        step = glyph_h(font_n if size == "normal" else font_s)
        # THE 58px BUTTON (3 Dec 2026, three hotbar rows): two name lines, a cost line and the hotkey
        # no longer stack. Room above the hotkey is what's left; the name gives way first (one small
        # line), then the cost line goes (it's on hover anyway). Icons cover most slots; this is the
        # labelled-box fallback for anything with no art.
        floor = rect.bottom - pad - (glyph_h(font_s) if hotkey else 0)
        room = floor - y
        sub_h = glyph_h(font_s) if sub else 0
        if len(lines) * step + sub_h > room and len(lines) > 1:
            size, step = "small", glyph_h(font_s)
            lines = [name]                     # one line, cut with ".." below if it has to be
        if sub and len(lines) * step + sub_h > room:
            sub = None
        for line in lines:
            out.append((self.renderer.truncate(line, inner, size=size), (rect.x + pad, y), size))
            y += step

        if sub:
            out.append((self.renderer.truncate(sub, inner, size="small"),
                        (rect.x + pad, y), "small"))

        if hotkey:
            w = font_s.size(hotkey)[0]
            out.append((hotkey, (rect.right - pad - w, rect.bottom - pad - glyph_h(font_s)), "small"))
        return out

    # ------------------------------------------------------------------------------------------------------
    # ICONS ON THE HOTBAR (Kyle, 15 Nov 2026: "ability icons on the combat hotbar instead of labelled boxes").
    # The ability's own art fills the slot, the hotkey sits in its corner, and its state reads at a glance the
    # way WoW's does: dark with the turns left in big numbers on cooldown, dark with "Form" when it needs another
    # form, blue when you can't pay for it. The name, reach, cost, cast speed and cooldown are on hover
    # (ui/ability_tooltip.py). An ability or consumable with no art keeps the old labelled box.
    # ------------------------------------------------------------------------------------------------------
    # gear last: an on-use trinket's ability draws the trinket's own icon (Character._sync_item_uses)
    _ICON_DIRS = ("assets/icons/abilities", "assets/icons/talents", "assets/icons/coa", "assets/icons/consumables",
                  "assets/icons/gear")
    _icon_cache = {}

    @classmethod
    def _icon_surface(cls, keys, size):
        """The first of `keys` with art on disk, scaled to size x size, or None."""
        from pathlib import Path
        for key in keys:
            if not key:
                continue
            ck = (key, size)
            if ck in cls._icon_cache:
                if cls._icon_cache[ck] is not None:
                    return cls._icon_cache[ck]
                continue
            surf = None
            for d in cls._ICON_DIRS:
                path = Path(d) / f"{key}.png"
                if path.exists():
                    try:
                        img = pygame.image.load(str(path))
                        img = img.convert_alpha() if pygame.display.get_surface() else img
                        surf = pygame.transform.smoothscale(img, (size, size))
                    except (pygame.error, ValueError):
                        surf = None
                    break
            cls._icon_cache[ck] = surf
            if surf is not None:
                return surf
        return None

    def _ability_icon(self, ability, size):
        return self._icon_surface((getattr(ability, "icon_id", None), getattr(ability, "ability_id", None)), size)

    def _consumable_icon(self, consumable, size):
        return self._icon_surface((getattr(consumable, "icon_id", None),), size)

    def _draw_icon_slot(self, screen, rect, surf, ready=True, shade=None, big=None, small=None, count=None,
                        hotkey=None):
        """One icon slot. Returns False (drawing nothing) when there's no art, so the caller draws its label."""
        if surf is None:
            return False
        inner = rect.inflate(-4, -4)
        pygame.draw.rect(screen, (12, 12, 16), rect)
        screen.blit(surf, inner.topleft)
        if shade is None and not ready:
            shade = (0, 0, 0, 165)
        if shade:
            veil = pygame.Surface(inner.size, pygame.SRCALPHA)
            veil.fill(shade)
            screen.blit(veil, inner.topleft)
        hover = rect.collidepoint(pygame.mouse.get_pos())
        border = COLOR_GOLD if hover else ((170, 170, 170) if ready else (90, 70, 70))
        pygame.draw.rect(screen, border, rect, 2)

        def text(value, font_size, colour, anchor, at):
            font = self.renderer._get_font(font_size=font_size)
            img = font.render(str(value), True, colour)
            shadow = font.render(str(value), True, (0, 0, 0))
            r = img.get_rect(**{anchor: at})
            for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
                screen.blit(shadow, r.move(dx, dy))
            screen.blit(img, r)

        if big is not None:
            text(big, 32, (255, 255, 255), "center", inner.center)
        if small:
            text(small, 14, (255, 120, 110), "midbottom", (inner.centerx, inner.bottom - 3))
        if count is not None and count != 1:
            text(count, 16, (255, 255, 255), "bottomright", (inner.right - 3, inner.bottom - 2))
        if hotkey:
            text(hotkey, 14, (220, 220, 255), "topleft", (inner.x + 3, inner.y + 2))
        return True

    def _draw_ability_icon_slot(self, screen, rect, ability, player, hotkey=None):
        surf = self._ability_icon(ability, rect.w - 4)
        if surf is None:
            return False
        big = small = shade = None
        ready = ability.is_usable_by(player)
        if not ability.is_available():
            big = ability.turns_remaining
        elif not ability.is_form_ready(player):
            small = "Stance" if getattr(player, "current_stance", None) else "Form"
        elif not ready and ability.is_form_ready(player) and ability.is_ranged_weapon_ready(player):
            shade = (30, 50, 150, 120)          # can't pay for it: WoW's blue
        self._draw_icon_slot(screen, rect, surf, ready=ready, shade=shade, big=big, small=small, hotkey=hotkey)
        if getattr(ability, "lower_rank", None):
            from ui.screens.skills_screen import draw_rank_badge
            draw_rank_badge(screen, self.renderer.bold(12), ability.lower_rank, rect)
        return True

    def _draw_slot_label(self, screen, rect, name, sub=None, sub_color=None, hotkey=None):
        placed = self._fit_slot_label(rect, name, sub, hotkey)
        for i, (text, pos, size) in enumerate(placed):
            is_hotkey = hotkey is not None and i == len(placed) - 1
            is_sub = sub is not None and i == len(placed) - (2 if hotkey else 1)
            color = COLOR_BLUE if is_hotkey else (sub_color if is_sub else COLOR_WHITE)
            self.renderer.draw_text(screen, text, pos, size=size, color=color)

    def _draw_secondary_resource(self, screen, player, pos):
        """Draw the class's secondary resource bar. Returns height consumed."""
        from combat.abilities import get_class_secondary_resource
        secondary = get_class_secondary_resource(player.char_class)
        if not secondary or not hasattr(player, "get_resource"):
            return 0

        x, y = pos
        current = player.get_resource(secondary)
        maximum = player.get_resource_max(secondary)
        if not maximum:
            return 0

        label = secondary.value.replace("_", " ").title()
        color = self.SECONDARY_RESOURCE_COLORS.get(secondary.value, (180, 180, 180))
        self.renderer.draw_text(screen, f"{label}:", (x, y))
        if secondary.value == "runes":
            from ui.rune_pips import draw_rune_pips
            draw_rune_pips(screen, player, pygame.Rect(x + 60, y, 180, 18))
            return 35
        if secondary.value == "tide":
            # the Tideglass, not pips (Kyle, 20 Dec 2026: "No little plips like combo. Something cool")
            from ui import tideglass
            if tideglass.ready():
                used = tideglass.draw_tideglass(screen, player, pygame.Rect(x + 52, y - 6, 196, 26))
                rect = pygame.Rect(x + 52, y - 6, 196, used)
                try:
                    if rect.collidepoint(pygame.mouse.get_pos()):
                        self._tide_hover = (rect, tideglass.tooltip_lines(player))
                    elif getattr(self, "_tide_hover", None) and self._tide_hover[0] == rect:
                        self._tide_hover = None
                except Exception:                                  # noqa: BLE001
                    pass
                return max(35, used + 6)
        self.renderer.draw_health_bar(screen, (x + 60, y), current, maximum,
                                      width=180, height=18, bar_color=color)
        return 35

    def _draw_status_effects(self, screen, combatant, pos, max_width=240):
        """Draw a row of active effect chips. Returns the height consumed so
        the caller can advance its layout cursor."""
        if not hasattr(combatant, "get_effects_summary"):
            return 0
        # Hidden carriers (a talent's or trinket's proc rider) stay hidden; everything else is
        # shown, and each chip is registered so hovering it says what it does.
        from combat.form_buff import shown_effects
        live = shown_effects(combatant, include_over_time=True)
        def _turns(e):
            if getattr(e, "is_posture", False):
                return ""
            if getattr(e, "absorb", 0):
                return e.absorb
            # an encounter state that lasts until something changes it (Hardened Shell, Heavy Gravity): no timer
            if e.duration >= 99:
                return ""
            return e.duration
        effects = [(e.name, _turns(e), e.effect_type, e) for e in live]
        if not effects:
            return 0

        x0, y0 = pos
        x, y = x0, y0
        chip_h = 20
        row_count = 1

        for name, turns, effect_type, effect in effects:
            color = self.EFFECT_COLORS.get(effect_type, (170, 170, 170))

            # Abbreviate long names so chips stay readable - the turn counter
            # is the part that actually matters at a glance.
            short = name if len(name) <= 14 else name[:13] + "."
            label = f"{short} {turns}".rstrip()
            text_w = self.renderer.font_normal.size(label)[0]
            chip_w = text_w + 10

            # Wrap to a second row rather than running off the panel.
            if x + chip_w > x0 + max_width and x > x0:
                x = x0
                y += chip_h + 3
                row_count += 1

            rect = pygame.Rect(x, y, chip_w, chip_h)
            # Dim fill, bright border/text - readable without dominating.
            pygame.draw.rect(screen, (color[0] // 4, color[1] // 4, color[2] // 4), rect)
            pygame.draw.rect(screen, color, rect, 1)
            self.renderer.draw_text(screen, label, (x + 5, y + 2), color=color)
            self._effect_hits.append((rect, effect, combatant))

            x += chip_w + 4

        return row_count * (chip_h + 3) + 4

    #: Tile size the enemy art is scaled against in combat - the same 48 the dungeon floor uses,
    #: so a creature is about the size in a fight that it was on the tile you walked into. This
    #: was 34 while the art could overrun the combat log; now that the clamp below guarantees the
    #: strip stays inside its budget, a boss can ask for its full 4 tiles and simply get trimmed
    #: to whatever is left. Trash goes from 58px to 82px, which is the difference between a
    #: thumbnail and a creature you can actually read.
    #: 40, was 48. Kyle, 2026-10-31: "shift the enemy stuff up... and reduce the sprite size
    #: slightly." Everything below the enemy strip is positioned off its bottom pixel, so this
    #: and the y=8 start below are both really gifts to the combat log.
    ENEMY_ART_TILE = 40

    #: Vertical room the combat log needs before it starts overlapping the hotbar: the gold
    #: "Combat Log" heading plus the MINIMUM three wrapped lines the log will shrink to before
    #: it refuses to shrink further (see the clamp in render()). This used to reserve eight,
    #: which is what the log wanted rather than what it needs, and the difference was being
    #: taken out of the creature art for no gain - the log then drew its eight lines straight
    #: under the party cards anyway.
    LOG_MIN_H = 25 + 3 * 25 + 10 + 20

    def _draw_enemy_strip(self, screen):
        """
        Enemies laid out side by side across the top of the screen, each in
        their own name-plate + bar card (FF Mythic Quest reference layout:
        "Hot Wings" / "Hot Wings" side by side up top). Replaces the old
        stacked right-side column so a multi-enemy pull reads left-to-right
        instead of top-to-bottom.
        """
        self._enemy_card_rects = []
        enemies = self.combat_engine.enemies
        if not enemies:
            return 190  # nothing to draw - fall back to the old fixed value
        # THE DEAD LEAVE THE STRIP (Kyle, 16 Nov 2026: "when we kill adds in a boss, they should vanish from the
        # bar"). A fight that's still on shows only who's standing, so a boss's adds drop away as they die and the
        # rest close up; once nobody is left (the result screen) the whole pull is shown, greyed.
        standing = [e for e in enemies if e.is_alive()]
        enemies = standing or enemies

        # FIVE FIT ACROSS (Kyle, 16 Nov 2026, with a fifth Jaedenar Felhound cut off at the right edge: "i like 5
        # enemies but we need to ensure they fit!"). Cards were a fixed 260 wide, so five ran 100px off the screen;
        # they now shrink to fit, the way the party strip's cards do.
        # FRONT ROW ON THE LEFT, BACK ROW ON THE RIGHT (Kyle, 27 Nov 2026: "it's hard to tell who's in what row"),
        # the same order as the party strip, with a gap between. Each card says its row under the bar.
        from combat import rows as _rows
        e_front = [e for e in enemies if _rows.row_of(e) == _rows.FRONT_ROW]
        e_back = [e for e in enemies if e not in e_front]
        enemies = e_front + e_back
        e_gap = 30 if e_front and e_back else 0
        card_gap = 20 if len(enemies) <= 4 else 14
        edge = SCREEN_WIDTH - 30 - self.TIMELINE_W        # the turn order's column is past here
        card_w = min(260, (edge - 20 - (len(enemies) - 1) * card_gap - e_gap) // len(enemies))
        total_w = len(enemies) * card_w + (len(enemies) - 1) * card_gap + e_gap
        start_x = max(20, min((SCREEN_WIDTH - total_w) // 2, edge - total_w))
        y = 8          # was 20 - "shift the enemy stuff up" (Kyle, 2026-10-31)
        max_bottom = y  # tracks the lowest pixel any card actually reaches
        big = self._big_foes()
        if big and len(enemies) == 1:
            # ONE BIG ONE, AND ITS NAME'S OVER ITS HEAD (Kyle, 27 Dec 2026: "its weird that a large rare pushes itself to the right when its not under its hp tab").
            # It stands to the right of the log, so its bar does too.
            start_x = min(edge - card_w, (self.BOSS_ART_X + edge + 20) // 2 - card_w // 2)

        for i, foe in enumerate(enemies):
            x = start_x + i * (card_w + card_gap) + (e_gap if foe in e_back else 0)
            alive = foe.is_alive()
            is_acting = self.combat_engine.current_actor is foe

            if not alive:
                name_color = (110, 110, 110)
                suffix = "  (dead)"
            elif is_acting:
                name_color = COLOR_GOLD
                suffix = "  <-"
            else:
                name_color = (255, 138, 118)
                suffix = ""

            # a dark plate behind the words, so they read over sand and snow as well as they do over a cave (26 Dec 2026)
            back = pygame.Surface((card_w + 16, 82 if alive else 46), pygame.SRCALPHA)
            pygame.draw.rect(back, (8, 10, 22, 165), back.get_rect(), border_radius=6)
            screen.blit(back, (x - 8, y - 8))
            # Name plate, centered over the card.
            #
            # ONE LINE, NOT TWO. Kyle, 2026-10-31: "we could have something like Boss Name (lvl x)
            # which would completely remove an additional layer." The level used to sit on its own
            # line under the name, and everything below this strip - bars, status chips, creature
            # art, the combat log - is positioned off the bottom pixel the card reports, so that
            # line cost 20px to every fight on screen whether or not the fight needed it. A boss
            # with status effects is exactly where the strip runs out of room and the art gets
            # scaled down, so the 20px is worth more there than anywhere else.
            # A name that won't fit its card drops to the small font, and past that loses letters, so two plates
            # never run into each other.
            plate, size = f"{getattr(foe, '_called', None) or foe.name} (Lvl {foe.level}){suffix}", "normal"
            if self.renderer.font_normal.size(plate)[0] > card_w:
                size = "small"
                if self.renderer.font_small.size(plate)[0] > card_w:
                    while len(plate) > 4 and self.renderer.font_small.size(plate + "...")[0] > card_w:
                        plate = plate[:-1]
                    plate = plate.rstrip() + "..."
            self.renderer.draw_text(screen, plate, (x + card_w // 2, y), size=size, color=name_color, center=True)

            bar_y = y + 22
            self.renderer.draw_health_bar(screen, (x, bar_y),
                                          max(0, foe.current_health), foe.max_health,
                                          width=card_w, height=16,
                                          bar_color=COLOR_GREEN if alive else (70, 70, 70))

            card_bottom = bar_y + 22

            # ROW AND TARGET, one small line: what row it stands in, and who it's on (sticky aggro, Kyle 27 Nov 2026).
            if alive:
                is_back = foe in e_back
                row_txt = "Back row" if is_back else "Front row"
                self.renderer.draw_text(screen, row_txt, (x, card_bottom - 4), font_size=12,
                                        color=(150, 185, 235) if is_back else (235, 170, 100))
                on = self.combat_engine.aggro_target(foe) if hasattr(self.combat_engine, "aggro_target") else None
                if on is not None:
                    from combat.tank_stance import in_tank_posture
                    on_txt = f"on {on.name}"
                    font = self.renderer._get_font(None, 12)
                    while len(on_txt) > 4 and font.size(on_txt)[0] > card_w // 2:
                        on_txt = on_txt[:-1]
                    self.renderer.draw_text(screen, on_txt, (x + card_w - font.size(on_txt)[0], card_bottom - 4),
                                            font_size=12,
                                            color=(120, 220, 120) if in_tank_posture(on) else (255, 140, 110))
                card_bottom += 12
                # YOUR THREAT on it, WoW's target-frame number, for whoever's turn it is (else the hero)
                if hasattr(self.combat_engine, "threat_pct"):
                    me = self._acting_member() or getattr(self.state_manager, "player", None)
                    pct = self.combat_engine.threat_pct(foe, me) if me is not None else None
                    if pct is not None:
                        held = on is me
                        t_txt = f"{me.name}: holding it" if held else f"{me.name}'s threat: {pct}%"
                        font = self.renderer._get_font(None, 12)
                        while len(t_txt) > 6 and font.size(t_txt)[0] > card_w:
                            t_txt = t_txt[:-1]
                        self.renderer.draw_text_shadow(screen, t_txt,
                                                       (x + (card_w - font.size(t_txt)[0]) // 2, card_bottom - 2),
                                                       font, color=(120, 220, 120) if held else threat_colour(pct))
                        card_bottom += 13

            # Mana bar - only for casters (max_mana > 0). Thinner than the
            # HP bar and no numeric overlay so a row of mixed melee/caster
            # enemies doesn't get visually noisy; the color read (full vs
            # drained blue sliver) is the point, not exact numbers.
            if getattr(foe, "max_mana", 0) > 0:
                mana_y = card_bottom
                self.renderer.draw_health_bar(screen, (x, mana_y),
                                              max(0, foe.current_mana), foe.max_mana,
                                              width=card_w, height=8,
                                              bar_color=COLOR_BLUE if alive else (60, 60, 70),
                                              show_text=False)
                card_bottom = mana_y + 12

            if alive:
                effects_h = self._draw_status_effects(screen, foe, (x, card_bottom), max_width=card_w)
                card_bottom += effects_h

            # THE CREATURE ITSELF. Combat drew no creature art at all - a fight was two name
            # plates and some bars - so this is the first place the player actually sees what
            # they are fighting. Under the card rather than over it, so the bars stay the thing
            # you read at a glance and the art is what you look at between turns. A dead foe is
            # greyed rather than removed, so the strip does not reflow mid-fight.
            #
            # monster_type, NOT "template". Monster.__init__ stores the templates.json key as
            # monster_type; there is no .template. The first version of this line read .template
            # via getattr and so passed None for every enemy in the game - name rules still
            # fired, so most creatures looked right, but anything that resolves by stat template
            # fell through to DEFAULT and drew as a human bandit IN COMBAT ONLY, while the same
            # creature drew correctly on the dungeon floor two seconds earlier. qa_creature_sprites
            # now asserts the attribute exists so renaming it breaks a check instead of the art.
            art = None if big else \
                get_creature_sprite(getattr(foe, "_looks_like", None) or foe.name, getattr(foe, "monster_type", None),
                                    self.ENEMY_ART_TILE, bool(getattr(foe, "is_boss", False)))
            if art is not None:
                # THE ART MUST NOT COST THE COMBAT LOG ITS SPACE. Everything below this strip is
                # positioned off the bottom pixel it reports, and the log is a fixed-height block
                # sitting directly above the hotbar. Before there was any art the strip bottomed
                # out around y=160 and the log cleared the hotbar by ~90px; a 4-tile boss plus two
                # rows of status chips eats all of that and draws the log underneath the buttons.
                # So the art gets whatever room is genuinely left and is scaled down to fit it,
                # rather than a fixed size that happens to fit the cases I looked at.
                # The art must leave the log its MINIMUM. Everything under the enemy strip is
                # positioned off card_bottom, and the log now ends at the party cards rather
                # than running under them, so the real ceiling is the party strip - not the
                # hotbar, which is another card-height further down.
                room = self._party_strip_top() - self.LOG_MIN_H - card_bottom - 10
                if art.get_height() > room:
                    if room < 24:
                        art = None          # no honest room at all - bars beat a smear
                    else:
                        k = room / art.get_height()
                        art = pygame.transform.smoothscale(
                            art, (max(1, round(art.get_width() * k)), max(1, round(room))))
            if art is not None:
                if not alive:
                    # 90 is 35% brightness, which on this screen's near-black panel left a dead
                    # foe as a barely-visible smudge. Dead should read as drained, not deleted.
                    art = art.copy()
                    art.fill((125, 125, 135, 255), special_flags=pygame.BLEND_RGBA_MULT)
                art_rect = art.get_rect(midtop=(x + card_w // 2, card_bottom + 6))
                screen.blit(art, art_rect)
                card_bottom = art_rect.bottom + 4

            max_bottom = max(max_bottom, card_bottom)
            if alive:
                self._enemy_card_rects.append((pygame.Rect(x, y, card_w, card_bottom - y), foe))

        return max_bottom

    def _render_ability_tooltip(self, screen, ability, pos):
        """Hover tooltip for an ability. ONE implementation, in ui/ability_tooltip.py -
        this used to be a 40-line copy of the same box drawn in two other screens.
        """
        from ui.ability_tooltip import draw_ability_tooltip
        # the one whose bar it is: Diego's Scrap Shot estimates off Diego's gear, not the hero's
        caster = self._acting_member() or getattr(self.state_manager, "player", None)
        draw_ability_tooltip(self.renderer, screen, ability, pos, caster)

    def _draw_stance_selector(self, screen, player):
        """Warrior-only stance buttons on the right edge (see
        combat/stances.py). player here is whatever _acting_member()
        resolved to in render() - "whoever's turn it is", not necessarily
        the hero, matching how the hotbar above it already works for any
        party member's turn. Draws nothing for the other 8 classes since
        current_stance is None for them.
        """
        if getattr(player, "current_stance", None) is None:
            return

        from combat.stances import STANCES, get_stance
        for stance_id, rect in self.stance_positions.items():
            stance = STANCES[stance_id]
            usable = player.can_use_stance(stance_id)
            is_current = player.current_stance == stance_id

            if is_current:
                bg, border = (60, 50, 20), COLOR_GOLD
            elif usable:
                bg, border = (30, 30, 40), COLOR_WHITE
            else:
                bg, border = (20, 20, 20), (60, 60, 60)  # locked - not this level yet

            pygame.draw.rect(screen, bg, rect)
            pygame.draw.rect(screen, border, rect, 2 if is_current else 1)

            label = stance["name"]
            if not usable:
                label += f" (Lv{stance['level_req']})"
            text_color = COLOR_WHITE if usable else (100, 100, 100)
            self.renderer.draw_text(screen, label, (rect.x + 8, rect.y + 11),
                                    size="normal", color=text_color)

    def _hotbar_panel_top(self):
        """The real top edge of the hotbar panel, computed from the actual
        button rects rather than a guessed constant. Single source of truth
        for anything that needs to sit just above the hotbar (party strip,
        combat log sizing) - was two separate hardcoded numbers (this and
        the old SCREEN_HEIGHT-180 in _draw_party_strip) that drifted apart
        the moment the panel's real height changed, causing the party
        strip to overlap the hotbar (Kyle's screenshot)."""
        if not self.hotbar_positions:
            return SCREEN_HEIGHT - 170
        return min(r.top for r in self.hotbar_positions) - 10

    PARTY_CARD_H = 140
    #: the FRONT ROW / BACK ROW band over the party cards (Kyle, 27 Nov 2026: "it's hard to tell who's in what row")
    ROW_HEADER_H = 18

    def _party_strip_top(self):
        """The top edge of the party cards, or the hotbar's top when there are none.

        The combat log is drawn ABOVE this and has to stop here. It used to draw a fixed eight
        lines from wherever the enemy strip ended, with no idea the party cards existed, so a
        full party simply covered the bottom half of the log (Kyle, 2026-10-31: "we loose a lot
        of text when this happens"). Same single-source-of-truth argument as
        _hotbar_panel_top right above - a second hardcoded number here is how those two drifted
        apart last time.
        """
        party = self.state_manager.get_party()
        if not party or not party.members:
            return self._hotbar_panel_top()
        top = self._hotbar_panel_top() - 10 - self.PARTY_CARD_H - self.ROW_HEADER_H
        rows = self._pet_chip_rows()
        if rows:
            top -= rows * (self.PET_CHIP_H + 4) + 2
        return top

    #: Height of one pet chip. Pets get a compact row above the party cards rather than a full
    #: card: they have no gear, no talents and no resource bar worth the space, and a sixth
    #: full-width card would squeeze a five-person party's cards below readable.
    PET_CHIP_H = 30

    #: Most chips on one line before wrapping. Kyle, 2026-10-31: "will this work for
    #: necromancer who has many pets". A Necromancer commands four, and a party could in
    #: principle field several pet classes at once, so the row wraps instead of squeezing
    #: twenty chips into something unreadable.
    PET_CHIPS_PER_ROW = 5

    def _pet_chip_rows(self):
        n = len(self._living_pets())
        return 0 if not n else -(-n // self.PET_CHIPS_PER_ROW)

    def _living_pets(self):
        engine = getattr(self, "combat_engine", None)
        if engine is None:
            return []
        return [p for p in getattr(engine, "pets", []) if p.is_alive()]

    def _draw_pet_chips(self, screen, acting):
        """Name, level and an HP bar for each active summon.

        Kyle, 2026-10-31: "so pets dont show anything, tried warlock." They never
        did. A pet is an ally everywhere that matters - turn order, is_ally,
        living_allies, a valid heal target - but every piece of combat UI read
        either party.members or combat_engine.allies, and a pet is in neither
        (they live in combat_engine.pets). So the Imp took turns, took damage and
        could die with nothing on screen ever mentioning it.
        """
        pets = self._living_pets()
        self._pet_chip_rects = []
        if not pets:
            return
        rows = self._pet_chip_rows()
        per_row = -(-len(pets) // rows)
        top = (self._hotbar_panel_top() - 10 - self.PARTY_CARD_H - self.ROW_HEADER_H
               - rows * (self.PET_CHIP_H + 4) - 2)
        for i, pet in enumerate(pets):
            r, c = divmod(i, per_row)
            in_row = min(per_row, len(pets) - r * per_row)
            chip_w = min(240, (SCREEN_WIDTH - 40 - (in_row - 1) * 12) // max(1, in_row))
            total_w = in_row * chip_w + (in_row - 1) * 12
            x0 = max(20, (SCREEN_WIDTH - total_w) // 2)
            rect = pygame.Rect(x0 + c * (chip_w + 12), top + r * (self.PET_CHIP_H + 4),
                               chip_w, self.PET_CHIP_H)
            is_acting = pet is acting
            self._pet_chip_rects.append((rect, pet))
            pygame.draw.rect(screen, (26, 34, 28), rect)
            pygame.draw.rect(screen, COLOR_GOLD if is_acting else (90, 120, 95), rect,
                             3 if is_acting else 1)
            label = f"{pet.name}  Lv {pet.level}"
            from ui.pet_face import pet_face
            face = pet_face(pet, rect.height - 4)
            inset = rect.height + 1 if face is not None else 7
            if face is not None:
                screen.blit(face, (rect.x + 2, rect.y + 2))
            self.renderer.draw_text(screen, label, (rect.x + inset, rect.y + 2),
                                    font_size=13,
                                    color=COLOR_GREEN if is_acting else (170, 200, 175))
            self.renderer.draw_health_bar(screen, (rect.x + inset, rect.y + 17),
                                          pet.current_health, pet.health,
                                          width=rect.width - inset - 7, height=10,
                                          bar_color=COLOR_GREEN)

    def _draw_threat_hover(self, screen):
        """Hovering an enemy shows its whole threat list (Kyle, 13 Dec 2026, WoW's way): everyone in the party, who
        it's on, and each one's threat as a share of what would turn it, with a bar."""
        if getattr(self, "hovered_ability", None) is not None or getattr(self, "hovered_effect", None) is not None:
            return
        if not hasattr(self.combat_engine, "threat_list"):
            return
        pos = getattr(self, "mouse_pos", None) or pygame.mouse.get_pos()
        hit = next((foe for rect, foe in getattr(self, "_enemy_card_rects", []) or [] if rect.collidepoint(pos)), None)
        if hit is None or not hit.is_alive():
            return
        # a pet that has never touched it is just noise in the list
        pets = set(getattr(self.combat_engine, "pets", []) or [])
        rows = [r for r in self.combat_engine.threat_list(hit) if not (r[0] in pets and r[1] <= 0 and not r[2])]
        if not rows:
            return
        from ui import theme
        w, row_h = 300, 22
        h = 36 + row_h * len(rows)
        x = min(pos[0] + 16, SCREEN_WIDTH - w - 6)
        y = min(pos[1] + 12, SCREEN_HEIGHT - h - 6)
        box = pygame.Rect(x, y, w, h)
        pygame.draw.rect(screen, (14, 13, 20), box)
        pygame.draw.rect(screen, theme.FRAME, box, 1)
        title = f"Threat on {hit.name}"
        font = self.renderer.font_small
        while len(title) > 12 and font.size(title)[0] > w - 20:
            title = title[:-1]
        self.renderer.draw_text(screen, title, (x + 10, y + 8), size="small", color=COLOR_GOLD)
        ty = y + 34
        for ally, pct, holds in rows:
            name = ally.name
            while len(name) > 4 and font.size(name)[0] > 110:
                name = name[:-1]
            self.renderer.draw_text(screen, name, (x + 10, ty), size="small",
                                    color=(120, 220, 120) if holds else COLOR_WHITE)
            bar = pygame.Rect(x + 126, ty + 4, 110, 10)
            pygame.draw.rect(screen, (40, 36, 48), bar)
            fill = 1.0 if holds else min(1.0, pct / 100.0)
            colour = (120, 220, 120) if holds else threat_colour(pct)
            if fill > 0:
                pygame.draw.rect(screen, colour, (bar.x, bar.y, max(1, int(bar.w * fill)), bar.h))
            pygame.draw.rect(screen, (90, 84, 100), bar, 1)
            label = "holding" if holds else f"{pct}%"
            lw = font.size(label)[0]
            self.renderer.draw_text(screen, label, (x + w - 10 - lw, ty), size="small", color=colour)
            ty += row_h

    def _draw_tide_hover(self, screen):
        """The Tideglass's hover: the tide and the last three changes with their reasons (ui/tideglass.py)."""
        hov = getattr(self, "_tide_hover", None)
        pos = getattr(self, "mouse_pos", None) or pygame.mouse.get_pos()
        if hov and hov[0].collidepoint(pos):
            from ui.market_widgets import draw_tooltip
            lines = [(hov[1][0], COLOR_GOLD)] + [(l, COLOR_WHITE) for l in hov[1][1:]]
            draw_tooltip(self.renderer, screen, lines, (pos[0], max(10, pos[1] - 18 * len(lines))), width=220)

    def _draw_pet_hover(self, screen):
        """A pet's stats on hover over its chip (Kyle, 1 Dec 2026: "Pets should have stats"; entities/pet.stat_card)."""
        pos = getattr(self, "mouse_pos", None) or pygame.mouse.get_pos()
        for rect, pet in getattr(self, "_pet_chip_rects", []) or []:
            if rect.collidepoint(pos) and hasattr(pet, "stat_card"):
                from ui.market_widgets import draw_tooltip
                owner = getattr(getattr(pet, "owner", None), "name", "")
                lines = [(f"{pet.name}, level {pet.level}", COLOR_GOLD)]
                if owner:
                    lines.append((f"{owner}'s pet", (170, 200, 175)))
                lines += [(f"{k}: {v}", COLOR_WHITE) for k, v in pet.stat_card()]
                draw_tooltip(self.renderer, screen, lines, (pos[0], max(10, pos[1] - 18 * len(lines))), width=240)
                return

    def _draw_party_strip(self, screen, acting):
        """
        Party cards laid out horizontally, sitting directly above the
        hotbar - mirrors the "Ryu / Phoebe" name+bar boxes sitting right
        above the command menu in the reference screenshot. Each card shows
        name, HP, resource, and a front/back row indicator so positioning
        is readable at a glance without needing a legend.
        """
        party = self.state_manager.get_party()
        members = party.members
        if not members:
            return

        from entities.party import FRONT_ROW
        from combat.abilities import get_class_resource, get_class_secondary_resource, ResourceType

        from combat import autoplay as _autoplay
        self._auto_tags = []
        strip_bottom = self._hotbar_panel_top() - 10  # clears the real hotbar panel top with a small gap
        card_h = self.PARTY_CARD_H
        card_gap = 12
        # TWO GROUPS, FRONT THEN BACK (Kyle, 27 Nov 2026: "it's hard to tell who's in what row"). The cards used to
        # sit in party order with only a border colour and a small tag to tell the rows apart. Now the front row
        # stands on the left under its own band, the back row on the right under its own, with a gap between.
        fronts = [m for m in members if getattr(m, "row", FRONT_ROW) == FRONT_ROW]
        backs = [m for m in members if m not in fronts]
        ordered = fronts + backs
        group_gap = 40 if fronts and backs else 0
        card_w = min(240, (SCREEN_WIDTH - 40 - (len(members) - 1) * card_gap - group_gap) // len(members))
        total_w = len(members) * card_w + (len(members) - 1) * card_gap + group_gap
        start_x = max(20, (SCREEN_WIDTH - total_w) // 2)
        y = strip_bottom - card_h
        xs = [start_x + i * (card_w + card_gap) + (group_gap if m in backs else 0) for i, m in enumerate(ordered)]

        for group, label, band, text_c in ((fronts, "FRONT ROW", (40, 36, 26), (222, 190, 120)),
                                           (backs, "BACK ROW", (20, 28, 48), (150, 175, 220))):
            if not group:
                continue
            gx0 = xs[ordered.index(group[0])]
            gx1 = xs[ordered.index(group[-1])] + card_w
            band_rect = pygame.Rect(gx0, y - self.ROW_HEADER_H, gx1 - gx0, self.ROW_HEADER_H - 3)
            pygame.draw.rect(screen, band, band_rect)
            pygame.draw.rect(screen, text_c, band_rect, 1)
            self.renderer.draw_text(screen, label, (band_rect.centerx, band_rect.y + 1), font_size=12,
                                    color=text_c, center=True)

        aggro = getattr(self.combat_engine, "aggro_summary", None)
        from combat.tank_stance import posture_name

        for i, member in enumerate(ordered):
            x = xs[i]
            is_acting = member is acting and self._acting_member() is not None
            is_front = getattr(member, "row", FRONT_ROW) == FRONT_ROW

            card_rect = pygame.Rect(x, y, card_w, card_h)

            # Front/back row visual distinction: front row cards sit flush
            # with a warm/brighter border and a slightly raised look (tanks
            # up close); back row cards get a cooler border and are inset
            # a few px, reading as "standing further back" without needing
            # a legend or text label.
            # navy for both rows; the edge says the row: gold in front, steel blue behind (blue and gold, 27 Nov)
            from ui import theme as _theme
            if is_front:
                border_color = (176, 142, 72) if not is_acting else COLOR_GOLD
                fill = (24, 30, 48)
                inset = 0
            else:
                border_color = _theme.STEEL if not is_acting else COLOR_GOLD
                fill = (18, 23, 38)
                inset = 6

            card_rect = pygame.Rect(x + inset, y + inset, card_w - inset * 2, card_h - inset * 2)

            if not member.is_alive():
                fill = (30, 30, 30)
                border_color = (90, 90, 90)

            pygame.draw.rect(screen, fill, card_rect)
            pygame.draw.rect(screen, border_color, card_rect, 3 if is_acting else 2)
            self._card_hits.append((card_rect, member))
            # an encounter warning aimed at this member (Satchel Charge on Kael): amber frame and a "!" tag, so the
            # player sees who it's on without reading the banner
            _warned = [w for w in (getattr(getattr(self, "combat_engine", None), "encounter_warnings", None)
                                   or {}).values() if w.get("target") is member]
            if _warned and member.is_alive():
                pygame.draw.rect(screen, (240, 170, 60), card_rect.inflate(6, 6), 2)
                t = _warned[0].get("turns")
                tag = f"! {t}" if t is not None else "!"
                tw = self.renderer.font_small.size(tag)[0] + 10
                tag_rect = pygame.Rect(card_rect.right - tw - 4, card_rect.y - 10, tw, 18)
                pygame.draw.rect(screen, (60, 32, 10), tag_rect)
                pygame.draw.rect(screen, (240, 170, 60), tag_rect, 1)
                self.renderer.draw_text(screen, tag, (tag_rect.centerx, tag_rect.y + 1), color=(255, 215, 140),
                                        size="small", center=True)

            # somebody who on Auto-Battle wears a tag, and clicking it takes them back for this fight (combat/autoplay.py)
            if _autoplay.is_on(member, party.player) and member.is_alive():
                auto = _autoplay.acting_auto(self.combat_engine, member)
                word, tone = ("AUTO", (120, 200, 235)) if auto else ("YOU", (236, 206, 130))
                tag_rect = pygame.Rect(0, 0, self.renderer.font_small.size(word)[0] + 12, 18)
                tag_rect.topright = (card_rect.right - (42 if _warned else 6), card_rect.y + 5)
                pygame.draw.rect(screen, (14, 18, 30), tag_rect, border_radius=4)
                pygame.draw.rect(screen, tone, tag_rect, 1, border_radius=4)
                self.renderer.draw_text(screen, word, (tag_rect.centerx, tag_rect.y + 1), color=tone, size="small", center=True)
                self._auto_tags.append((tag_rect, member))

            tx = card_rect.x + 8
            ty = card_rect.y + 6

            name_color = (120, 120, 120) if not member.is_alive() else (COLOR_GREEN if is_acting else COLOR_WHITE)
            # The row is in the band above now, so this line says what matters in a fight: the tank posture, and
            # how many enemies are on this character (Kyle, 27 Nov 2026: show threat).
            posture = posture_name(member)
            if not posture:
                # any form or stance, not only a tank's (combat/form_buff.py): Accursed Form, Shadowform, Tree of Life
                from combat.form_buff import form_tag
                posture = form_tag(member)
            # plain words: the game font has no arrow glyphs, so the old \u25b2/\u25bc drew as empty boxes
            row_tag = posture or ("Front row" if is_front else "Back row")
            row_color = (150, 200, 255) if posture else ((200, 130, 60) if is_front else (110, 150, 210))
            aggro_txt, aggro_c = "", None
            if aggro is not None and member.is_alive():
                holding, total, near = aggro(member)
                if holding:
                    aggro_txt, aggro_c = f"AGGRO {holding}/{total}", ((120, 220, 120) if posture else (255, 110, 90))
                elif hasattr(self.combat_engine, "highest_threat_pct"):
                    # WoW's threat number: 100% is where an enemy turns to you
                    pct = self.combat_engine.highest_threat_pct(member)
                    if pct > 0:
                        aggro_txt, aggro_c = f"Threat {pct}%", threat_colour(pct)

            # Name and row tag get their own lines (rather than squeezed
            # side by side) so neither gets clipped or overlaps the next
            # card at small card widths (4-5 person parties).
            self.renderer.draw_text_shadow(screen, member.name, (tx, ty - 1), self.renderer.bold(16), color=name_color)
            ty += 18
            self.renderer.draw_text(screen, row_tag, (tx, ty), font_size=13, color=row_color)
            if aggro_txt:
                aw = self.renderer._get_font(None, 13).size(aggro_txt)[0]
                self.renderer.draw_text(screen, aggro_txt, (card_rect.right - 8 - aw, ty), font_size=13, color=aggro_c)
            ty += 16

            bar_w = card_rect.width - 16

            # HP bar - numbers shown (show_text=True) so you can read exact
            # current/max at a glance instead of eyeballing bar length.
            self.renderer.draw_health_bar(screen, (tx, ty), member.current_health,
                                          member.health, width=bar_w, height=16,
                                          bar_color=COLOR_GREEN, show_text=True)
            ty += 19

            resource = get_class_resource(member.char_class, member)
            secondary = get_class_secondary_resource(member.char_class)
            pools = {
                ResourceType.MANA: (member.current_mana, member.mana, COLOR_BLUE, "Mana"),
                ResourceType.RAGE: (member.current_rage, member.max_rage, COLOR_RED, "Rage"),
                ResourceType.ENERGY: (member.current_energy, member.max_energy, COLOR_YELLOW, "Energy"),
                ResourceType.FORCE: (round(member.current_rage), member.max_rage, (222, 150, 64), "Force"),
            }

            def draw_resource_bar(rtype):
                """Draw one resource's bar with its name labeled on the bar
                itself (Kyle: "it should state WHAT resource is consumed") -
                covers both the primary pool (mana/rage/energy, via the
                fixed dict above) and any secondary/dict-backed pool (e.g.
                Stormbringer's Static, Primalist's Rage-as-secondary) via
                get_resource/get_resource_max, which already handles both
                storage shapes uniformly."""
                nonlocal ty
                if rtype in pools:
                    current, maximum, color, label = pools[rtype]
                else:
                    current = member.get_resource(rtype) if hasattr(member, "get_resource") else 0
                    maximum = member.get_resource_max(rtype) if hasattr(member, "get_resource_max") else 0
                    color = self.SECONDARY_RESOURCE_COLORS.get(
                        getattr(rtype, "value", rtype), COLOR_WHITE)
                    label = getattr(rtype, "value", str(rtype)).replace("_", " ").title()
                if not maximum:
                    return
                from combat.abilities import shows_combo_points, combo_points, COMBO_POINTS_MAX
                if shows_combo_points(member.char_class, rtype):
                    # five pips, not a 0-100 bar (Kyle, 27 Nov 2026: "Combo points should only go to 5")
                    pts = combo_points(current)
                    self.renderer.draw_text(screen, f"Combo points {pts}/{COMBO_POINTS_MAX}", (tx, ty),
                                            font_size=11, color=color)
                    pip_w = (bar_w - (COMBO_POINTS_MAX - 1) * 4) // COMBO_POINTS_MAX
                    for k in range(COMBO_POINTS_MAX):
                        r = pygame.Rect(tx + k * (pip_w + 4), ty + 13, pip_w, 12)
                        pygame.draw.rect(screen, color if k < pts else (40, 34, 30), r)
                        pygame.draw.rect(screen, (90, 80, 70), r, 1)
                    ty += 29
                    return
                if getattr(rtype, "value", rtype) == "tide":
                    # THE TIDEGLASS, not a bar or pips (Kyle, 20 Dec 2026: "No little plips like combo. Something
                    # cool"; ui/tideglass.py). Hovering it lists the last three changes and why.
                    from ui import tideglass
                    if tideglass.ready():
                        self.renderer.draw_text(screen, f"Tide {int(current)}/{int(maximum)}", (tx, ty),
                                                font_size=11, color=color)
                        gw = min(bar_w, int(17 * tideglass.FRAME_ASPECT))
                        rect = pygame.Rect(tx + (bar_w - gw) // 2, ty + 12, gw, 17)
                        used = tideglass.draw_tideglass(screen, member, rect)
                        rect.height = used
                        try:
                            pos = getattr(self, "mouse_pos", None) or pygame.mouse.get_pos()
                            if rect.collidepoint(pos):
                                self._tide_hover = (rect, tideglass.tooltip_lines(member))
                        except Exception:                          # noqa: BLE001
                            pass
                        ty += 12 + used + 1
                        return
                if getattr(rtype, "value", rtype) == "runes":
                    # FOUR PIPS IN THEIR ELEMENTS' COLOURS, oldest first (combat/rune_elements.py, 3 Dec 2026)
                    from ui.rune_pips import draw_rune_pips
                    self.renderer.draw_text(screen, f"Runes {int(current)}/{int(maximum)}", (tx, ty),
                                            font_size=11, color=color)
                    draw_rune_pips(screen, member, pygame.Rect(tx, ty + 13, bar_w, 12))
                    ty += 29
                    return
                self.renderer.draw_text(screen, label, (tx, ty), font_size=11, color=color)
                self.renderer.draw_health_bar(screen, (tx, ty + 12), current, maximum,
                                              width=bar_w, height=14,
                                              bar_color=color, show_text=True)
                ty += 29

            if resource:
                draw_resource_bar(resource)
            if secondary and secondary != resource:
                draw_resource_bar(secondary)

            # Buff/debuff/DoT/HoT row - real dedicated space now (was getting
            # squeezed into leftover px before and had nowhere to actually
            # draw). Wraps to a second row via _draw_buff_icons_mini's own
            # logic if needed; card_h has headroom for ~2 rows of chips.
            if not member.is_alive():
                self.renderer.draw_text(screen, "DOWN", (tx, ty), font_size=13, color=(200, 60, 60))
            else:
                self._draw_buff_icons_mini(screen, member, (tx, ty))

    def _draw_encounter_warnings(self, screen, top):
        """One quiet line under the enemy row for what's coming (engine.encounter_warnings, set by
        combat/encounters/base.warn). Kyle, 29 Nov 2026: "an indication something is happening or about to is
        important", then "we dont need massive warnings though? feels overkill". So: small amber text, no boxes, timed
        ones first with the turns left. Standing states that already show as chips on the enemy (Heavy Gravity, Hardened
        Shell) are marked quiet and stay off, and whoever a warning is aimed at gets the "! n" tag on their card.
        Returns the new bottom."""
        warnings = getattr(self.combat_engine, "encounter_warnings", None) or {}
        live = [w for w in warnings.values() if not w.get("quiet")]
        live.sort(key=lambda w: w.get("turns") is None)
        live = live[:3]
        if not live:
            return top
        font = self.renderer._get_font(None, 14)

        def line(ws):
            return "   |   ".join(w.get("text", "") + (f" ({w['turns']})" if w.get("turns") is not None else "")
                                  for w in ws)
        text = line(live)
        avail = self._log_right() - 40
        while font.size(text)[0] > avail and len(live) > 1:
            live = live[:-1]
            text = line(live)
        surf = font.render(text, True, (240, 185, 90))
        x = 40 + (avail - surf.get_width()) // 2
        if self.combat_background:                       # readable over a bright sky
            back = pygame.Surface((surf.get_width() + 16, surf.get_height() + 4), pygame.SRCALPHA)
            back.fill((6, 6, 10, 170))
            screen.blit(back, (x - 8, top + 2))
        screen.blit(surf, (x, top + 4))
        return top + 4 + surf.get_height() + 2

    # ------------------------------------------------------------------ a boss gets the right half of the screen
    # A boss used to be drawn under its own card in whatever height the log left over, which with warnings and pets up
    # was about 45 pixels. In a boss fight the log keeps to the left now and the boss stands beside it.
    BOSS_ART_X = 620

    def _big_foes(self):
        """The bosses that get drawn big: everyone standing who's a boss, up to three (more than that is a crowd). On the
        result screen, the ones that were."""
        foes = [e for e in self.combat_engine.enemies if getattr(e, "is_boss", False) or getattr(e, "_drawn_big", False)]          # (a boss's brother: combat/encounters/t2_hunts.py)
        foes = [e for e in foes if e.is_alive()] or foes
        return foes if len(foes) <= 3 else []

    def _log_right(self):
        """Where the log and the warnings over it stop: the turn order's column, or the boss."""
        return self.BOSS_ART_X - 24 if self._big_foes() else SCREEN_WIDTH - 40 - self.TIMELINE_W

    def _draw_big_foes(self, screen, top):
        """The bosses as tall as there's room for, and whoever's with them standing in front, smaller."""
        bosses = self._big_foes()
        rest = [e for e in self.combat_engine.enemies if e not in bosses and e.is_alive()]
        right = SCREEN_WIDTH - 40 - self.TIMELINE_W
        floor = self._party_strip_top() - 12
        high = floor - top - 8
        if high < 40:
            return
        wide = right - self.BOSS_ART_X
        side = min(wide * 2 // 5, 95 * len(rest)) if rest else 0
        slot = (wide - side) // len(bosses)
        spots = [(e, slot, high, self.BOSS_ART_X + slot * i + slot // 2) for i, e in enumerate(bosses)]
        if rest:
            each = side // len(rest)
            spots += [(e, each, min(high, 96), right - side + each * i + each // 2) for i, e in enumerate(rest)]
        for foe, w, h, x in spots:
            art = self._sized_art(foe, w - 8, h)
            if art is None:
                continue
            at = art.get_rect(midbottom=(x, floor))
            screen.blit(art, at)
            if foe.is_alive():
                self._enemy_card_rects.append((at, foe))

    def _sized_art(self, foe, wide, high):
        """A foe's picture fitted into wide x high, drained of colour if it's dead. Kept, since smoothscale isn't cheap."""
        look, alive = getattr(foe, "_looks_like", None) or foe.name, foe.is_alive()
        kind = getattr(foe, "monster_type", None)
        cache = self.__dict__.setdefault("_big_art", {})
        key = (look, kind, wide, high, alive)
        if key not in cache:
            art = get_creature_sprite(look, kind, 96, True)
            if art is not None:
                k = min(high / art.get_height(), wide / art.get_width())
                art = pygame.transform.smoothscale(art, (max(1, round(art.get_width() * k)), max(1, round(art.get_height() * k))))
                if not alive:
                    art.fill((125, 125, 135, 255), special_flags=pygame.BLEND_RGBA_MULT)
            if len(cache) > 24:
                cache.clear()
            cache[key] = art
        return cache[key]

    def _draw_encounter_track(self, screen, top):
        """What's coming, in order (combat/encounters/base.track): a small row of names, the one that's up lit."""
        t = getattr(self.combat_engine, "encounter_track", None)
        if not t or not t.get("steps"):
            return top
        font = self.renderer._get_font(None, 13)
        cells = [font.render(str(s), True, (250, 236, 200) if i == t["at"] else
                             ((225, 120, 100) if i in t["bad"] else (170, 162, 140))) for i, s in enumerate(t["steps"])]
        title = font.render(t["title"], True, (240, 185, 90))
        w = title.get_width() + 14 + sum(c.get_width() + 18 for c in cells)
        x = 40 + max(0, (self._log_right() - 40 - w) // 2)
        y = top + 4
        if self.combat_background:                       # on a dark strip, or it's lost on a bright painting
            back = pygame.Surface((title.get_width() + 14, title.get_height() + 4), pygame.SRCALPHA)
            back.fill((14, 12, 18, 190))
            screen.blit(back, (x - 7, y))
        screen.blit(title, (x, y + 2))
        x += title.get_width() + 14
        for i, c in enumerate(cells):
            box = pygame.Rect(x, y, c.get_width() + 12, c.get_height() + 4)
            back = pygame.Surface(box.size, pygame.SRCALPHA)
            back.fill((90, 60, 20, 210) if i == t["at"] else (18, 16, 22, 170))
            screen.blit(back, box)
            pygame.draw.rect(screen, (230, 180, 80) if i == t["at"] else (84, 78, 70), box, 1)
            screen.blit(c, (x + 6, y + 2))
            x = box.right + 6
        return y + cells[0].get_height() + 8

    # ------------------------------------------------------------------ a boss makes the party choose somebody
    def _encounter_choice(self):
        return getattr(self.combat_engine, "encounter_choice", None) if self.combat_engine is not None else None

    def _choice_layout(self):
        c = self._encounter_choice()
        n = len(c["options"])
        cw, ch, gap = 150, 150, 14
        w = max(520, n * cw + (n - 1) * gap + 48)
        box = pygame.Rect((SCREEN_WIDTH - w) // 2, (SCREEN_HEIGHT - 280) // 2, w, 280)
        x = box.centerx - (n * cw + (n - 1) * gap) // 2
        return box, [pygame.Rect(x + i * (cw + gap), box.y + 106, cw, ch) for i in range(n)]

    def _choice_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.mouse_pos = event.pos
            return
        c = self._encounter_choice()
        pick = None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pick = next((i for i, r in enumerate(self._choice_layout()[1]) if r.collidepoint(event.pos)), None)
        elif event.type == pygame.KEYDOWN and pygame.K_1 <= event.key < pygame.K_1 + len(c["options"]):
            pick = event.key - pygame.K_1
        if pick is None:
            return
        self.combat_engine.encounter_choice = None
        before = len(self.combat_engine.combat_log)
        c["then"](c["options"][pick])
        self.message_log.extend(self.combat_engine.combat_log[before:])

    def _render_choice(self, screen):
        c = self._encounter_choice()
        if c is None:
            return
        shade = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        shade.fill((10, 0, 0, 165))
        screen.blit(shade, (0, 0))
        box, cards = self._choice_layout()
        pygame.draw.rect(screen, (26, 14, 16), box, border_radius=6)
        pygame.draw.rect(screen, (190, 60, 50), box, 2, border_radius=6)
        for text, size, colour, y in ((c["title"], 22, (255, 205, 150), 18), (c["text"], 14, (215, 200, 185), 56)):
            s = self.renderer._get_font(None, size).render(text, True, colour)
            screen.blit(s, (box.centerx - s.get_width() // 2, box.y + y))
        mouse = getattr(self, "mouse_pos", None)
        for i, (who, r) in enumerate(zip(c["options"], cards)):
            hot = mouse is not None and r.collidepoint(mouse)
            pygame.draw.rect(screen, (70, 26, 24) if hot else (40, 24, 28), r, border_radius=5)
            pygame.draw.rect(screen, (240, 110, 80) if hot else (120, 80, 76), r, 2, border_radius=5)
            self.renderer.draw_class_portrait(screen, (r.centerx, r.y + 48), 34, self._timeline_face(who, 68),
                                              border_color=(200, 90, 70), border_width=2)
            for text, size, y in ((who.name, 15, 92), (f"{who.current_health:,} / {who.health:,}", 12, 114),
                                  (f"Press {i + 1}", 12, 130)):
                s = self.renderer._get_font(None, size).render(text, True, (235, 225, 210) if y == 92 else (175, 165, 155))
                screen.blit(s, (r.centerx - s.get_width() // 2, r.y + y))

    def render(self, screen):
        """Draw combat screen with redesigned layout."""
        self._affix_tip = None
        self._render_fight(screen)
        if self._affix_tip and self._affix_tip[0].collidepoint(pygame.mouse.get_pos()):      # hover the affixes to read what they do
            from ui.market_widgets import draw_tooltip as _tipcard
            _tipcard(self.renderer, screen, self._affix_tip[1], pygame.mouse.get_pos(), width=420)
        self._render_choice(screen)

    def _render_fight(self, screen):
        self._effect_hits = []
        self._card_hits = []
        if not self.combat_engine or (self._coop_guest() is not None and self._coop_mirror() is None):
            if not getattr(self, "_coop_gather_done", True) or self._coop_host() is not None or \
                    self._coop_guest() is not None:
                self._render_coop_gathering(screen)
            return

        # Targeting mode replaces the whole screen with a dedicated
        # highlight-and-click overlay - this MUST come before anything else
        # or the normal (non-clickable) roster draws on top of it and every
        # click lands on dead space instead of a target.
        if self.targeting_mode:
            self._render_targeting(screen)
            self._draw_effect_hover(screen)
            return

        # `player` here means "whoever is acting" - kept for the combat log
        # color-matching below, but the old dedicated left-side panel for
        # them is gone; they're just highlighted within the bottom party strip.
        player = self._acting_member() or self.state_manager.player
        living_enemies = self.combat_engine.living_enemies()
        enemy = living_enemies[0] if living_enemies else self.combat_engine.enemy

        # Background fills the whole screen first, everything else draws on
        # top. Falls back to nothing (default screen fill, whatever that is
        # upstream) if no background resolved - a missing/corrupt art file
        # degrades quietly rather than crashing combat.
        if self.combat_background:
            self._draw_backdrop(screen)

        # ===== TOP: ENEMY STRIP (horizontal, centered - FF Mythic Quest style) =====
        # Enemies sit side by side across the top of the screen instead of
        # stacked in a right-side column, matching the reference layout
        # (name plate + bar above each foe, left to right).
        enemy_strip_bottom = self._draw_enemy_strip(screen)
        # ===== ENCOUNTER WARNINGS (combat/encounters): what's coming, at whom, and in how many turns =====
        if self._big_foes():
            self._draw_big_foes(screen, enemy_strip_bottom)
        enemy_strip_bottom = self._draw_encounter_warnings(screen, enemy_strip_bottom)
        enemy_strip_bottom = self._draw_encounter_track(screen, enemy_strip_bottom)

        # ===== CENTER: COMBAT LOG =====
        # Use the actual available width between the two side panels instead
        # of a fixed 400px box, and word-wrap instead of truncating with "..."
        # so messages don't get cut off mid-sentence.
        log_left_edge = 40
        # the turn timeline takes a column down the right (docs/turn_timeline_design.md)
        log_right_edge = SCREEN_WIDTH - 40 - self.TIMELINE_W
        if self._big_foes():
            log_right_edge = self._log_right()
        log_width = log_right_edge - log_left_edge
        center_x = log_left_edge
        # The log used to start at a hardcoded y=190, sized for an enemy
        # with zero or one status effect. A heavily-buffed/debuffed foe's
        # effect chips wrap to a 2nd/3rd row and grow well past that fixed
        # point (confirmed: 3+ stacked effects on a 260px-wide card push
        # past y=175), silently drawing "Combat Log" and its first lines
        # underneath the enemy card. _draw_enemy_strip now returns the
        # actual bottom-most pixel it used, across every enemy card, so the
        # log always starts below whatever is really on screen instead of
        # guessing a fixed offset.
        center_y = enemy_strip_bottom + 20

        # Translucent backing panel behind the log text only. Enemy cards and
        # the hotbar already draw their own opaque backgrounds, but the log
        # text itself was drawn directly onto whatever's behind it - fine
        # against a flat fill, unreadable against a busy background image.
        # How many lines genuinely fit between the enemy strip and the party cards. Clamped so
        # a cramped layout still shows a few lines rather than none, and never more than the 8
        # this was always written for.
        LOG_LINE_H = 25
        room = self._party_strip_top() - (center_y + 32) - 14
        max_visible_lines = max(3, min(8, room // LOG_LINE_H))

        # THE NUMBERS STAY IN THE BOX (Kyle, 27 Nov 2026: "Shift combat text upwards slightly so all numbers remain
        # inside the combat text box. Darken the combat text background"). The box was 25 + lines + 10 tall but the
        # lines started 40 below its top, so the last line hung ~15px out of it; the heading gap is 32 now and the box
        # holds every line with a margin, on a darker fill.
        LOG_HEAD_GAP = 32
        if self.combat_background:
            log_panel_h = 8 + LOG_HEAD_GAP + max_visible_lines * LOG_LINE_H + 8
            log_panel = pygame.Rect(log_left_edge - 10, center_y - 8, log_width + 20, log_panel_h)
            panel_surf = pygame.Surface(log_panel.size, pygame.SRCALPHA)
            panel_surf.fill((6, 6, 10, 220))
            screen.blit(panel_surf, log_panel.topleft)

        self.renderer.draw_text(screen, "Combat Log", (center_x, center_y), font_size=20, color=COLOR_GOLD)
        # THE UNMAPPED's affixes on this fight (combat/encounters/unmapped.py), along the log's heading
        _um = next((sc for sc in getattr(self.combat_engine, "_encounters", []) or []
                    if type(sc).__name__ == "UnmappedRule"), None)
        if _um is not None and (_um.on or _um.curses or _um.blessed):
            from world.unmapped import affixes as _A
            _bits = []
            if _um.on:
                _bits.append("Affixes: " + ", ".join(_A.name(a) for a in _A.AFFIXES if a in _um.on))
            if _um.curses:
                _bits.append(f"{len(_um.curses)} curse{'s' if len(_um.curses) != 1 else ''}")
            if _um.blessed:
                _bits.append(f"{len(_um.blessed)} blessing{'s' if len(_um.blessed) != 1 else ''}")
            _txt = "  |  ".join(_bits)
            _f = self.renderer.font_small
            while _f.size(_txt)[0] > log_width - 200 and "," in _txt:
                _txt = _txt.rsplit(",", 1)[0] + "..."
            self.renderer.draw_text(screen, _txt, (log_right_edge - _f.size(_txt)[0], center_y + 8),
                                    size="small", color=(235, 190, 150))
            if _um.on:
                self._affix_tip = (pygame.Rect(log_right_edge - _f.size(_txt)[0] - 4, center_y + 2, _f.size(_txt)[0] + 8, 24),
                                   [(f"{_A.name(a)}: {_A.text(a)}", (222, 214, 196)) for a in _A.AFFIXES if a in _um.on])
        center_y += LOG_HEAD_GAP
        
        # Wrap each message to fit the available width, then take the last N
        # wrapped lines so the log still shows recent history even if some
        # messages spanned multiple lines.
        # Each message coloured for what it is, its numbers brighter, an area attack split into a short list
        # (ui/combat_log_format.py; Kyle, 26 Nov 2026: "Can we make combat text easier to read").
        from ui.combat_log_format import format_message, segments
        eng = self.combat_engine
        allies = [c.name for c in list(getattr(eng, "allies", [])) + list(getattr(eng, "pets", []))]
        enemies = [e.name for e in getattr(eng, "enemies", [])]
        all_wrapped_lines = []      # (text, palette, message index, is_continuation)
        for i, msg in enumerate(self.message_log):
            if msg.strip() == "---":
                continue
            palette, lines = format_message(msg, allies, enemies)
            first = True
            for raw in lines:
                indent = raw.startswith("    ")
                for k, line in enumerate(self.renderer.wrap_text(raw.strip(), log_width - (24 if indent else 0)
                                                                 - (18 if not first else 0))):
                    all_wrapped_lines.append((line, palette, i, not first or indent or k > 0))
                    first = False

        total = len(all_wrapped_lines)
        self._log_max_scroll = max(0, total - max_visible_lines)
        self.log_scroll = max(0, min(self.log_scroll, self._log_max_scroll))
        log_start = max(0, total - max_visible_lines - self.log_scroll)
        self._log_rect = pygame.Rect(log_left_edge - 10, center_y - 40, log_width + 20,
                                     40 + max_visible_lines * LOG_LINE_H + 18)
        shown = all_wrapped_lines[log_start:log_start + max_visible_lines]
        newest = shown[-1][2] if shown else None
        font = self.renderer._get_font("normal")
        for line, palette, idx, cont in shown:
            # every other message sits on a faint band, so where one ends and the next begins is plain
            if idx % 2 == 0:
                band = pygame.Surface((log_width + 8, LOG_LINE_H), pygame.SRCALPHA)
                band.fill((255, 255, 255, 14))
                screen.blit(band, (center_x - 4, center_y - 2))
            if idx == newest:
                pygame.draw.rect(screen, palette[1], (center_x - 8, center_y, 3, LOG_LINE_H - 6))
            x = center_x + (18 if cont else 0)
            for text, color in segments(line, palette):
                if not text:
                    continue
                self.renderer.draw_text(screen, text, (x, center_y), size="normal", color=color)
                x += font.size(text)[0]
            center_y += LOG_LINE_H
        if self._log_max_scroll:
            # a slim bar down the right of the log: where the view sits in the whole fight
            track = pygame.Rect(log_right_edge + 2, self._log_rect.y + 44, 6, max_visible_lines * LOG_LINE_H)
            pygame.draw.rect(screen, (40, 40, 48), track, border_radius=3)
            frac = max_visible_lines / total
            th = max(18, int(track.height * frac))
            pos = 1.0 - (self.log_scroll / self._log_max_scroll)
            thumb = pygame.Rect(track.x, track.y + int((track.height - th) * pos), track.width, th)
            pygame.draw.rect(screen, (196, 158, 74), thumb, border_radius=3)
            if self.log_scroll:
                hint = f"{self.log_scroll} lines up. Scroll down for the latest."
                self.renderer.draw_text(screen, hint, (log_right_edge - self.renderer.font_small.size(hint)[0] - 12,
                                                       self._log_rect.y + 14), size="small", color=(170, 160, 130))
        
        # ===== TURN TIMELINE: down the right, between the enemies and the party =====
        # the enemy strip is centred, so the right edge is clear from the top of the screen down
        self._draw_turn_timeline(screen, 18, self._party_strip_top() - 12)

        # ===== PARTY STRIP: sits directly above the hotbar (Ryu/Phoebe style) =====
        self._draw_party_strip(screen, player)
        self._draw_pet_chips(screen, self.combat_engine.current_actor)

        # Hotbar background - sized to actually contain the two button rows
        # plus a small margin, rather than the old fixed 160px box. The old
        # box was tall enough that row 2 buttons poked out above its own
        # top edge (real measured overhang: ~35px) while also being wide
        # enough to leave a big dead black strip on the right where nothing
        # was drawn at all (Kyle's screenshot) - this now hugs the real
        # button bounds (hotbar + extra slots + stance buttons) instead.
        panel_top = self._hotbar_panel_top()
        panel_bottom = max(r.bottom for r in self.hotbar_positions) + 10
        panel_right = max(r.right for r in self.stance_positions.values()) + 15 \
            if self.stance_positions else max(r.right for r in self.extra_slot_positions) + 15
        hotbar_bg = pygame.Rect(20, panel_top, panel_right - 20, panel_bottom - panel_top)
        # navy body and a gold keyline (blue and gold, Kyle 27 Nov 2026), not grey with a white border
        from ui import theme as _theme
        self.renderer.draw_vgradient(screen, hotbar_bg, _theme.PANEL_TOP, _theme.PANEL_BOTTOM)
        pygame.draw.rect(screen, _theme.FRAME_INNER, hotbar_bg, 2, border_radius=4)

        # Thin divider between the real hotbar and the extra-slot block so
        # the two read as related-but-distinct at a glance, without needing
        # a text label to explain it.
        if self.extra_slot_positions:
            divider_x = min(r.left for r in self.extra_slot_positions) - 12
            pygame.draw.line(screen, (90, 90, 90),
                              (divider_x, panel_top + 5), (divider_x, panel_bottom - 5), 1)
        
        # Hotbar buttons
        from entities.consumable import Consumable
        from entities.consumable import NOT_IN_A_FIGHT
        for i, rect in enumerate(self.hotbar_positions):
            hotbar_content = player.hotbar[i] if i < len(player.hotbar) else None
            if getattr(hotbar_content, "consumable_type", None) in NOT_IN_A_FIGHT:
                hotbar_content = None                       # still on the bar outside a fight
            
            if hotbar_content:
                # Check if it's a Consumable or ability
                if isinstance(hotbar_content, Consumable):
                    # It's a consumable
                    consumable = hotbar_content
                    
                    # Button color based on cooldown
                    if player.consumable_cooldown > 0:
                        btn_color = (60, 40, 40)  # Red (on cooldown)
                    else:
                        btn_color = (40, 60, 40)  # Green (ready)
                    
                    if not self._draw_icon_slot(screen, rect, self._consumable_icon(consumable, rect.w - 4),
                                                ready=player.consumable_cooldown <= 0,
                                                count=consumable.quantity,
                                                hotkey=self._hotbar_slot_to_key_label(i)):
                        pygame.draw.rect(screen, btn_color, rect)
                        pygame.draw.rect(screen, COLOR_WHITE, rect, 1)
                        self._draw_slot_label(screen, rect, consumable.name,
                                              sub=f"x{consumable.quantity}", sub_color=COLOR_GOLD,
                                              hotkey=self._hotbar_slot_to_key_label(i))
                else:
                    # It's an ability
                    ability_id = hotbar_content
                    ability = player.ability_book.get_ability(ability_id)
                    if ability is None:
                        # Stale hotbar id (ability no longer in the book - old save, respec, fixed-kit recruit):
                        # draw it as an empty slot instead of crashing the render loop.
                        pygame.draw.rect(screen, (30, 30, 36), rect)
                        pygame.draw.rect(screen, (90, 90, 90), rect, 1)
                        continue

                    if self._draw_ability_icon_slot(screen, rect, ability, player,
                                                    hotkey=self._hotbar_slot_to_key_label(i)):
                        continue
                    # Button color based on availability - is_usable_by()
                    # also checks form-gating (Mangle-style abilities that
                    # require Bear/Cat Form), not just cooldown, so an
                    # out-of-form ability correctly shows red instead of
                    # looking castable and then silently failing on click.
                    if ability.is_usable_by(player):
                        btn_color = (40, 60, 40)  # Dark green
                    else:
                        btn_color = (60, 40, 40)  # Dark red (on cooldown or wrong form)
                
                    pygame.draw.rect(screen, btn_color, rect)
                    pygame.draw.rect(screen, COLOR_WHITE, rect, 1)
                
                    # What goes under the name: the cooldown, the reason it cannot be cast,
                    # or its cost.
                    if not ability.is_available():
                        sub, sub_color = f"{ability.turns_remaining} turns", COLOR_RED
                    elif not ability.is_form_ready(player):
                        sub, sub_color = "Wrong form", COLOR_RED
                    else:
                        # Resource name shown alongside the number (a bare "20" is
                        # ambiguous for every dual-resource class, e.g. Cultist's Wrath of
                        # the Black Empire costs Insanity while Blade of the Empire costs
                        # Mana).
                        #
                        # Uses _effective_resource_type (not the raw static
                        # ability.resource_type) so a multi-form ability like Druid Swipe
                        # shows "Rage" in Bear Form and "Energy" in Cat Form.
                        effective_rt = ability._effective_resource_type(player)
                        resource_label = self.RESOURCE_DISPLAY_NAMES.get(
                            getattr(effective_rt, "value", effective_rt),
                            str(getattr(effective_rt, "value", effective_rt)).replace("_", " ").title()
                        )
                        # Talented cost, not base - a cost-reduction talent must be
                        # visible here or it looks like it does nothing.
                        _caster = getattr(self.state_manager, "player", None)
                        _cost = ability.talented_cost(_caster) if _caster is not None else ability.cost
                        # A free ability says nothing rather than "0 Mana".
                        sub, sub_color = (f"{_cost} {resource_label}" if _cost else None), COLOR_GOLD

                    self._draw_slot_label(screen, rect, ability.name, sub=sub, sub_color=sub_color,
                                          hotkey=self._hotbar_slot_to_key_label(i))
            else:
                # Empty slot
                pygame.draw.rect(screen, (30, 30, 30), rect)
                pygame.draw.rect(screen, (80, 80, 80), rect, 1)
                hotkey = self._hotbar_slot_to_key_label(i)
                self.renderer.draw_text(screen, hotkey, (rect.x + 15, rect.y + 30), size="normal", color=COLOR_BLUE)

        # Extra (click-only) slot buttons - same visuals as the real hotbar
        # minus the keybind label in the corner (there's no key bound to
        # these), filling the space that used to sit empty between the
        # hotbar and the stance buttons.
        from entities.consumable import Consumable as _Consumable
        for i, rect in enumerate(self.extra_slot_positions):
            slot_content = player.extra_slots[i] if i < len(player.extra_slots) else None
            if getattr(slot_content, "consumable_type", None) in NOT_IN_A_FIGHT:
                slot_content = None

            if slot_content:
                if isinstance(slot_content, _Consumable):
                    consumable = slot_content
                    btn_color = (60, 40, 40) if player.consumable_cooldown > 0 else (40, 60, 40)
                    if not self._draw_icon_slot(screen, rect, self._consumable_icon(consumable, rect.w - 4),
                                                ready=player.consumable_cooldown <= 0,
                                                count=consumable.quantity):
                        pygame.draw.rect(screen, btn_color, rect)
                        pygame.draw.rect(screen, COLOR_WHITE, rect, 1)
                        self._draw_slot_label(screen, rect, consumable.name,
                                              sub=f"x{consumable.quantity}", sub_color=COLOR_GOLD)
                else:
                    ability_id = slot_content
                    ability = player.ability_book.get_ability(ability_id)
                    if ability and self._draw_ability_icon_slot(screen, rect, ability, player):
                        pass
                    elif ability:
                        btn_color = (40, 60, 40) if ability.is_usable_by(player) else (60, 40, 40)
                        pygame.draw.rect(screen, btn_color, rect)
                        pygame.draw.rect(screen, COLOR_WHITE, rect, 1)
                        sub = None
                        if not ability.is_available():
                            sub = f"{ability.turns_remaining} turns"
                        elif not ability.is_form_ready(player):
                            sub = "Wrong form"
                        self._draw_slot_label(screen, rect, ability.name, sub=sub, sub_color=COLOR_RED)
            else:
                # Empty extra slot - slightly different border tint than an
                # empty hotbar slot so it's visually clear this one has no
                # keybind to fall back on.
                pygame.draw.rect(screen, (30, 30, 35), rect)
                pygame.draw.rect(screen, (90, 80, 60), rect, 1)

        self._draw_stance_selector(screen, player)
        self._draw_totem_bar(screen, player)
        self._draw_action_buttons(screen)
        self._render_coop_friend_turn(screen)

        # Real hover tooltip for hotbar abilities - per Kyle's ask, same
        # shared Ability.get_tooltip_lines() cast_screen.py's tooltip
        # uses, so the wording/numbers match wherever it's shown. Only
        # drawn while not in targeting mode (that mode's own hover/click
        # UI already owns the screen at that point).
        if self._hand_picker is not None:
            self._hand_picker.render(screen, self.renderer, getattr(self, "mouse_pos", None))
        elif self.hovered_ability is not None and not self.targeting_mode:
            self._render_ability_tooltip(screen, self.hovered_ability, self.mouse_pos)
        elif self.combat_engine.is_active:
            self._draw_effect_hover(screen)
            self._draw_pet_hover(screen)
            self._draw_threat_hover(screen)
            self._draw_tide_hover(screen)
        
        # Combat over overlay. Result text is now measured and truly
        # centered (the old fixed "-80" offset only centered "Victory!" by
        # coincidence and drifted noticeably on "Defeat!"), and EXP/loot each
        # get their own boxed callout side by side, matching the mockup
        # instead of stacking bare text down the middle of the screen.
        if not self.combat_engine.is_active and self.result_log_view:
            # the whole fight's log, full screen (ui/combat_log_viewer.py)
            self._result_viewer().render(screen)
            msg = "Space: continue"
            self.renderer.draw_text(screen, msg, (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30), size="small",
                                    color=(220, 200, 150), center=True)
            self._result_log_button = None
        elif not self.combat_engine.is_active:
            # Dim the whole screen first. This overlay used to draw straight
            # on top of the live combat UI, so the party unit frames, their
            # health/mana/rage bars and the enemy art all showed THROUGH the
            # result text - "Vendor trash: 1" and "Click to return to
            # overworld" landed on top of a unit frame and both became hard
            # to read (Kyle: "victory screen overlaps weirdly"). Nothing
            # behind this is interactive once combat is over, so dimming it
            # costs nothing and makes the result unambiguous.
            scrim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            scrim.fill((8, 8, 12, 205))
            screen.blit(scrim, (0, 0))

            # A flee is its own outcome. Reading it off is_alive() alone
            # would have shown "Victory!" for walking away from a fight
            # that is still standing behind you.
            if getattr(self.combat_engine, "fled", False):
                result, color = "Fled!", COLOR_YELLOW
            elif self.combat_engine.victory:
                result, color = "Victory!", COLOR_GREEN
            else:
                result, color = "Defeat!", COLOR_RED
            self._render_result_panel(screen, result, color)
        # CO-OP: a group fight's Need/Greed rolls sit over everything, the result panel included
        self._render_coop_rolls(screen)

    def _victory_window(self):
        if getattr(self, "_victory_win", None) is None:
            from ui.victory_window import VictoryWindow
            self._victory_win = VictoryWindow(self.renderer, self.state_manager)
        return self._victory_win

    def _render_result_panel(self, screen, result, color):
        """The end of a fight (ui/victory_window.py): what it paid, what dropped, and what's still on the ground."""
        window = self._victory_window()
        window.render(screen, self.combat_engine, result, color, self._death_note())
        self._result_panel_rect = window.box
        self._result_log_button = window.rects.get("log")

    def _death_note(self):
        """One line for the result screen about who is down and what it cost, or ''."""
        engine = self.combat_engine
        cached = getattr(self, "_death_note_for", None)
        if cached and cached[0] is engine:
            return cached[1]
        note = self._build_death_note(engine)
        self._death_note_for = (engine, note)
        return note

    def _build_death_note(self, engine):
        party = self.state_manager.get_party()
        fallen = [m.name for m in party.members if not m.is_alive()]
        if not fallen:
            return ""
        if not engine.victory and not getattr(engine, "fled", False) and party.is_wiped():
            zm = self.state_manager._live_zone_manager()
            where = zm.respawn_point()[3] if zm else "safety"
            return (f"The party loses {int(party.WIPE_XP_LOSS * 100)}% of its experience "
                    f"and wakes at {where}.")
        names = fallen[0] if len(fallen) == 1 else ", ".join(fallen[:-1]) + " and " + fallen[-1]
        verb = "is" if len(fallen) == 1 else "are"
        return f"{names} {verb} dead, earned nothing, and will stay down until revived."

    def _draw_buff_icons_mini(self, screen, combatant, pos):
        """
        Tiny single-row buff strip for the persistent left-side party roster
        (as opposed to _draw_buff_icons, used in the bigger targeting-mode
        rows). Same border-color convention (gold=buff, purple=debuff,
        red=DoT, green=HoT), just smaller and single-row since roster space
        is tight.
        """
        from combat.form_buff import shown_effects
        effects = shown_effects(combatant, include_over_time=True)
        if not effects:
            return

        from ui.effect_tooltip import draw_effect_icon, sort_harmful_first
        icon_size = self.MINI_EFFECT_ICON
        gap = 3
        x, y = pos
        # debuffs first: when there are more than fit, it's buffs that drop off the end, never the debuff
        effects = sort_harmful_first(effects)
        shown = effects[:self.MINI_EFFECT_MAX]
        hidden = len(effects) - len(shown)
        if hidden:
            shown = effects[:self.MINI_EFFECT_MAX - 1]
            hidden = len(effects) - len(shown)
        for i, effect in enumerate(shown):
            rect = pygame.Rect(x + i * (icon_size + gap), y, icon_size, icon_size)
            draw_effect_icon(self.renderer, screen, effect, rect)
            self._effect_hits.append((rect, effect, combatant))
        if hidden:
            rect = pygame.Rect(x + len(shown) * (icon_size + gap), y, icon_size, icon_size)
            pygame.draw.rect(screen, (30, 30, 36), rect)
            pygame.draw.rect(screen, (150, 150, 160), rect, 1)
            self.renderer.draw_text(screen, f"+{hidden}", (rect.x + 2, rect.y + 3), font_size=12, color=(220, 220, 220))

    #: Party-roster effect squares. They were 12px blanks - a border colour and nothing else,
    #: so you could see THAT someone had a debuff and never which. 20px is the smallest that
    #: holds the ability's icon and a turn count you can read.
    MINI_EFFECT_ICON = 20
    MINI_EFFECT_MAX = 8

    def _draw_buff_icons(self, screen, combatant, top_right_pos):
        """
        Small icon strip showing active buffs/debuffs on a combatant, stacked
        under (well, starting at) top_right_pos and growing downward. No
        sprite art yet, so each icon is a colored square with the effect's
        first letter - buffs get a gold border (WoW convention: yellow-bordered
        buff icons), debuffs get a purple border (WoW: purple/red debuff
        icons), matching the visual language players already know.
        """
        from combat.form_buff import shown_effects
        effects = shown_effects(combatant, include_over_time=True)
        if not effects:
            return

        from ui.effect_tooltip import draw_effect_icon
        icon_size = 22
        gap = 4
        x, y = top_right_pos
        for i, effect in enumerate(effects[:6]):  # cap at 6 so it can't overflow the row
            rect = pygame.Rect(x + (i % 3) * (icon_size + gap),
                               y + (i // 3) * (icon_size + gap), icon_size, icon_size)
            draw_effect_icon(self.renderer, screen, effect, rect)
            self._effect_hits.append((rect, effect, combatant))

    # ------------------------------------------------------------------------------------------ the turn timeline
    # Kyle, 20 Nov 2026: "a turn indicator on the right side of combat. Basically a line that's divided into 4 (0, .25,
    # .5, .75, and 1) with smaller markings at the 1/8ths... Allies on the right of the bar and enemies on the left",
    # "the order flows down like water. Whoever is at the top is last, whoever is at the bottom is moving next", and
    # hovering a spell shows where its caster would land, "so we can plan". The places come from
    # TurnMeter.timeline(), the same numbers the fight runs on.
    TIMELINE_W = 120
    TIMELINE_R = 13

    def _timeline_ghost(self, actor, ability):
        """Where the acting member would land after this ability: (place, label), or None if it's not a spell."""
        tm = getattr(self.combat_engine, "turn_meter", None)
        if tm is None or actor is None or ability is None or not hasattr(ability, "cast_speed"):
            return None
        free = getattr(ability, "is_instant", False)
        if free and hasattr(ability, "talented_cooldown"):
            try:
                free = (ability.talented_cooldown(actor) or 0) >= 2
            except Exception:
                free = (getattr(ability, "cooldown", 0) or 0) >= 2
        if free or getattr(actor, "next_cast_instant", False):
            return 0.0, "Free action: your turn goes on"
        from combat.abilities import MEDIUM_SPEED
        speed = getattr(ability, "cast_speed", MEDIUM_SPEED) or MEDIUM_SPEED
        haste = 0.0
        if getattr(ability, "target_type", "") in ("self", "party", "all_allies", "ally") and \
                getattr(ability, "effect_type", "") == "buff":
            haste += float((getattr(ability, "stat_mods", None) or {}).get("haste", 0) or 0)
        haste += float(((getattr(ability, "self_buff", None) or {}).get("mods") or {}).get("haste", 0) or 0)
        place = tm.time_after_cast(actor, speed, haste) / tm.timeline_scale()
        from combat.abilities import cast_speed_label
        word = cast_speed_label(speed)
        return place, word + (", hastes you" if haste > 0 else "")

    def _timeline_face(self, who, size):
        """A small round picture: a recruit's face, an enemy's art, or the class icon."""
        from ui.recruit_portrait import get_recruit_face
        img = None
        if getattr(who, "is_pet", False):
            from ui.pet_face import pet_face
            return pet_face(who, size)
        if getattr(who, "is_monster", False) or not hasattr(who, "ability_book"):
            img = get_creature_sprite(getattr(who, "_looks_like", None) or who.name, getattr(who, "monster_type", None), size,
                                      bool(getattr(who, "is_boss", False)))
        else:
            img = get_recruit_face(getattr(who, "recruit_id", None), size)
            if img is None:
                from ui.class_portrait import get_class_icon
                img = get_class_icon(getattr(who, "char_class", ""), size=size)
        return img

    def _draw_timeline_marker(self, screen, who, centre, ally, acting=False, ghost=False):
        r = self.TIMELINE_R
        ring = COLOR_GOLD if acting else ((90, 200, 110) if ally else (210, 80, 70))
        surf = pygame.Surface((r * 2 + 4, r * 2 + 4), pygame.SRCALPHA)
        c = (r + 2, r + 2)
        self.renderer.draw_class_portrait(surf, c, r, self._timeline_face(who, r * 2), border_color=ring,
                                          border_width=2)
        if ghost:
            surf.set_alpha(150)
        screen.blit(surf, (centre[0] - r - 2, centre[1] - r - 2))

    def _draw_turn_timeline(self, screen, top, bottom):
        tm = getattr(self.combat_engine, "turn_meter", None)
        if tm is None or bottom - top < 120:
            return
        x0 = SCREEN_WIDTH - 20 - self.TIMELINE_W
        line_x = x0 + self.TIMELINE_W // 2
        panel = pygame.Surface((self.TIMELINE_W, bottom - top + 16), pygame.SRCALPHA)
        panel.fill((10, 10, 15, 165))
        screen.blit(panel, (x0, top - 8))
        self.renderer.draw_text(screen, "Turn order", (x0 + 10, top - 2), size="small", color=COLOR_GOLD)
        y_top, y_bot = top + 46, bottom - 18
        span = y_bot - y_top
        ypos = lambda place: y_bot - min(1.0, max(0.0, place)) * span  # noqa: E731
        # the line, its quarters and its eighths
        pygame.draw.line(screen, (200, 190, 160), (line_x, y_top), (line_x, y_bot), 2)
        for i in range(9):
            y = int(y_bot - span * i / 8)
            half = 9 if i % 2 == 0 else 4
            pygame.draw.line(screen, (200, 190, 160), (line_x - half, y), (line_x + half, y), 2 if i % 2 == 0 else 1)
        self.renderer.draw_text(screen, "next", (x0 + 6, y_bot + 2), size="small", color=(170, 160, 130))
        foes = set(id(e) for e in self.combat_engine.living_enemies())
        actor = self._acting_member()
        rows = [(place, who, id(who) not in foes) for who, place in tm.timeline()]
        # side by side when two land at the same height, stepping out from the line
        taken = {True: [], False: []}
        r = self.TIMELINE_R
        for place, who, ally in sorted(rows, key=lambda t: t[0]):
            y = int(ypos(place))
            step = 0
            while any(abs(y - ty) < r * 2 - 2 and s == step for ty, s in taken[ally]):
                step += 1
            taken[ally].append((y, step))
            dx = (r + 6 + step * (r * 2 + 2)) * (1 if ally else -1)
            self._draw_timeline_marker(screen, who, (line_x + dx, y), ally, acting=who is actor)
            if place > 1.0:
                tip = (line_x + dx, y_top - r - 4)
                pygame.draw.polygon(screen, (230, 220, 180), [(tip[0] - 4, tip[1] + 5), (tip[0] + 4, tip[1] + 5),
                                                              tip])
        # the ghost: where the acting member lands if they cast what's under the mouse
        hovered = self.hovered_ability if not self.targeting_mode else None
        ghost = self._timeline_ghost(actor, hovered) if actor is not None else None
        if ghost is not None:
            place, label = ghost
            gy = int(ypos(place))
            gx = line_x + r + 6 + (r * 2 + 2)
            pygame.draw.line(screen, COLOR_GOLD, (gx, int(ypos(0))), (gx, gy), 1)
            self._draw_timeline_marker(screen, actor, (gx, gy), True, acting=True, ghost=True)
            words = label.split(":")[0].split(",")[0] if place <= 1.0 else "Long cast: goes last"
            if label.startswith("Free"):
                words = "Free: turn goes on"
            self.renderer.draw_text(screen, words, (x0 + 10, top + 16), size="small", color=(235, 225, 190))

    def _draw_effect_hover(self, screen):
        """The tooltip for whichever effect is under the mouse. Called last, so it is on top."""
        for rect, effect, holder in reversed(self._effect_hits):
            if rect.collidepoint(self.mouse_pos):
                from ui.effect_tooltip import draw_effect_tooltip
                self.hovered_effect = effect
                return draw_effect_tooltip(self.renderer, screen, effect, self.mouse_pos, holder)
        self.hovered_effect = None
        # anywhere else on a party card: everything that member carries, debuffs first
        for rect, member in getattr(self, "_card_hits", []):
            if rect.collidepoint(self.mouse_pos) and member.is_alive():
                from combat.form_buff import shown_effects
                effects = shown_effects(member, include_over_time=True)
                if effects:
                    from ui.effect_tooltip import draw_holder_effects_panel
                    return draw_holder_effects_panel(self.renderer, screen, member, effects, rect)
        return None

    #: Shortest a targeting row may be compressed to and still be comfortably clickable.
    TARGET_ROW_MIN_H = 46
    TARGET_ROW_MAX_H = 90

    def _target_row_rects(self, count, left_x, col_w):
        """`count` rects stacked down the screen, in as many columns as it takes.

        Kyle, 2026-10-31: "will this work for necromancer who has many pets".

        It would not have. This panel walked a fixed 90px per row from y=120,
        which fits six rows on a 720px screen. That was invisible while only
        party members were listed (five, worst case), and adding pets to the
        column broke it immediately: a Necromancer runs four minions, so a full
        party plus its summons is nine rows and the last three were drawn off
        the bottom of the screen - unclickable, with no indication they existed.

        So: compress the rows to fit, down to TARGET_ROW_MIN_H, then start a
        second column rather than shrink past clickable. The ally side has room
        for two columns before the enemy panel.
        """
        top, bottom = 120, SCREEN_HEIGHT - 84
        avail = bottom - top
        if count <= 0:
            return []
        per_col = max(1, avail // self.TARGET_ROW_MIN_H)
        cols = max(1, -(-count // per_col))          # ceil
        rows = -(-count // cols)
        row_h = max(self.TARGET_ROW_MIN_H, min(self.TARGET_ROW_MAX_H, avail // rows))
        w = col_w if cols == 1 else (col_w - 12) // 2 + 0 * cols
        if cols > 1:
            w = (col_w - 12 * (cols - 1)) // cols
        out = []
        for i in range(count):
            c, r = divmod(i, rows)
            out.append(pygame.Rect(left_x + c * (w + 12), top + r * row_h, w, row_h - 10))
        return out

    def _draw_target_row(self, screen, combatant, rect, text_color, bar_color, subtitle):
        """One targeting row, drawn to whatever height the layout gave it.

        The two loops used to hardcode the same four offsets each. They now share
        this, because _target_row_rects can hand back a 46px row as readily as a
        90px one and two copies of "the bar sits at y+46" would both be wrong the
        first time a Necromancer brought four minions.
        """
        compact = rect.height < 62
        r = max(15, min(27, rect.height // 2 - 5))
        self.renderer.draw_class_portrait(screen, (rect.x + 12 + r, rect.centery), r, self._timeline_face(combatant, r * 2), border_color=text_color, border_width=2)
        x = rect.x + 24 + 2 * r
        self.renderer.draw_text(screen, combatant.name, (x, rect.y + 5), size="small", color=text_color)
        if not compact:
            self.renderer.draw_text(screen, subtitle, (x, rect.y + 23), size="small", color=kit.CREAM_DIM)
        bar_h = 14 if compact else 22
        bar_y = rect.bottom - bar_h - 7
        roomy = rect.width >= 300                      # the buffs only get a gutter of their own where there's room for one
        bar_w = max(50, rect.right - x - (112 if roomy else 12))
        self.renderer.draw_health_bar(screen, (x, bar_y), combatant.current_health,
                                      getattr(combatant, "health", None) or combatant.max_health, width=bar_w, height=bar_h, bar_color=bar_color,
                                      show_text=bar_w >= 110)       # "379/1379" overflows a narrow bar
        if roomy:
            self._draw_buff_icons(screen, combatant, (rect.right - 100, rect.y + 5))

    def _render_targeting(self, screen):
        """Render the targeting UI: highlight valid targets, store rects for hit-testing."""
        # over the battlefield, dimmed, in the same navy and gold as everything else. (It was a black page: 26 Dec 2026.)
        if self.combat_background:
            self._draw_backdrop(screen)
        dim = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        dim.fill((6, 9, 22, 150))
        screen.blit(dim, (0, 0))
        for x in (40, SCREEN_WIDTH - 440):
            kit.panel(screen, pygame.Rect(x - 20, 66, 440, SCREEN_HEIGHT - 130), "case", 0.4, clasp=False)
        self._targeting_rects = []  # Track rects for hit-testing
        
        ability_id, slot_index, ability, actor = self.targeting_mode
        msg = f"{ability.name}: choose a target"
        kit.heading(self.renderer, screen, msg, (40, 18))
        for x, label in ((40, "Your party"), (SCREEN_WIDTH - 440, "Enemies")):
            self.renderer.draw_text(screen, label, (x + 4, 88), font_size=18, color=kit.GILT)

        # Draw all combatants with highlighting for valid targets.
        # Row is 80px tall for easy clicking; the HP bar itself is a boxy
        # 26px-tall block (was a thin 20px strip) so it reads as a proper
        # health bar rather than a skinny line, while keeping the same
        # horizontal length. Name text is "small" - the "large" name label
        # was visually dominating a row that's mostly meant to show HP/buffs.
        # PETS ARE ALLIES AND HAVE TO BE DRAWN LIKE ONE. combat_engine.is_ally()
        # counts them, living_allies() counts them, a heal can validly target one -
        # but this loop read combat_engine.allies, which is party.members only, so a
        # summon was targetable and invisible at the same time. Kyle: "so pets dont
        # show anything, tried warlock."
        allies = self.combat_engine.allies + [p for p in self.combat_engine.pets
                                              if p.is_alive()]
        for ally, rect in zip(allies, self._target_row_rects(len(allies), 40, 400)):
            is_valid = ally in self.targeting_valid_targets
            is_hovered = ally is self.targeting_hovered
            color = COLOR_GOLD if is_hovered else ((150, 230, 165) if is_valid else (120, 126, 148))
            kit.plate(screen, rect, (24, 48, 40) if is_valid else (18, 22, 38), COLOR_GOLD if is_hovered else ((96, 190, 120) if is_valid else (60, 66, 90)), 3 if is_hovered else 1)
            self._draw_target_row(screen, ally, rect, color, COLOR_GREEN,
                                  f"Level {ally.level} {ally.char_class}")
            self._targeting_rects.append((ally, rect))

        foes = list(self.combat_engine.enemies)
        for foe, rect in zip(foes, self._target_row_rects(len(foes), SCREEN_WIDTH - 440, 400)):
            is_valid = foe in self.targeting_valid_targets
            is_hovered = foe is self.targeting_hovered
            color = COLOR_GOLD if is_hovered else ((255, 170, 150) if is_valid else (120, 126, 148))
            kit.plate(screen, rect, (56, 24, 30) if is_valid else (18, 22, 38), COLOR_GOLD if is_hovered else ((210, 96, 80) if is_valid else (60, 66, 90)), 3 if is_hovered else 1)
            from combat import rows as _rows
            tag = f"Level {foe.level}, {'back' if _rows.row_of(foe) == _rows.BACK_ROW else 'front'} row"
            if foe.is_alive() and not is_valid:
                tag += ", out of reach"
            self._draw_target_row(screen, foe, rect, color, COLOR_RED, tag)
            self._targeting_rects.append((foe, rect))

        # Instructions
        self.renderer.draw_text(screen,
                                "Click a highlighted target, or press Esc to cancel.",
                                (40, SCREEN_HEIGHT - 46),
                                size="small", color=kit.CREAM)
