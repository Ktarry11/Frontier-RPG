"""
Overworld screen. Tilemap-based exploration with camera follow.
"""
import pygame
from world.party_trades import label as _trade_label
import random
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT,
    COLOR_WHITE, COLOR_DARK_GRAY, COLOR_GREEN, COLOR_BLUE, COLOR_RED, COLOR_YELLOW, VIEWPORT_WIDTH, VIEWPORT_HEIGHT, VIEWPORT_X, VIEWPORT_Y
)
from core.game_states import GameState
from world.zone_manager import ZoneManager
from world import zone_levels
from ui.screens.base_screen import BaseScreen
from ui.tilemap_renderer import TilemapRenderer
from ui.camera import CameraManager

#: Show the "TEST: +5 Levels" button in the right-hand tab column (play-testing aid; set False to hide).
DEBUG_LEVEL_BUTTON = True


def notice_time(text):
    """Seconds that a message stays up: time to notice it, and then a slow reader's pace."""
    return min(40.0, 2.5 + len(text) / 11)


class OverworldScreen(BaseScreen):
    """Overworld with tilemap visualization and camera follow."""
    
    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.zone_manager = ZoneManager()
        # the market needs to see the live dungeon to know when its last boss falls (world/market/market.py)
        from world.market.market import bind_live
        bind_live(zone_manager=self.zone_manager)
        self.tilemap_renderer = TilemapRenderer()  # tile_size defaults to world.tile_textures.TILE_SIZE (32px) - one source of truth, see tools/tile_mapping/NOTES.md
        self.camera = CameraManager(viewport_width=VIEWPORT_WIDTH, viewport_height=VIEWPORT_HEIGHT)
        self.viewport_rect = pygame.Rect(VIEWPORT_X, VIEWPORT_Y, VIEWPORT_WIDTH, VIEWPORT_HEIGHT)

        # Transient on-screen notice (e.g. "X joins your party!", "Game saved.")
        self.recruit_message = None
        self.recruit_message_timer = 0.0
        self.recruit_message_color = (120, 240, 140)
        # a recruit's warning or departure shows on screen as well as in banter (world/bond_manager.py, 21 Nov 2026)
        try:
            from world.bond_manager import get_bond_manager
            get_bond_manager().notifier = lambda text: self._notify(text, (240, 200, 120), duration=6.0)
        except Exception:
            pass
        
        # Right-edge vertical tab column - replaces the old 3 flat top-row
        # buttons (Inventory/Character/Menu) per Kyle's mockup: one stacked
        # column covering every overworld action, each labeled with its
        # keybind so the redundant bottom hint-bar text isn't the only
        # place that information lives.
        self.tab_column_x = SCREEN_WIDTH - 190
        self.tab_column_y = 20
        self.tab_w = 170
        self.tab_h = 41              # 48 until the Collection tab joined the column (18 Nov 2026)
        self.tab_gap = 7
        self.tab_rects = {}  # action -> rect, built in render()
        
        # Encounter toggle
        self.encounters_enabled = True

        # Cast is now a full-screen menu (GameState.CAST, see
        # cast_screen.py) opened via the "Cast (N)" tab or the N key -
        # no panel instance lives on this screen any more.
        
        # Continuous movement tracking (WSAD)
        self.keys_pressed = {
            'W': False,  # Up
            'S': False,  # Down
            'A': False,  # Left
            'D': False,  # Right
        }
        self.movement_cooldown = 0.0  # Cooldown between tile movements

        # Real seconds since the player's last completed tile step - the
        # "standing still" signal for tick_out_of_combat_regen, DISTINCT
        # from movement_cooldown (which is tuned for ~100ms tile-step
        # throttling, not a genuine standing-still detector - using it
        # directly would make regen flicker between rates constantly
        # during ordinary walking). Starts high so a fresh overworld
        # entry counts as "standing still" until the player actually
        # takes a step, matching how they'd have been stationary while
        # the previous screen was open.
        self.seconds_since_last_move = 999.0

        # THE TELEPORT MENU. Kyle, 13 Nov 2026: "change that 'stuck' option into a fast teleport.
        # Basically you open it and it lets me teleport to any town. So I don't need to run. Make
        # it a separate menu that replaces the stuck. Remove the hotkey from it." It was an
        # Unstuck button that only went to Razor Hill, on U. Now a button with no hotkey that
        # opens a list of every town with an inn (world/fast_travel.py).
        self.teleport_menu_open = False
        self.teleport_rects = []          # [(rect, destination)] built each frame while open
        self.teleport_close_rect = None
        # Kyle, 21 Nov 2026: "also need a scroll bar for teleport option". The towns outgrew the
        # screen, so the list scrolls (wheel or the bar) a row at a time, every column together.
        from ui.scrollbar import ScrollBar
        self.teleport_bar = ScrollBar()
        self.teleport_scroll = 0
        self.teleport_max_scroll = 0
        # THE HEROIC DOOR (world/heroic.py, Kyle 18 Nov 2026: pick Normal or Heroic at the dungeon's door, at 60).
        # (zone, x, y) of the dungeon being walked into while the choice is up; its buttons are built each frame.
        self.heroic_door = None
        self.raid_door = None             # a raid's way in, while you pick its difficulty
        self._hunt_left = None            # a hunt that you stepped back from
        self.raid_door_rects = []
        self.heroic_door_rects = []       # [(rect, "normal" | "heroic" | None for stay)]
        # A CAPITAL'S WAYSTONE WITH FRIENDS IN THE GAME (co-op, world/town/visit.py): your town or one of theirs.
        # The stone being used while the choice is up; its buttons are built each frame.
        self.waystone_menu = None
        self.waystone_rects = []          # [(rect, "home" | peer id | None for stay)]
        # YOUR TOWN'S FOUNDING (ui/town_founding.py): the biome choice, up the first time a waystone is used with the deed
        self.biome_picker = None
        # THE FOOD PICKER (Kyle, 16 Nov 2026: "we need to have a way to see our food buff. Also a way to select food.
        # these should open menu to select food options"). Clicking Eat or Drink opens it ("meal" / "drink"); a pick
        # is remembered as what F / Q eat (Character.rest_choice). Built each frame while open, like the teleport menu.
        self.rest_picker = None
        self.survival = None                # the Survival window (ui/survival_panel.py)
        self.rest_picker_rects = []       # [(rect, consumable_id or None for "best")]
        self.rest_picker_close = None
        self.buff_chip_rects = []         # [(rect, slot, consumable, seconds_left)] for hover
        # THE MOUNT PICKER (Kyle, 16 Nov 2026: "for mounts we need a way to select the mount - as when we buy them it
        # just replaces the old mount with the new ones"). Clicking the Mount button opens it when you own more than
        # one; R still rides whichever was picked last.
        self.mount_picker = False
        self.mount_picker_rects = []      # [(rect, mount id or None for "dismount")]
        # THE DIFFICULTY MENU (world/player_difficulty.py; Kyle, 25 Nov 2026: "a small box where the EXP bar is, that
        # opens a new menu. We can call it 'Difficulty'"). The experience rate lives in it now too.
        # THE INTERACTIVE PARTY (world/conversations.py; Kyle, 25 Nov 2026: "Right now we are wall flowers"): faces of
        # recruits who want a word, the conversation window, and the window for an argument they pulled you into
        self.talk = None                  # {"conv": ..., "reply": None | str}
        self.talk_rects = []              # [(rect, rid)] faces in the sidebar, or [(rect, choice)] in the window
        self.arg_modal = None             # {"ask": ..., "options": [(label, choice)], "reply": [(rid, text)] | None}
        self.arg_rects = []
        self.talk_rects_window = []
        self.ask_chip = None
        self.difficulty_open = False
        self.difficulty_tab = "xp"
        self.difficulty_rects = []        # [(rect, action)] action: ("xp", rate) | ("diff", cat, what, v) | ("reset",) | ("close",)
        self.difficulty_panel = None
        self.difficulty_button = None
    
    def handle_event(self, event):
        """Handle input."""
        # WHAT YOU'VE FOUND, opened in front of you (ui/loot_window.py)
        if getattr(self, "loot_window", None):
            if self.loot_window.handle_event(event) == "close":
                shut, self.loot_window = self.loot_window, None
                shut.shut()
                if shut.said:
                    self._notify(shut.said, color=(140, 220, 160), duration=5.0)
            return
        # THE UNMAPPED's gate and doors (ui/unmapped_panel.py) take the whole screen while they're up
        if getattr(self, "unmapped_panel", None):
            if self.unmapped_panel.handle_event(event) == "close":
                closing = self.unmapped_panel
                self.unmapped_panel = None
                self._unmapped_choice(closing)      # may open the next screen (a curse offer leads to the doors)
            return
        # A FESTIVAL GAME at a table or the butts (ui/town_games.py) takes the whole screen while it's up
        if getattr(self, "town_game", None):
            if self.town_game.handle_event(event) == "exit":
                said = getattr(self.town_game, "result", None)
                self.town_game = None
                if said:
                    self._notify(said, color=(240, 215, 160), duration=6.0)
            return
        # BUILD MODE (ui/town_build_mode.py) takes the whole screen while it's open
        if getattr(self, "build_mode", None):
            if self.build_mode.handle_event(event) == "exit":
                self.build_mode = None
            return
        # CO-OP (coop/, ui/coop_overlay.py, ui/coop_trade.py): an open trade takes everything; a friend's menu and a
        # trade request come next; the chat, while it's open, takes the keys so typing never walks you anywhere
        if self._coop_event(event):
            return
        if self._coop_chat().handle_event(event):
            return
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_z and not (pygame.key.get_mods() & pygame.KMOD_CTRL)
                and getattr(self.zone_manager.current_zone, "is_town_interior", False)):
            from world.town.visit import can_build as _visit_build
            if _visit_build():
                self._notify(_visit_build(), (225, 205, 150))
                return
            self._open_interior_build()
            return
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_z and not (pygame.key.get_mods() & pygame.KMOD_CTRL)
                and self.zone_manager.current_zone is not None
                and getattr(self.zone_manager.current_zone, "is_player_town", False)):
            from world.town.visit import can_build as _visit_build
            if _visit_build():
                self._notify(_visit_build(), (225, 205, 150))
                return
            from ui.town_build_mode import BuildMode
            self.build_mode = BuildMode(self)
            return
        if self.talk or self.arg_modal:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._party_talk_click(event.pos)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self._close_party_talk()
            return
        if self.difficulty_open:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for rect, action in self.difficulty_rects:
                    if rect.collidepoint(event.pos):
                        self._difficulty_pick(action)
                        break
                else:
                    if self.difficulty_panel is None or not self.difficulty_panel.collidepoint(event.pos):
                        self.difficulty_open = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.difficulty_open = False
            elif event.type == pygame.KEYDOWN and event.key in (pygame.K_TAB, pygame.K_RIGHT, pygame.K_LEFT):
                keys = [t[0] for t in self._diff_tabs()]
                step = -1 if event.key == pygame.K_LEFT or (pygame.key.get_mods() & pygame.KMOD_SHIFT) else 1
                cur = getattr(self, "difficulty_tab", "xp")
                self.difficulty_tab = keys[(keys.index(cur) + step) % len(keys)] if cur in keys else keys[0]
            return
        if self.mount_picker:
            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, mid in self.mount_picker_rects:
                    if rect.collidepoint(event.pos):
                        self._pick_mount(mid)
                        break
                else:
                    self.mount_picker = False
            elif event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_r):
                self.mount_picker = False
            return
        if self.survival:
            did = self.survival.handle_event(event)
            if did == "close":
                self.survival = None
            elif did:
                self._notify(did[1], (140, 220, 160) if did[2] else (240, 160, 130), duration=5.0)
                if did[2]:
                    self.survival = None
            return
        # The food picker takes over input while it's open, the way the teleport menu does.
        if self.rest_picker:
            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, cid in self.rest_picker_rects:
                    if rect.collidepoint(event.pos):
                        self._pick_rest(self.rest_picker, cid)
                        break
                else:
                    self.rest_picker = None
            elif event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_f, pygame.K_q):
                self.rest_picker = None
            return

        # The founding choice takes over all input while it's up (world/town).
        if self.biome_picker:
            pick = self.biome_picker.handle_event(event)
            if pick == "cancel":
                self.biome_picker = None
            elif pick:
                named = self.biome_picker.town_name() if hasattr(self.biome_picker, "town_name") else None
                self.biome_picker = None
                self._found_town(pick, named)
            return

        # The waystone's choice (your town or a friend's) takes over input while it's up, like the heroic door.
        if self.waystone_menu:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for rect, pick in self.waystone_rects:
                    if rect.collidepoint(event.pos):
                        self._waystone_pick(pick)
                        break
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.waystone_menu = None
                elif pygame.K_1 <= event.key <= pygame.K_9:
                    picks = [p for _r, p in self.waystone_rects if p is not None]
                    i = event.key - pygame.K_1
                    if i < len(picks):
                        self._waystone_pick(picks[i])
            return

        if self.raid_door:
            from world.raid_tiers import TIERS
            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, pick in self.raid_door_rects:
                    if rect.collidepoint(event.pos):
                        self._enter_raid(pick)
                        break
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self._enter_raid(None)
                elif pygame.K_1 <= event.key <= pygame.K_4 and any(p == TIERS[event.key - pygame.K_1] for _r, p in self.raid_door_rects):
                    self._enter_raid(TIERS[event.key - pygame.K_1])
            return

        # The heroic door takes over all input while it's up, like the teleport menu below.
        if self.heroic_door:
            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, pick in self.heroic_door_rects:
                    if rect.collidepoint(event.pos):
                        if isinstance(pick, tuple):                 # ("key", -1 or 1): a harder or an easier mythic
                            self._turn_key(pick[1])
                        else:
                            self._enter_dungeon(pick)
                        break
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.heroic_door = None
                elif event.key in (pygame.K_LEFT, pygame.K_RIGHT) and any(isinstance(p, tuple) for _r, p in self.heroic_door_rects):
                    self._turn_key(-1 if event.key == pygame.K_LEFT else 1)
                elif event.key in (pygame.K_n, pygame.K_1):
                    self._enter_dungeon("normal")
                elif event.key in (pygame.K_h, pygame.K_2):
                    self._enter_dungeon("heroic")
                elif event.key in (pygame.K_m, pygame.K_3) and any(p == "mythic" for _r, p in self.heroic_door_rects):
                    self._enter_dungeon("mythic")
                elif event.key in (pygame.K_t, pygame.K_4) and self._timewalk_offered():
                    self._enter_dungeon("timewalk")
            return

        # The teleport menu takes over ALL input while it is open, so a click on a town can never
        # also be a movement key or a tab click underneath it.
        if self.teleport_menu_open:
            moved = self.teleport_bar.handle_event(event, self.teleport_scroll)
            if moved is not None:
                self.teleport_scroll = moved
                return
            if event.type == pygame.MOUSEWHEEL:
                self.teleport_scroll = max(0, min(self.teleport_max_scroll, self.teleport_scroll - event.y))
                return
            if event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) in (4, 5):
                return          # the old wheel buttons; MOUSEWHEEL above already moved the list
            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, dest in self.teleport_rects:
                    if rect.collidepoint(event.pos):
                        self._teleport_to(dest)
                        break
                else:
                    if self.teleport_close_rect is None or self.teleport_close_rect.collidepoint(event.pos):
                        self.teleport_menu_open = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.teleport_menu_open = False
            return

        if event.type == pygame.KEYDOWN:
            # Toggle encounters with E key
            if event.key == pygame.K_e:
                self.encounters_enabled = not self.encounters_enabled
            
            # WSAD for continuous movement
            if event.key == pygame.K_w:
                self.keys_pressed['W'] = True
            elif event.key == pygame.K_s:
                self.keys_pressed['S'] = True
            elif event.key == pygame.K_a:
                self.keys_pressed['A'] = True
            elif event.key == pygame.K_d:
                self.keys_pressed['D'] = True
            
            # Open the zone map. Zones run up to 200x160 tiles against a
            # ~40x22 tile viewport, so without this there is no way to see a
            # zone's shape or find its exits.
            if event.key == pygame.K_m:
                # Opening the map hands event handling to MapScreen entirely,
                # so any WSAD key held down right now will never get its
                # KEYUP delivered here - it was landing back in OVERWORLD
                # still marked "held" and walking the player with zero input
                # the instant the map closed. Release everything on open.
                for k in self.keys_pressed:
                    self.keys_pressed[k] = False
                self.state_manager.zone_manager = self.zone_manager
                self.state_manager.transition_to(GameState.MAP)
                return

            # Inventory / character sheet keybinds. Matches WoW's real
            # convention now: B opens bags, not I - I used to be inventory
            # here, which is backwards from what anyone with WoW muscle
            # memory would expect (and part of why the old "B: Cast"
            # binding was never found either - B already meant something
            # else in the player's head, just not the right something).
            if event.key == pygame.K_b:
                self._open_inventory()
                return
            if event.key == pygame.K_c:
                self.state_manager.states[GameState.CHARACTER_SHEET].set_subject(None)          # yours, whoever's was open last
                self.state_manager.transition_to(GameState.CHARACTER_SHEET)
                return

            # Party management. The hint line advertised "P: Party" long
            # before there was a screen or a handler behind it.
            if event.key == pygame.K_p:
                self.state_manager.transition_to(GameState.PARTY)
                return
            # The Soul (Runecrafting's runes go in it)
            if event.key == pygame.K_v:          # the spellbook was the one button here with no key (26 Dec 2026)
                self._release_movement_keys()
                self.state_manager.transition_to(GameState.SKILLS)
                return
            if event.key == pygame.K_o:
                self._open_soul()
                return
            # The Collection: everything the account has learned
            if event.key == pygame.K_u:
                self._release_movement_keys()
                self.state_manager.transition_to(GameState.COLLECTION)
                return
            # The Dungeon Atlas (world/atlas.py): every dungeon, its bosses, what they do and drop
            if event.key == pygame.K_j:
                self._release_movement_keys()
                self.state_manager.transition_to(GameState.ATLAS)
                return

            # The prestige constellation (world/constellation.py): yours to look at from the first day
            if event.key == pygame.K_x:
                self._release_movement_keys()
                self.state_manager.states[GameState.CONSTELLATION].open()
                self.state_manager.transition_to(GameState.CONSTELLATION)
                return

            # Quest Journal - was a dead placeholder tab ("L" advertised
            # since early on with no screen behind it, see
            # _render_tab_column's old disabled-quest-tab comment) until
            # the real quest system landed.
            if event.key == pygame.K_l:
                self.state_manager.transition_to(GameState.QUEST_JOURNAL)
                return

            # Professions - Herbalism/Mining skill overview (Gathering
            # Phase 1). Bound for real, unlike Skills' still-dangling "(J)"
            # label above (see the Quest Journal comment right above this
            # one for the exact failure mode - a tab advertising a key
            # with nothing behind it) - not fixing that pre-existing gap
            # here since Kyle didn't ask for it, but not repeating it for
            # a brand new tab either.
            if event.key == pygame.K_k:
                self.state_manager.transition_to(GameState.PROFESSIONS)
                return

                return

            # Cast screen - N opens the full-screen buff/heal menu (see
            # cast_screen.py; replaced the old collapsible cast_panel
            # sidebar, which was too short - 190px, ~2-3 visible rows even
            # with scrolling - for any class with more than a handful of
            # out-of-combat spells). Release held WSAD keys on open, same
            # reasoning as the Map transition above - a key held down when
            # the screen opens would otherwise never get its KEYUP
            # delivered here while the new screen owns input.
            if event.key == pygame.K_n:
                for k in self.keys_pressed:
                    self.keys_pressed[k] = False
                cast_screen = self.state_manager.states.get(GameState.CAST)
                if cast_screen is not None:
                    cast_screen.set_subject(return_state=GameState.OVERWORLD)
                self.state_manager.transition_to(GameState.CAST)
                return

            # Pet summon screen - Hunter (tame) and Warlock (summon) only.
            # Non-pet classes get a friendly no-op rather than silently
            # doing nothing, since a keybind that does nothing with zero
            # feedback looks like a bug rather than "not applicable to you".
            if event.key == pygame.K_g:
                target_char = self.state_manager.player
                # The same question the character sheet's Pets/Totems button asks: every class with pets, not the
                # two this used to list (eleven more had pets authored and were told they couldn't summon).
                from ui.screens.character_sheet_screen import CharacterSheetScreen
                state = CharacterSheetScreen._companion_state(target_char)
                if state is not None:
                    self.state_manager.states[state].character = target_char
                    self.state_manager.states[state].return_state = GameState.OVERWORLD
                    self.state_manager.transition_to(state)
                else:
                    self._notify(f"{target_char.char_class}s cannot summon pets or totems.", (240, 140, 140))
                return

            # Shapeshifting is now a real castable ability (see
            # effect_type="shapeshift" in combat/abilities.py) - Bear Form,
            # Spider Form, etc. are cast from the hotbar/spellbook like any
            # other spell, exactly like Kyle asked. The standalone
            # form_screen.py menu + this H-keybind are retired; casting a
            # shapeshift ability calls Character.shift_form() the same way
            # form_screen.py used to, just through the normal ability-use
            # path instead of a separate screen.

            # Earthen Guardian toggle (Shaman Tank) - see guardian_screen.py.
            # T for "Tank/sTance" - G/H/N already taken by pets/forms/cast.
            if event.key == pygame.K_t:
                target_char = self.state_manager.player
                if target_char.char_class == "Shaman":
                    self.state_manager.states[GameState.GUARDIAN].character = target_char
                    self.state_manager.transition_to(GameState.GUARDIAN)
                else:
                    self._notify(f"{target_char.char_class}s cannot use Earthen Guardian.", (240, 140, 140))
                return

            # R = ride/dismount, H = hearthstone (world/travel_manager.py).
            if event.key == pygame.K_r:
                self._toggle_mount()
                return
            if event.key == pygame.K_h and pygame.key.get_mods() & pygame.KMOD_SHIFT and self._second_home():
                self._go_second_home()
            elif event.key == pygame.K_h:
                self._use_hearth()
                return
            if event.key == pygame.K_y:
                self._use_town_recall()
                return
            if event.key == pygame.K_i:
                self._open_survival()
                return
            if event.key == pygame.K_f:
                self._rest("meal")
                return
            if event.key == pygame.K_q:
                self._rest("drink")
                return

            # F10: the Testing menu (ui/screens/testing_screen.py), test only
            if event.key == pygame.K_F10 and DEBUG_LEVEL_BUTTON:
                self._open_testing()
                return

            # Esc with nothing else open: the in-game menu (Resume, Save, Load, Quit to Title)
            if event.key == pygame.K_ESCAPE:
                self._open_menu()
                return

            # F5 quicksave. Until now the game saved exactly once, at
            # character creation, and never again - so a recruited party,
            # every level gained and all loot found was lost on exit.
            if event.key == pygame.K_F5:
                if self.state_manager.save_game():
                    self._notify("Game saved.", (140, 240, 160))
                elif self.state_manager.needs_save_slot:
                    # Not a failure - the game is refusing to guess which of
                    # 15 slots this character belongs in. Saying "Save
                    # failed" here would be both wrong and alarming.
                    self._notify("No save slot chosen. Press Esc and pick one under Save Game.",
                                 (240, 210, 140))
                else:
                    self._notify("Save failed.", (240, 140, 140))
                return

            # Check for interaction (spacebar) - vendor NPC, recruit,
            # ambient flavor NPC, gathering node, chest, or portal
            if event.key == pygame.K_SPACE:
                # Vendor, then recruitable companion, then ambient flavor
                # NPC, then gathering node, then forge, then chest, then
                # portal. All six live on interaction tiles, so order
                # only matters where two could occupy the same tile -
                # which they never should. Chest sits after forge/before
                # portal here for the same reason gathering_node does:
                # it's an instant one-shot action, not a screen
                # transition, so it's grouped with the other "resolve
                # immediately" interactions rather than the dialog-based
                # ones above it.
                vendor = self.zone_manager.get_vendor_at_location()
                recruit = None if vendor else self.zone_manager.get_recruit_at_location()
                ambient_npc = None if (vendor or recruit) else self.zone_manager.get_ambient_npc_at_location()
                gathering_node = None if (vendor or recruit or ambient_npc) else self.zone_manager.get_gathering_node_at_location()
                forge = None if (vendor or recruit or ambient_npc or gathering_node) else self.zone_manager.get_forge_at_location()
                sawmill = None if (vendor or recruit or ambient_npc or gathering_node or forge) else self.zone_manager.get_sawmill_at_location()
                chest = None if (vendor or recruit or ambient_npc or gathering_node or forge or sawmill) else self.zone_manager.get_chest_at_location()

                # something lying here (world/storied.py), when nobody's stood here to talk to. It comes before a herb or an ore: they move about, and
                # one that had come up on the same spot took the key, for good if you hadn't got its trade (the magpie monkey, 24 Dec 2026)
                from world import storied as _storied
                _zm = self.zone_manager
                lying = None if (vendor or recruit or ambient_npc) or not _zm.current_zone \
                    else _storied.at(_zm.current_zone.name, _zm.player_x, _zm.player_y, self.state_manager.player)
                from world.town.visit import refusal as _visit_refusal
                _refused = _visit_refusal(ambient_npc)      # in a friend's town: their house, mail, gate, board
                if _refused:
                    self._notify(_refused, (225, 205, 150), duration=4.0)
                elif lying:
                    self._take_storied(lying)
                elif sawmill:
                    professions_screen = self.state_manager.states.get(GameState.PROFESSIONS)
                    if professions_screen is not None:
                        professions_screen.set_subject(None, return_state=GameState.OVERWORLD)
                        professions_screen.active_tab = "sawmill"
                    self.state_manager.transition_to(GameState.PROFESSIONS)
                elif forge:
                    # Walking onto a Forge and pressing space jumps
                    # straight to the Professions screen's Smelting tab -
                    # same "the interaction IS the shortcut to the
                    # relevant screen" pattern as a vendor opening the
                    # shop dialog, rather than making the player
                    # separately walk to the Forge AND remember to press
                    # K afterward.
                    professions_screen = self.state_manager.states.get(GameState.PROFESSIONS)
                    if professions_screen is not None:
                        professions_screen.set_subject(None, return_state=GameState.OVERWORLD)
                        professions_screen.active_tab = "smelting"
                    self.state_manager.transition_to(GameState.PROFESSIONS)
                elif gathering_node:
                    # Gathering is instant - no dialog screen, unlike NPCs
                    # which always talk first. Walk up, press space, get
                    # the material. Matches WoW's "no cast bar on basic
                    # gathering" feel closely enough for Phase 1; a real
                    # cast-time/interrupt system can come later if Kyle
                    # wants it.
                    if getattr(gathering_node, "pool_tile", None):
                        self._start_cast(gathering_node)
                    else:
                        self._gather_node(gathering_node)
                elif chest:
                    # Also instant, same reasoning as gathering nodes -
                    # no cast bar, no confirm dialog, walk up and press
                    # space.
                    self._open_chest(chest)
                elif vendor:
                    # Every vendor talks first, same as any other NPC -
                    # Kyle's call: a shopkeeper should greet the player
                    # and let them choose Shop/Leave, not skip straight
                    # to the shop screen just because they have nothing
                    # quest-related today. QuestDialogScreen's greeting
                    # mode renders those two buttons for vendor NPCs (see
                    # its is_vendor check) instead of a lone Close button.
                    self.state_manager.transition_to(GameState.QUEST_DIALOG, current_quest_npc=vendor)
                elif recruit:
                    self.state_manager.transition_to(GameState.RECRUIT_DIALOG, current_recruit_npc=recruit)
                elif ambient_npc and getattr(ambient_npc, "plays_cutscene", None):
                    # the fallen piece of the mural (docs/crown_cutscene.md): the cutscene again, and you stay put
                    self.state_manager.transition_to(GameState.CUTSCENE, current_cutscene=ambient_npc.plays_cutscene,
                                                     cutscene_replay=True)
                elif ambient_npc and getattr(ambient_npc, "unmapped_gate", False):
                    from ui.unmapped_panel import GatePanel
                    self.unmapped_panel = GatePanel(self.renderer, self.state_manager.player,
                                                    self.state_manager.get_party())
                elif ambient_npc and getattr(ambient_npc, "unmapped_outpost", False):
                    from ui.unmapped_panel import OutpostPanel
                    self.unmapped_panel = OutpostPanel(self.renderer, self.state_manager.player,
                                                       self.state_manager.get_party())
                elif ambient_npc and getattr(ambient_npc, "unmapped_wall", False):
                    from ui.unmapped_panel import WallPanel
                    self.unmapped_panel = WallPanel(self.renderer, self.state_manager.player,
                                                    self.state_manager.get_party())
                elif ambient_npc and getattr(ambient_npc, "unmapped_way", False):
                    self._unmapped_way_on()
                elif ambient_npc and getattr(ambient_npc, "unmapped_chest", False):
                    self._unmapped_chest()
                elif ambient_npc and getattr(ambient_npc, "unmapped_event", False):
                    self._unmapped_event()
                elif ambient_npc and getattr(ambient_npc, "house_room", None):
                    self._use_house_room(ambient_npc)
                elif ambient_npc and getattr(ambient_npc, "town_game", None):
                    self._start_town_game(ambient_npc.town_game)
                elif ambient_npc and getattr(ambient_npc, "town_waystone", None):
                    self._use_waystone(ambient_npc)
                elif ambient_npc and getattr(ambient_npc, "toggles_five", False):
                    # the five's barrel (world/five_lock.py): flips the lock, and says only barrel things
                    from world.five_lock import toggle
                    self._notify(toggle(), color=(225, 215, 190))
                elif ambient_npc and getattr(ambient_npc, "is_mailbox", False):
                    # a mailbox doesn't talk: it opens (world/mail.py, ui/screens/mail_screen.py)
                    self.state_manager.transition_to(GameState.MAIL)
                elif ambient_npc:
                    self.state_manager.transition_to(GameState.QUEST_DIALOG, current_quest_npc=ambient_npc)
                elif self.zone_manager.link_destination():
                    # a link (world/links.py): across the gap on the same map, no loading
                    kind = self.zone_manager.try_use_link()
                    if kind:
                        from world.links import message as _link_msg
                        self._notify(_link_msg(kind), color=(150, 220, 240), duration=2.5)
                else:
                    # Fall back to portal if nothing else is here. A dungeon's door at level 60 asks Normal or
                    # Heroic first (world/heroic.py).
                    dest = self.zone_manager.portal_destination()
                    from world import heroic
                    here = self.zone_manager.current_zone.name if self.zone_manager.current_zone else None
                    from world.zone_gates import refusal as _gate, door_refusal as _door
                    turned_away = _gate(dest[0], self.state_manager.player) if dest else None
                    if dest and not turned_away and here:
                        turned_away = _door(here, self.zone_manager.player_x, self.zone_manager.player_y)
                    if turned_away:
                        # a level-gated zone (world/zone_gates.py): the walk west into Mulgore needs 60
                        self._notify(turned_away, (240, 170, 120), duration=4.0)
                    elif dest and self._coop_run_door(dest):
                        pass                # the group leader's run: in the way they went in (coop/dungeon.py)
                    elif dest and heroic.walks_in_heroic_only(dest[0], here, self.state_manager.player):
                        # the sea's dungeons are heroic only: the door starts the run itself (world/heroic.HEROIC_ONLY)
                        from world import timewalking as _tw
                        _party = self.state_manager.get_party()
                        _tm = self._travel_manager()
                        _ok, _msg = heroic.walk_in_heroic_only(dest[0], heroic.market_clock(_party), _tm)
                        _tw.leave(_party, _tm)
                        self._notify(_msg, (230, 170, 90))
                        self.zone_manager.try_use_portal()
                    elif dest and self._raid_door(dest, here):
                        self.raid_door = dest           # which of its four difficulties (world/raid_tiers.py)
                    elif dest and heroic.offers_choice(dest[0], here, self.state_manager.player):
                        self.heroic_door = dest
                    else:
                        if self.zone_manager.try_use_portal() and getattr(self.zone_manager, "portal_said", None):
                            self._notify(self.zone_manager.portal_said, (230, 200, 140))
                        if self._play_pending_cutscene():       # a way in with a cutscene of its own (world/cutscenes.WAYS_IN)
                            return
        
        if event.type == pygame.KEYUP:
            # Release keys for continuous movement
            if event.key == pygame.K_w:
                self.keys_pressed['W'] = False
            elif event.key == pygame.K_s:
                self.keys_pressed['S'] = False
            elif event.key == pygame.K_a:
                self.keys_pressed['A'] = False
            elif event.key == pygame.K_d:
                self.keys_pressed['D'] = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if self.recruit_message and getattr(event, "button", 1) == 1 and getattr(self, "_notice_rect", None) and self._notice_rect.collidepoint(mouse_pos):
                self._next_notice()                         # read it: click it away
                return
            if self.ask_chip is not None and self.ask_chip.collidepoint(mouse_pos):
                self._open_argument()
                return
            if getattr(event, "button", 1) == 1 and self._tracker_click(event.pos):
                return
            for rect, rid in self.talk_rects:
                if rect.collidepoint(mouse_pos):
                    self._open_talk(rid)
                    return
            if self.difficulty_button is not None and self.difficulty_button.collidepoint(mouse_pos):
                self._release_movement_keys()                      # the Difficulty menu (experience rate inside it)
                self.difficulty_open = True
                return
            if getattr(self, "_survival_shown", False) and self.SURVIVAL_BADGE.collidepoint(mouse_pos):
                self._open_survival()
                return
            if self.ENCOUNTER_BADGE.collidepoint(mouse_pos):       # the badge is a switch too, like E
                self.encounters_enabled = not self.encounters_enabled
                return
            if getattr(self, "mount_button_rect", None) and self.mount_button_rect.collidepoint(mouse_pos):
                from world.travel_manager import get_travel_manager
                if len(get_travel_manager().owned()) > 1:
                    self._release_movement_keys()
                    self.mount_picker = True
                else:
                    self._toggle_mount()
                return
            if getattr(self, "hearth2_button_rect", None) and self.hearth2_button_rect.collidepoint(mouse_pos):
                self._go_second_home()
                return
            if getattr(self, "hearth_button_rect", None) and self.hearth_button_rect.collidepoint(mouse_pos):
                self._use_hearth()
                return
            if getattr(self, "town_button_rect", None) and self.town_button_rect.collidepoint(mouse_pos):
                self._use_town_recall()
                return
            if getattr(self, "eat_button_rect", None) and self.eat_button_rect.collidepoint(mouse_pos):
                self._open_rest_picker("meal")
                return
            if getattr(self, "cast_button_rect", None) and self.cast_button_rect.collidepoint(mouse_pos):
                node = self.zone_manager.gathering_manager.fishing_node_near(
                    self.zone_manager.player_x, self.zone_manager.player_y)
                if node is not None:
                    self._start_cast(node)
                return
            if getattr(self, "drink_button_rect", None) and self.drink_button_rect.collidepoint(mouse_pos):
                self._open_rest_picker("drink")
                return
            self._handle_tab_click(mouse_pos)
    
    def _release_movement_keys(self):
        for k in self.keys_pressed:
            self.keys_pressed[k] = False

    def _toggle_mount(self):
        from world.travel_manager import get_travel_manager
        mounted, message = get_travel_manager().toggle_mount(self.zone_manager.is_in_cave(),
                                                                self.zone_manager.is_underwater())
        self._notify(message, (140, 220, 160) if mounted or message == "You dismount." else (240, 140, 140))

    def _pick_mount(self, mount_id):
        from world.travel_manager import get_travel_manager
        travel = get_travel_manager()
        self.mount_picker = False
        if mount_id is None:
            if travel.mounted:
                travel.force_dismount()
                self._notify("You dismount.", (140, 220, 160))
            return
        mounted, message = travel.choose_mount(mount_id, self.zone_manager.is_in_cave(),
                                                self.zone_manager.is_underwater())
        self._notify(message, (140, 220, 160) if mounted else (240, 200, 140))

    def _render_mount_picker(self, screen):
        """Every mount you own: name, how fast it is, what it is. The one R rides is marked. Click to ride it."""
        from world.travel_manager import get_travel_manager
        travel = get_travel_manager()
        rows = travel.owned()
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        row_h, w = 52, 560
        items = rows + ([None] if travel.mounted else [])
        h = min(64 + row_h * len(items) + 16, SCREEN_HEIGHT - 80)
        panel = pygame.Rect((SCREEN_WIDTH - w) // 2, max(40, (SCREEN_HEIGHT - h) // 2), w, h)
        pygame.draw.rect(screen, (24, 26, 34), panel, border_radius=10)
        pygame.draw.rect(screen, (150, 130, 80), panel, 2, border_radius=10)
        self.renderer.draw_text(screen, "Ride: pick what R summons", (panel.x + 18, panel.y + 14),
                                color=(235, 225, 170), size="large")
        self.mount_picker_rects = []
        mouse = pygame.mouse.get_pos()
        y = panel.y + 56
        for m in items:
            if y + row_h > panel.bottom - 8:
                break
            r = pygame.Rect(panel.x + 12, y, w - 24, row_h - 6)
            picked = m is not None and m["id"] in (travel.active_mount, travel.active_sea_mount)
            bg = (52, 60, 44) if picked else (44, 48, 60) if r.collidepoint(mouse) else (34, 37, 47)
            pygame.draw.rect(screen, bg, r, border_radius=6)
            if picked:
                pygame.draw.rect(screen, (200, 180, 90), r, 2, border_radius=6)
            if m is None:
                self.renderer.draw_text(screen, "Dismount", (r.x + 14, r.y + 14), color=(220, 220, 230))
                self.mount_picker_rects.append((r, None))
            else:
                # speed comes from your riding skill, not the animal (world/travel_manager.speed_mult), so a mount
                # is a look: the tag says which riding skill it needed
                skill = travel.riding_skill(m["tier"]) or {}
                tag = skill.get("name", f"Tier {m['tier']}").replace(" Riding", "") + " mount"
                self.renderer.draw_text(screen, m["name"] + ("  (riding)" if picked and travel.mounted else ""),
                                        (r.x + 14, r.y + 6), color=(230, 230, 235))
                self.renderer.draw_text(screen, tag, (r.right - 14 - self.renderer._get_font(font_size=14).size(tag)[0],
                                                      r.y + 8), font_size=14, color=(200, 200, 160))
                blurb = m.get("blurb", "")
                font = self.renderer._get_font(font_size=14)
                while blurb and font.size(blurb)[0] > r.width - 28:
                    blurb = blurb[:-4] + "..."
                self.renderer.draw_text(screen, blurb, (r.x + 14, r.y + 26), font_size=14, color=(160, 165, 180))
                self.mount_picker_rects.append((r, m["id"]))
            y += row_h

    def _play_pending_cutscene(self):
        """Hand the screen over to a cutscene that's just been set off (world/cutscenes.py). True if there was one."""
        cs = getattr(self.zone_manager, "pending_cutscene", None)
        if not cs:
            return False
        self.zone_manager.pending_cutscene = None
        for k in self.keys_pressed:
            self.keys_pressed[k] = False
        self.state_manager.zone_manager = self.zone_manager
        self.state_manager.transition_to(GameState.CUTSCENE, current_cutscene=cs)
        return True

    def _use_hearth(self):
        """Teleport to the innkeeper bind. Works anywhere off cooldown, caves and dungeons too."""
        from world.travel_manager import get_travel_manager
        travel = get_travel_manager()
        reason = travel.hearth_block_reason()
        if not reason and getattr(travel, "bind", None):
            # a bind in a level-gated zone, after prestige (world/zone_gates.py); checked before the cooldown is spent
            from world.zone_gates import refusal
            reason = refusal(travel.bind.get("zone"), self.state_manager.player)
        if reason:
            self._notify(reason, (240, 140, 140))
            return
        bind = travel.use_hearth()
        # eight market hours pass (world/market/market.py). The hearth, not the inn: Kyle, 15 Nov 2026, "we need
        # to ensure the inn isn't cheeseable....+8 when we HEARTH only", and the hearth has its own cooldown.
        from world.market.market import on_hearth
        on_hearth(self.state_manager.get_party())
        self._release_movement_keys()
        if not self.zone_manager.transition_to_zone(bind["zone"], bind["x"], bind["y"],
                                                   via_portal=False):
            self._notify("Your hearth bind no longer exists. Visit an innkeeper.", (240, 140, 140))
            return
        self._notify(f"You return to {bind['name']}.", (140, 220, 160))

    def _use_town_recall(self):
        """The recall stone home to your town: its own cooldown, separate from the hearth, and it works anywhere the
        hearth does. The town's waystone then takes you back to where you used it."""
        from world.travel_manager import get_travel_manager
        from world import town
        travel = get_travel_manager()
        zm = self.zone_manager
        here = zm.current_zone.name if zm.current_zone is not None else None
        reason = travel.town_recall_block_reason(here)
        if reason:
            self._notify(reason, (240, 140, 140))
            return
        travel.use_town_recall()
        from world.town.state import visiting as _visiting, own_town as _own_town
        if _visiting() is not None:
            # from a friend's town: home, and your own waystone then takes you back to where you set out from
            from world.town.visit import leave as _leave_visit
            back = _leave_visit(zm)
            if back:
                _own_town().return_to = (back[0], int(back[1]), int(back[2]))
        elif here:
            # the town's waystone puts you one tile below where it was used
            town.get_town().return_to = (here, int(zm.player_x), int(zm.player_y) - 1)
        from world.market.market import on_hearth
        on_hearth(self.state_manager.get_party())
        self._release_movement_keys()
        self._go_to_town()

    def _second_home(self):
        """Where the second hearthstone's bound, or None when they haven't got one or it isn't bound."""
        from world.travel_manager import get_travel_manager
        travel = get_travel_manager()
        return travel.bind2 if travel.bind2 and travel.has_second_hearth() else None

    def _go_second_home(self):
        ok, said = self.use_second_hearth()
        if not ok:
            self._notify(said, (230, 170, 120))

    def use_second_hearth(self):
        """The Collection's Hearthstone of the Second Home: the same trip to its own bind. Returns (ok, message)."""
        from world.travel_manager import get_travel_manager
        travel = get_travel_manager()
        reason = travel.second_hearth_block_reason()
        if not reason and getattr(travel, "bind2", None):
            from world.zone_gates import refusal
            reason = refusal(travel.bind2.get("zone"), self.state_manager.player)
        if reason:
            return False, reason
        bind = travel.use_second_hearth()
        from world.market.market import on_hearth
        on_hearth(self.state_manager.get_party())
        self._release_movement_keys()
        if not self.zone_manager.transition_to_zone(bind["zone"], bind["x"], bind["y"], via_portal=False):
            return False, "Your second home's bind no longer exists. Visit an innkeeper."
        self._notify(f"You return to {bind['name']}.", (140, 220, 160))
        return True, f"You return to {bind['name']}."

    # ---------------------------------------------------------------- eat / drink
    #
    # Kyle, 12 Nov: food and water on the combat hotbar "isnt useable in combat (correct) but
    # clicking it removes it... can we bind food/drink to another use tab somehow?"
    #
    # So: two buttons beside Mount and Hearth. One press sits the WHOLE party down - everyone
    # who is hurt eats, everyone short of mana drinks - each taking the best thing in the bags
    # they are high enough level for. With five companions, feeding them one at a time through
    # the inventory is the chore this replaces.

    def _rest_party(self):
        party = self.state_manager.get_party()
        seen, out = set(), []
        for m in [self.state_manager.player] + list(getattr(party, "members", []) or []):
            if m is not None and id(m) not in seen and getattr(m, "current_health", 1) > 0:
                seen.add(id(m))
                out.append(m)
        return out

    def _rest_stock(self, kind):
        """Meals or drinks in the bags, best first, except that the one picked in the food picker
        (Character.rest_choice) goes first. Consumables all live in the player's list."""
        pool = getattr(self.state_manager.player, "consumables", None) or []
        stock = sorted([c for c in pool if c.consumable_type == kind and c.quantity > 0], key=lambda c: -c.effect_value)
        chosen = (getattr(self.state_manager.player, "rest_choice", None) or {}).get(kind)
        if chosen:
            stock.sort(key=lambda c: 0 if c.consumable_id == chosen else 1)
        return stock

    def _open_rest_picker(self, kind):
        self._release_movement_keys()
        self.rest_picker = kind

    def _pick_rest(self, kind, consumable_id):
        """A row in the picker: remember it as what F / Q use (None = the best you have), then eat or drink it."""
        player = self.state_manager.player
        choice = dict(getattr(player, "rest_choice", None) or {})
        choice[kind] = consumable_id
        player.rest_choice = choice
        self.rest_picker = None
        self._rest(kind)

    @staticmethod
    def _rest_line(c):
        """'Restores 840 health over 18s. Well fed: +6 Stamina for 30 minutes'."""
        from entities.consumable import bonus_text
        bar = "health" if c.consumable_type == "meal" else "mana"
        try:
            amount = c.restore_amount()
        except Exception:                                      # noqa: BLE001
            amount = c.effect_value
        line = f"Restores {amount} {bar} over {int(c.effect_duration)}s"
        if getattr(c, "stat_bonuses", None) and getattr(c, "buff_category", None) in ("food", "drink"):
            word = "Well fed" if c.buff_category == "food" else "Refreshed"
            line += f". {word}: {bonus_text(c.stat_bonuses)} for 30 minutes"
        return line

    def _render_rest_picker(self, screen):
        """What's in the bags to eat (or drink): icon, name, what it restores and any buff, how many. The one F / Q
        uses is marked. Click one to pick it and eat; Esc or a click outside to close."""
        kind = self.rest_picker
        stock = sorted(self._rest_stock(kind), key=lambda c: -c.effect_value)
        chosen = (getattr(self.state_manager.player, "rest_choice", None) or {}).get(kind)
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        screen.blit(overlay, (0, 0))
        row_h, w = 52, 620
        rows = [None] + stock
        h = 64 + row_h * len(rows) + 16
        h = min(h, SCREEN_HEIGHT - 80)
        panel = pygame.Rect((SCREEN_WIDTH - w) // 2, max(40, (SCREEN_HEIGHT - h) // 2), w, h)
        pygame.draw.rect(screen, (24, 26, 34), panel, border_radius=10)
        pygame.draw.rect(screen, (150, 130, 80), panel, 2, border_radius=10)
        title = "Eat" if kind == "meal" else "Drink"
        key = "F" if kind == "meal" else "Q"
        self.renderer.draw_text(screen, f"{title}: pick what {key} uses", (panel.x + 18, panel.y + 14),
                                color=(235, 225, 170), size="large")
        self.rest_picker_rects = []
        y = panel.y + 56
        helper = getattr(self.state_manager, "icon_ui_helper", None)
        mouse = pygame.mouse.get_pos()
        if not stock:
            self.renderer.draw_text(screen, f"You have nothing to {title.lower()}.", (panel.x + 18, y + 8),
                                    color=(240, 140, 140))
        for c in rows:
            if y + row_h > panel.bottom - 8:
                break
            r = pygame.Rect(panel.x + 12, y, w - 24, row_h - 6)
            picked = (c is None and not chosen) or (c is not None and c.consumable_id == chosen)
            bg = (52, 60, 44) if picked else (44, 48, 60) if r.collidepoint(mouse) else (34, 37, 47)
            pygame.draw.rect(screen, bg, r, border_radius=6)
            if picked:
                pygame.draw.rect(screen, (200, 180, 90), r, 2, border_radius=6)
            if c is None:
                self.renderer.draw_text(screen, "Best you have", (r.x + 54, r.y + 6), color=(220, 220, 230))
                self.renderer.draw_text(screen, "Everyone takes the best they're high enough level for",
                                        (r.x + 54, r.y + 26), font_size=14, color=(160, 165, 180))
                self.rest_picker_rects.append((r, None))
            else:
                if helper is not None:
                    try:
                        surf = helper.get_item_icon_surface({"name": c.name, "icon_id": getattr(c, "icon_id", None)},
                                                            size=38)
                        if surf:
                            screen.blit(surf, (r.x + 6, r.y + 4))
                    except Exception:                          # noqa: BLE001
                        pass
                self.renderer.draw_text(screen, c.name, (r.x + 54, r.y + 6), color=(230, 230, 235))
                self.renderer.draw_text(screen, f"x{c.quantity}", (r.right - 54, r.y + 6), color=(200, 200, 160))
                line = self._rest_line(c)
                font = self.renderer._get_font(font_size=14)
                while line and font.size(line)[0] > r.width - 70:
                    line = line[:-2]
                    if font.size(line + "...")[0] <= r.width - 70:
                        line = line + "..."
                        break
                self.renderer.draw_text(screen, line, (r.x + 54, r.y + 26), font_size=14, color=(160, 200, 160))
                self.rest_picker_rects.append((r, c.consumable_id))
            y += row_h
        self.rest_picker_close = panel

    @staticmethod
    def _rest_needs(member, kind):
        if any(k == kind for k, _n, _left in member.consumable_regen_active()):
            return False                                   # already eating / drinking
        if kind == "meal":
            return member.current_health < member.health
        return getattr(member, "mana", 0) > 0 and member.current_mana < member.mana

    def _rest(self, kind):
        """Everyone who needs it eats (kind='meal') or drinks (kind='drink')."""
        verb, noun, bar = (("eat", "food", "health") if kind == "meal" else ("drink", "water", "mana"))
        red, green = (240, 140, 140), (140, 220, 160)
        if self._unmapped_cursed("empty_pockets"):
            self._notify("Curse of Empty Pockets: you can't use potions, food or drink on this run.", red)
            return 0
        stock = self._rest_stock(kind)
        if not stock:
            self._notify(f"You have no {noun}.", red)
            return 0
        pool = self.state_manager.player.consumables
        fed, used = 0, {}
        needy = [m for m in self._rest_party() if self._rest_needs(m, kind)]
        if not needy:
            self._notify(f"Everyone is at full {bar}.", green)
            return 0
        served = set()
        for member in needy:
            if id(member) in served:
                continue                  # a party feast already fed them
            choice = next((c for c in stock if c.quantity > 0 and c.can_use(member)), None)
            if choice is None:
                continue
            if choice.use(member, party=self._rest_party()):
                if getattr(choice, "party_feast", False):
                    served |= {id(m) for m in self._rest_party()}
                    from world.camp import lay
                    lay(choice, self.zone_manager)
                fed += 1
                used[choice.name] = used.get(choice.name, 0) + 1
                if choice.quantity <= 0 and choice in pool:
                    pool.remove(choice)
        if not fed:
            self._notify(f"Nothing in your bags that anyone can {verb} yet.", red)
            return 0
        what = ", ".join(f"{n} x{q}" if q > 1 else n for n, q in used.items())
        short = len(needy) - fed
        who = "You sit down" if len(self._rest_party()) == 1 else f"{fed} of you sit down"
        self._notify(f"{who} to {verb}: {what}." + (f" Not enough for {short} more." if short else ""), green)
        return fed

    #: where the two badges sit: the strip under the Mount / Hearth / Eat / Drink buttons
    BADGE_Y = 668
    MAIL_BADGE = pygame.Rect(20, BADGE_Y, 176, 38)
    ENCOUNTER_BADGE = pygame.Rect(206, BADGE_Y, 200, 38)
    SURVIVAL_BADGE = pygame.Rect(416, BADGE_Y, 250, 38)

    def _open_survival(self):
        from ui.survival_panel import SurvivalPanel, offered
        if not offered(self.state_manager.player, self.state_manager.get_party()):
            self._notify("Nobody with you knows Survival. An Alchemy trainer can teach it.", (240, 200, 140))
            return
        self._release_movement_keys()
        self.survival = SurvivalPanel(self.state_manager, self.zone_manager, self.renderer)

    def _render_survival_badge(self, screen):
        """Opens the Survival window, and says what you're tracking."""
        from ui.survival_panel import offered
        from world import tracking
        self._survival_shown = offered(self.state_manager.player, self.state_manager.get_party())
        if not self._survival_shown:
            return
        name = tracking.following(getattr(self.zone_manager.current_zone, "name", None))
        if name and (self.zone_manager.creature_manager.creatures.get(name) or {}).get("is_boss") and not tracking.beaten(name):
            name = "something rare"
        r = self.SURVIVAL_BADGE
        col = (120, 210, 140) if name else (200, 180, 120)
        pygame.draw.rect(screen, (24, 28, 24), r, border_radius=8)
        pygame.draw.rect(screen, col, r, 2, border_radius=8)
        x, y = r.x + 22, r.centery                              # a little tent
        pygame.draw.polygon(screen, col, ((x, y - 10), (x - 12, y + 9), (x + 12, y + 9)), 2)
        pygame.draw.line(screen, col, (x, y - 2), (x, y + 9), 2)
        text = f"Tracking {name}" if name else "Survival (I)"
        font = self.renderer._get_font()
        while font.size(text)[0] > r.w - 52:
            text = text.rstrip("…")[:-1].rstrip() + "…"
        self.renderer.draw_text(screen, text, (r.x + 42, r.y + 9), color=col)

    #: the experience rate switch (world/xp_rate.py): the empty corner under the leader's bars, level with the badges
    XP_TOGGLE_X, XP_TOGGLE_W = 840, 230

    def _render_xp_toggle(self, screen):
        """The Difficulty box, where the experience pill used to be (Kyle, 25 Nov 2026: "add a small box where the EXP
        bar is, that opens a new menu. We can call it 'Difficulty'"). It says the experience rate at a glance, and
        "custom" when any monster setting is off 1x, so nobody forgets they turned something up."""
        from world.xp_rate import current, label
        from world.player_difficulty import is_default
        x, y, w = self.XP_TOGGLE_X, self.BADGE_Y, self.XP_TOGGLE_W
        r = pygame.Rect(x, y, w, 38)
        self.difficulty_button = r
        hover = r.collidepoint(pygame.mouse.get_pos())
        custom = not is_default()
        pygame.draw.rect(screen, (44, 38, 26) if hover else (28, 26, 32), r, border_radius=8)
        pygame.draw.rect(screen, (214, 180, 96) if hover else (130, 108, 60), r, 2, border_radius=8)
        # a small jewel: gold when any monster setting is off 1x, so nobody forgets they turned something up
        cx, cy = r.x + 18, r.centery
        jewel = (214, 180, 96) if custom else (84, 76, 60)
        pygame.draw.polygon(screen, jewel, [(cx, cy - 6), (cx + 6, cy), (cx, cy + 6), (cx - 6, cy)])
        self._diff_blit(screen, "Difficulty", 16, (240, 220, 160) if hover else (222, 210, 170), "bold",
                        midleft=(r.x + 32, r.centery - 1))
        from world import challenges as CH
        k = len(CH.active())
        said = f"{k} challenge{'s' if k != 1 else ''} on" if k else "challenges" if CH.can_pick() else f"EXP {label(current())}"
        self._diff_blit(screen, said, 13, (214, 180, 96) if k or CH.can_pick() or current() != 1.0 else (150, 142, 128),
                        "italic", midright=(r.right - 14, r.centery))

    # THE DIFFICULTY WINDOW. Kyle, 25 Nov 2026: "Make the tabbed window look nice and elegant... not slop lol". One tab
    # for experience and one for each kind of place; each tab is a notched slider or two, the way a settings window in
    # a real game reads, with the house frame (Renderer.draw_panel) and Lora throughout.
    DIFF_W, DIFF_H = 900, 540
    DIFF_EASIER = (128, 196, 214)       # a step below 1x reads cool
    DIFF_HARDER = (226, 168, 84)        # a step above reads warm

    def _diff_font(self, size, face="regular"):
        from ui import theme
        cache = self.__dict__.setdefault("_diff_fonts", {})
        key = (size, face)
        if key not in cache:
            path = {"bold": theme.FONT_BOLD, "italic": theme.FONT_ITALIC}.get(face, theme.FONT_REGULAR)
            cache[key] = pygame.font.Font(path, size)
        return cache[key]

    def _diff_blit(self, screen, text, size, color, face="regular", **anchor):
        surf = self._diff_font(size, face).render(text, True, color)
        rect = surf.get_rect(**anchor)
        screen.blit(surf, rect)
        return rect

    def _diff_tabs(self):
        from world import player_difficulty as pd
        return [("vows", "Challenges", 0), ("xp", "Experience", 0)] + [(c, t, {"skull": 1, "frontier": 2}.get(c, 0)) for c, t in pd.CATEGORIES]

    @staticmethod
    def _diff_change_text(v, noun):
        if abs(v - 1.0) < 1e-9:
            return "As tuned"
        pct = int(round((v - 1.0) * 100))
        return f"{'+' if pct > 0 else ''}{pct}% {noun}"

    def _diff_slider(self, screen, area, y, title, noun, values, chosen, action_of, label):
        """A track with a notch per step. The stretch from 1x to the chosen step is lit (warm for harder, cool for
        easier), the chosen notch is a gold jewel, and the step labels sit under the notches."""
        from ui import theme
        from world import player_difficulty
        shut = player_difficulty.locked()
        mouse = pygame.mouse.get_pos() if not shut else (-9, -9)
        x0, x1 = area.x + 44, area.right - 44
        self._diff_blit(screen, title, 18, theme.TEXT, "bold", topleft=(area.x + 28, y))
        tone = theme.TEXT_DIM if abs(chosen - 1.0) < 1e-9 else (self.DIFF_HARDER if chosen > 1 else self.DIFF_EASIER)
        self._diff_blit(screen, self._diff_change_text(chosen, noun), 15, tone, "italic",
                        topright=(area.right - 28, y + 3))
        ty = y + 50
        xs = [x0 + (x1 - x0) * i / (len(values) - 1) for i in range(len(values))]
        pygame.draw.line(screen, (12, 11, 14), (x0, ty + 1), (x1, ty + 1), 6)
        pygame.draw.line(screen, (58, 52, 44), (x0, ty), (x1, ty), 4)
        one = values.index(1.0) if 1.0 in values else 0
        pick = values.index(chosen) if chosen in values else min(range(len(values)), key=lambda i: abs(values[i] - chosen))
        if pick != one:
            a, b = sorted((xs[one], xs[pick]))
            pygame.draw.line(screen, self.DIFF_HARDER if pick > one else self.DIFF_EASIER, (a, ty), (b, ty), 4)
        hovered = None
        for i, v in enumerate(values):
            cx = int(xs[i])
            hit = pygame.Rect(cx - 30, ty - 22, 60, 58)
            if hit.collidepoint(mouse):
                hovered = i
            if not shut:
                self.difficulty_rects.append((hit, action_of(v)))
        for i, v in enumerate(values):
            cx = int(xs[i])
            if i == pick:
                glow = pygame.Surface((44, 44), pygame.SRCALPHA)
                pygame.draw.circle(glow, (214, 180, 96, 46), (22, 22), 21)
                pygame.draw.circle(glow, (214, 180, 96, 70), (22, 22), 15)
                screen.blit(glow, (cx - 22, ty - 22))
                pygame.draw.circle(screen, (40, 30, 14), (cx, ty), 11)
                pygame.draw.circle(screen, theme.ACCENT, (cx, ty), 9)
                pygame.draw.circle(screen, (250, 228, 160), (cx - 2, ty - 3), 3)
            else:
                lit = (min(one, pick) <= i <= max(one, pick)) and pick != one
                fill = (self.DIFF_HARDER if pick > one else self.DIFF_EASIER) if lit else (30, 28, 34)
                pygame.draw.circle(screen, (12, 11, 14), (cx, ty), 8)
                pygame.draw.circle(screen, fill, (cx, ty), 6)
                ring = theme.FRAME_SELECTED if i == hovered else (theme.FRAME if i == one else theme.FRAME_INNER)
                pygame.draw.circle(screen, ring, (cx, ty), 7, 1)
            col = theme.TEXT_HEADING if i == pick else (theme.TEXT if i == hovered else theme.TEXT_DIM)
            self._diff_blit(screen, label(v), 15, col, "bold" if i == pick else "regular", midtop=(cx, ty + 18))

    def _diff_button(self, screen, rect, text):
        self.renderer.draw_button(screen, rect, text)

    def _render_difficulty(self, screen):
        """Experience, then monster health and damage for each of the four kinds of place, each set on its own from
        0.5x to 2x (Kyle, 25 Nov 2026). 1x everywhere is the game exactly as tuned."""
        from ui import theme
        from ui.skull_mark import skull
        from world.xp_rate import RATES, current, label as xp_label
        from world import player_difficulty as pd
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((6, 5, 8, 175))
        screen.blit(overlay, (0, 0))
        panel = pygame.Rect((SCREEN_WIDTH - self.DIFF_W) // 2, (SCREEN_HEIGHT - self.DIFF_H) // 2,
                            self.DIFF_W, self.DIFF_H)
        self.difficulty_panel = panel
        self.difficulty_rects = []
        self.renderer.draw_panel(screen, panel)
        tab = getattr(self, "difficulty_tab", "xp")
        mouse = pygame.mouse.get_pos()

        # heading, and a gold rule with a jewel in its middle
        self._diff_blit(screen, "Difficulty", 30, theme.TEXT_HEADING, "bold", topleft=(panel.x + 32, panel.y + 20))
        self._diff_blit(screen, "How hard the world is. At 1x, with no challenges on, it plays as it was tuned.",
                        15, theme.TEXT_DIM, "italic", topleft=(panel.x + 34, panel.y + 62))
        ry = panel.y + 94
        pygame.draw.line(screen, theme.FRAME_INNER, (panel.x + 32, ry), (panel.right - 32, ry), 1)
        mid = panel.centerx
        pygame.draw.polygon(screen, theme.ACCENT, [(mid, ry - 5), (mid + 5, ry), (mid, ry + 5), (mid - 5, ry)])

        # the tabs
        tabs = self._diff_tabs()
        gap, tx, tw_all = 8, panel.x + 32, panel.width - 64
        tw = (tw_all - gap * (len(tabs) - 1)) // len(tabs)
        ty, th = panel.y + 112, 58
        body = pygame.Rect(panel.x + 32, ty + th - 1, tw_all, 294)
        for n, (key, title, n_sk) in enumerate(tabs):
            r = pygame.Rect(tx + n * (tw + gap), ty, tw, th)
            on = key == tab
            hover = r.collidepoint(mouse) and not on
            top, bottom = ((50, 46, 52), (30, 28, 34)) if on else (((40, 38, 44), (24, 23, 28)) if hover
                                                                   else ((28, 27, 32), (18, 17, 21)))
            self.renderer.draw_vgradient(screen, r, top, bottom)
            frame = theme.FRAME if on else (theme.FRAME_INNER if hover else (62, 56, 44))
            pygame.draw.lines(screen, frame, False, [(r.x, r.bottom), (r.x, r.y), (r.right - 1, r.y),
                                                     (r.right - 1, r.bottom)], 1)
            if on:
                pygame.draw.line(screen, theme.ACCENT, (r.x + 1, r.y + 1), (r.right - 2, r.y + 1), 2)
            # the tab's name, with its skulls the way the zone banner wears them
            name_col = theme.TEXT_HEADING if on else (theme.TEXT if hover else theme.TEXT_DIM)
            name = self._diff_font(15, "bold").render(title, True, name_col)
            mark = skull(14) if n_sk else None
            mw = (mark.get_width() + 3) * n_sk if mark else 0
            if name.get_width() + mw > tw - 14:
                name = self._diff_font(13, "bold").render(title, True, name_col)
            nx = r.centerx - (name.get_width() + mw + (4 if mark else 0)) // 2
            screen.blit(name, (nx, r.y + 9))
            for k in range(n_sk):
                screen.blit(mark, (nx + name.get_width() + 5 + k * (mark.get_width() + 3), r.y + 12))
            # what it's set to, small underneath
            if key == "vows":
                from world import challenges as CH
                k = len(CH.active())
                sub, changed = (f"{k} on" if k else "pick at level 1" if CH.can_pick() else "none on"), bool(k)
            elif key == "xp":
                v = current()
                sub, changed = xp_label(v), v != 1.0
            else:
                h, d = pd.get(key, "health"), pd.get(key, "damage")
                sub, changed = f"HP {pd.label(round(h, 2))}   Dmg {pd.label(round(d, 2))}", (h != 1.0 or d != 1.0)
            self._diff_blit(screen, sub, 12, theme.ACCENT if changed else (112, 106, 98), "italic",
                            midtop=(r.centerx, r.y + 34))
            self.difficulty_rects.append((r, ("tab", key)))

        # the page under the chosen tab, joined to it
        self.renderer.draw_vgradient(screen, body, (30, 28, 34), theme.PANEL_INSET_BOTTOM)
        pygame.draw.rect(screen, theme.FRAME, body, 1)
        on_r = pygame.Rect(tx + [t[0] for t in tabs].index(tab) * (tw + gap), ty, tw, th)
        pygame.draw.line(screen, (30, 28, 34), (on_r.x + 1, body.y), (on_r.right - 2, body.y), 1)

        blurbs = {
            "vows": "",
            "xp": "How much experience quests and kills give you.",
            "open": "The open world, its rares, and the small caves along the way.",
            "dungeon": "Five-player dungeons, bosses and trash alike, and every heroic run.",
            "skull": "Hidden places, marked with one skull beside their name.",
            "frontier": "The deepest hidden places, marked with two skulls.",
        }
        shut = tab != "vows" and pd.locked()
        self._diff_blit(screen, "Your challenge sets this. Your own settings come back when it's over." if shut else blurbs[tab], 15, self.DIFF_HARDER if shut else theme.TEXT_DIM,
                        "italic", topleft=(body.x + 28, body.y + 20))
        if tab == "vows":
            self._diff_challenges(screen, body)
        elif tab == "xp":
            self._diff_slider(screen, body, body.y + 100, "Experience from quests and kills", "experience",
                              RATES, current(), lambda v: ("xp", v), xp_label)
            self._diff_extras(screen, body)
        else:
            self._diff_slider(screen, body, body.y + 56, "Monster health", "health", pd.STEPS, pd.get(tab, "health"),
                              lambda v, c=tab: ("diff", c, "health", v), pd.label)
            self._diff_slider(screen, body, body.y + 160, "Monster damage", "damage", pd.STEPS,
                              pd.get(tab, "damage"), lambda v, c=tab: ("diff", c, "damage", v), pd.label)

        # footer
        fy = panel.bottom - 58
        self._diff_blit(screen, "Applies from your next fight, and saves with this character.", 14, theme.TEXT_DIM,
                        "italic", midleft=(panel.x + 34, fy + 19))
        done = pygame.Rect(panel.right - 32 - 120, fy, 120, 38)
        reset = pygame.Rect(done.x - 12 - 190, fy, 190, 38)
        self._diff_button(screen, reset, "Reset all to 1x")
        self._diff_button(screen, done, "Done")
        self.difficulty_rects.append((reset, ("reset",)))
        self.difficulty_rects.append((done, ("close",)))

    def _diff_extras(self, screen, body):
        """Under the slider: what prestiges add, with its switch, and what this week adds (Kyle, 27 Dec 2026)."""
        from ui import theme
        from world import prestige as P, world_buff as WB
        party = self.state_manager.get_party()
        y, n = body.y + 200, int(getattr(party.player, "prestige_level", 0) or 0)
        if n:
            on = P.quicker(party)
            box = pygame.Rect(body.x + 30, y, 18, 18)
            pygame.draw.rect(screen, (20, 19, 23), box)
            pygame.draw.rect(screen, theme.ACCENT if on else theme.FRAME_INNER, box, 1)
            if on:
                pygame.draw.rect(screen, theme.ACCENT, box.inflate(-8, -8))
            gives = min(P.XP_MOST, P.XP_A_PRESTIGE * n)
            self._diff_blit(screen, f"{gives}% more experience from everything, for prestige {n}", 16, theme.TEXT if on else (112, 106, 98), "bold", midleft=(box.right + 12, box.centery))
            self.difficulty_rects.append((pygame.Rect(box.x - 4, box.y - 6, body.width - 60, 30), ("prestige_xp",)))
        if WB.on(party):
            w = WB.now()
            self._diff_blit(screen, f"{w['name']}: {w['text']}", 15, (214, 180, 96), "italic", topleft=(body.x + 30, y + 40))

    def _diff_challenges(self, screen, body):
        """The challenges (world/challenges.py): two columns to switch on at level 1 and off whenever you like, and what the one under the mouse
        asks of you along the bottom."""
        from ui import theme
        from world import challenges as CH
        party = self.state_manager.get_party()
        s, free = CH.state(party), CH.can_pick(party)
        mouse, shown = pygame.mouse.get_pos(), None
        w, h, rows = (body.width - 40) // 2, 22, (len(CH.C) + 1) // 2
        for i, c in enumerate(CH.C.values()):
            r = pygame.Rect(body.x + 14 + (i // rows) * (w + 12), body.y + 10 + (i % rows) * (h + 2), w, h)
            on, lost, no = c["id"] in s["on"], c["id"] in s["lost"], CH.why_not(c["id"], party)
            hover = r.collidepoint(mouse)
            if hover:
                shown = (c, on, lost, no)
                pygame.draw.rect(screen, (46, 42, 50), r, border_radius=5)
            box = pygame.Rect(r.x + 6, r.centery - 7, 14, 14)
            pygame.draw.rect(screen, (20, 19, 23), box)
            pygame.draw.rect(screen, theme.ACCENT if on else theme.FRAME_INNER, box, 1)
            if on:
                pygame.draw.rect(screen, theme.ACCENT, box.inflate(-6, -6))
            col = theme.TEXT_HEADING if on else (170, 96, 84) if lost else theme.TEXT if free and not no else (112, 106, 98)
            self._diff_blit(screen, c["name"], 15, col, "bold" if on else "regular", midleft=(r.x + 28, r.centery - 1))
            kept = s["kept"].get(c["id"], 0)
            tail = "lost" if lost else f"+{c['points']} point{'s' if c['points'] != 1 else ''}"
            self._diff_blit(screen, (f"kept {kept} time{'s' if kept != 1 else ''}   " if kept else "") + tail, 13, theme.ACCENT if on else (112, 106, 98), "italic", midright=(r.right - 8, r.centery - 1))
            if on or (free and not no):
                self.difficulty_rects.append((r, ("vow", c["id"])))
        lines = []
        if shown:
            c, on, lost, no = shown
            text = c["text"]
            if on and c["id"] == "clock" and not free:
                text += " Done: " + (", ".join(d for d, _n, done in CH.clock_left(party) if done) or "none yet") + "."
            lines = [(text, theme.TEXT)]
            if lost:
                lines.append((s["lost"][c["id"]], (200, 120, 104)))
            elif not on and no:
                lines.append((no, (200, 150, 104)))
            elif on and getattr(self, "_vow_sure", None) == c["id"]:
                lines.append(("Click again to drop it. You can't pick it up again on this climb.", (220, 160, 104)))
        else:
            lines = [("Pick as many as you like at level 1, and drop any of them whenever you like. Whatever's still on at level 60 gives you points for the sky, "
                      "an achievement and a title.", theme.TEXT_DIM)]
        y = body.y + 14 + rows * (h + 2)
        for text, col in lines:
            for line in self._diff_wrap(text, 14, body.width - 40):
                self._diff_blit(screen, line, 14, col, "regular", topleft=(body.x + 18, y))
                y += 18

    def _diff_wrap(self, text, size, width):
        f, out, cur = self._diff_font(size), [], ""
        for word in text.split():
            t = f"{cur} {word}".strip()
            if f.size(t)[0] > width and cur:
                out.append(cur)
                cur = word
            else:
                cur = t
        return out + [cur]

    def _difficulty_pick(self, action):
        party = self.state_manager.get_party()
        kind = action[0]
        if kind == "vow":
            from world import challenges as CH
            cid = action[1]
            if not CH.on(cid, party):
                ok, line = CH.pick(cid, party)
            elif CH.can_pick(party) or getattr(self, "_vow_sure", None) == cid:
                ok, line = CH.drop(cid, party)
            else:
                self._vow_sure = cid
                return
            self._vow_sure = None
            self._notify(line, (230, 200, 120))
            return
        self._vow_sure = None
        from world.player_difficulty import locked as is_locked
        if kind == "close":
            self.difficulty_open = False
        elif kind == "tab":
            self.difficulty_tab = action[1]
        elif kind in ("xp", "diff", "reset") and is_locked():
            self._notify("Your challenge sets the difficulty.", (230, 200, 120))
        elif kind == "prestige_xp":
            party.prestige_xp = not party.prestige_xp
            self._notify("You learn faster for each time you've prestiged." if party.prestige_xp else "Prestiges don't give you more experience until you switch it back on.", (230, 200, 120))
        elif kind == "xp":
            from world.xp_rate import set_rate, label
            if set_rate(party, action[1]):
                self._notify(f"Experience from quests and kills is now {label(action[1])}.", (230, 200, 120))
        elif kind == "diff":
            from world import player_difficulty as pd
            _k, cat, what, v = action
            if pd.set_step(party, cat, what, v):
                self._notify(f"{dict(pd.CATEGORIES)[cat]}: {dict(pd.WHATS)[what].lower()} is now {pd.label(v)}.",
                             (230, 200, 120))
        elif kind == "reset":
            from world import player_difficulty as pd
            from world.xp_rate import set_rate
            pd.reset(party)
            set_rate(party, 1.0)
            self._notify("Everything is back to 1x: experience, monster health and monster damage.", (230, 200, 120))

    def _render_unmapped_card(self, screen, zone):
        """In the Unmapped, top right of the map: the depth, the next checkpoint, and what you're carrying that isn't
        safe yet (Kyle, 18 Dec 2026: "when inside the unmapped we should have an indicator somehow about what we have
        collected/stored")."""
        try:
            from world.unmapped import UNMAPPED_ZONE
            if getattr(zone, "name", None) != UNMAPPED_ZONE:
                return
            from world.unmapped import run as _R
            run = _R.current()
            if run is None:
                return
            cp = _R.CHECKPOINT
            nxt = (run.depth // cp + 1) * cp
            c = run.carried
            got = []
            if c["items"]:
                got.append(f"{len(c['items'])} piece{'s' if len(c['items']) != 1 else ''} of gear")
            if c["fragments"]:
                got.append(f"{c['fragments']} Fragment{'s' if c['fragments'] != 1 else ''}")
            n_goods = sum(c["goods"].values())
            if n_goods:
                got.append(f"{n_goods} goods")
            lines = [(f"Depth {run.depth}", (236, 214, 150)),
                     (f"Checkpoint at depth {nxt}", (190, 190, 200)),
                     ("Carrying: " + (", ".join(got) if got else "nothing yet"),
                      (240, 190, 120) if got else (160, 160, 170))]
            if got:
                lines.append(("Kept once you reach the checkpoint", (160, 160, 170)))
        except Exception:                                   # noqa: BLE001
            return
        r = self.renderer
        w = max(r.font_small.size(text)[0] for text, _c in lines) + 24
        h = 10 + 18 * len(lines)
        x, y = VIEWPORT_X + VIEWPORT_WIDTH - w - 10, VIEWPORT_Y + 52
        card = pygame.Surface((w, h), pygame.SRCALPHA)
        card.fill((14, 10, 30, 195))
        screen.blit(card, (x, y))
        pygame.draw.rect(screen, (140, 110, 200), (x, y, w, h), 1)
        for i, (text, col) in enumerate(lines):
            r.draw_text(screen, text, (x + 12, y + 6 + 18 * i), color=col, size="small")

    def _render_town_calendar(self, screen, zone):
        """In your town, top right of the map: the season's globe, a ribbon under it with the day and year, and on an
        event's day a red ribbon with the event's name (Kyle, 18 Dec 2026: "lets have a nice icon for each season ...
        and maybe a small banner under them which will say the day + festival"). Art: assets/ui/seasons/."""
        try:
            from world.town import TOWN_ZONE
            if getattr(zone, "name", None) != TOWN_ZONE:
                return
            from world.town.state import get_town
            from world.town.works import now
            from world.town.seasons import LENGTH, NAMES
            from world.town.events import today
            t = get_town()
            if not t.founded:
                return
            from world.town.seasons import cal as _cal
            clock = now()
            day = _cal(clock // 24, t)                     # counted from the day the land was claimed
            season = NAMES[(day // LENGTH) % 4]
            year = day // (LENGTH * 4) + 1
            got = today(clock, t)
            event = None
            if got:
                ev = got[1].get("name", "a town event")
                event = ev[:1].upper() + ev[1:]
        except Exception:                                   # noqa: BLE001
            return
        r = self.renderer
        art = self.__dict__.setdefault("_season_art", {})

        def img(name, w):
            key = (name, w)
            if key not in art:
                try:
                    src = pygame.image.load(f"assets/ui/seasons/{name}.png").convert_alpha()
                    h = int(src.get_height() * w / src.get_width())
                    art[key] = pygame.transform.smoothscale(src, (w, h))
                except Exception:                           # noqa: BLE001
                    art[key] = None
            return art[key]

        rib_w = 210
        right = VIEWPORT_X + VIEWPORT_WIDTH - 12
        cx = right - rib_w // 2
        y = VIEWPORT_Y + 48
        globe = img(season, 76)
        if globe is not None:
            screen.blit(globe, (cx - globe.get_width() // 2, y))
            y += globe.get_height() - 10
        f = r._get_font(font_size=14)
        for name, text in (("ribbon_plain", f"Day {day % LENGTH + 1} of {LENGTH}, year {year}"),
                           ("ribbon_festival", event)):
            if not text:
                continue
            rib = img(name, rib_w)
            if rib is not None:
                screen.blit(rib, (cx - rib.get_width() // 2, y))
                ty = y + rib.get_height() // 2 - f.get_height() // 2 - 2
                y += rib.get_height() - 2
            else:
                ty = y
                y += 22
            text = r.truncate(text, rib_w - 64, font_size=14)
            r.draw_text_shadow(screen, text, (cx - f.size(text)[0] // 2, ty), f, color=(250, 240, 215))

    def _render_status_badges(self, screen):
        """New mail (a gold badge that breathes, with the raised flag and how many letters are waiting) and the
        encounter switch beside it. The encounter badge never moves, mail or no mail, so it's always where you
        last saw it."""
        import math
        now = pygame.time.get_ticks() / 1000.0
        unread = 0
        try:
            from world.market.market import market_of
            m = market_of(self.state_manager.get_party())
            if m.mail is not None:
                unread = int(m.mail.unread(m.clock) or 0)
        except Exception:
            unread = 0
        if unread:
            r = self.MAIL_BADGE
            glow = 0.5 + 0.5 * math.sin(now * 3.0)
            edge = (int(200 + 55 * glow), int(150 + 60 * glow), int(60 + 40 * glow))
            pygame.draw.rect(screen, (46, 34, 18), r, border_radius=8)
            pygame.draw.rect(screen, edge, r, 2, border_radius=8)
            try:
                from ui.market_widgets import ui_icon
                screen.blit(ui_icon("mail_flag_up", 30), (r.x + 6, r.y + 4))
            except Exception:
                pygame.draw.rect(screen, (220, 60, 50), (r.x + 10, r.y + 10, 18, 14))
            self.renderer.draw_text(screen, "New mail", (r.x + 44, r.y + 9), color=(250, 214, 130))
            # the count in a red bubble on the flag's corner, like a phone's
            n = str(unread if unread < 100 else "99+")
            font = self.renderer._get_font(font_size=14)
            txt = font.render(n, True, (255, 255, 255))
            bw = max(18, txt.get_width() + 8)
            bubble = pygame.Rect(r.x + 26, r.y - 6, bw, 18)
            pygame.draw.rect(screen, (200, 40, 40), bubble, border_radius=9)
            pygame.draw.rect(screen, (255, 230, 200), bubble, 1, border_radius=9)
            screen.blit(txt, txt.get_rect(center=bubble.center))
        r = self.ENCOUNTER_BADGE
        on = bool(self.encounters_enabled)
        col = (100, 200, 100) if on else (210, 100, 100)
        pygame.draw.rect(screen, (24, 28, 24) if on else (32, 22, 22), r, border_radius=8)
        pygame.draw.rect(screen, col, r, 2, border_radius=8)
        # crossed swords for "fights can find you", struck through when they can't
        cx, cy = r.x + 22, r.centery
        pygame.draw.line(screen, col, (cx - 8, cy + 8), (cx + 8, cy - 8), 3)
        pygame.draw.line(screen, col, (cx - 8, cy - 8), (cx + 8, cy + 8), 3)
        if not on:
            pygame.draw.circle(screen, col, (cx, cy), 12, 2)
        self.renderer.draw_text(screen, f"Encounters (E): {'ON' if on else 'OFF'}", (r.x + 40, r.y + 9), color=col)
        self._render_survival_badge(screen)

    def _render_travel_hud(self, screen):
        """Small ride/hearth strip under the viewport (click or press R / H)."""
        from world.travel_manager import get_travel_manager
        travel = get_travel_manager()
        mount = travel.current_mount()
        if travel.mounted and mount:
            mlabel, mcolor = f"Dismount (R): {mount['name']}", (60, 120, 70)
        elif mount:
            mlabel, mcolor = f"Mount (R): {mount['name']}", (30, 90, 110)
        else:
            mlabel, mcolor = "Mount (R): none", (50, 50, 56)
        self.mount_button_rect = pygame.Rect(20, 630, 235, 28)
        self.renderer.draw_button(screen, self.mount_button_rect, mlabel, color=mcolor)

        if travel.hearth_ready():
            hlabel, hcolor = f"Hearth (H): {travel.bind['name']}", (30, 90, 110)
        else:
            hlabel, hcolor = f"Hearth (H): {travel.hearth_steps_left} steps", (50, 50, 56)
        # the second home has half of it, once it's bound somewhere (Kyle, 27 Dec 2026: "binding second hearthstone does nothing": it could only be used from the Collection)
        second = self._second_home()
        self.hearth_button_rect, self.hearth2_button_rect = pygame.Rect(265, 630, 115 if second else 235, 28), pygame.Rect(385, 630, 115, 28) if second else None
        if second:
            left = travel.hearth2_steps_left
            hlabel = travel.bind["name"] if travel.hearth_ready() else f"H: {travel.hearth_steps_left} steps"
            self.renderer.draw_button(screen, self.hearth2_button_rect, f"{left} steps" if left > 0 else second["name"], color=(50, 50, 56) if left > 0 else (30, 90, 110))
        self.renderer.draw_button(screen, self.hearth_button_rect, hlabel, color=hcolor)
        for r, bind, key in ((self.hearth_button_rect, travel.bind, "H"), (self.hearth2_button_rect, second, "Shift+H")) if second else ():
            if r.collidepoint(pygame.mouse.get_pos()):
                self._chip_tip(screen, r, [f"Hearth to {bind['name']} ({key})"])

        # the recall stone home (world/town), once there's a town to go home to
        from world.town import get_town
        if get_town().founded:
            if travel.town_steps_left > 0:
                tlabel, tcolor = f"Home (Y): {travel.town_steps_left} steps", (50, 50, 56)
            else:
                tlabel, tcolor = "Home (Y)", (110, 85, 40)
            self.town_button_rect = pygame.Rect(826, 630, 150, 28)
            self.renderer.draw_button(screen, self.town_button_rect, tlabel, color=tcolor)
        else:
            self.town_button_rect = None

        # Eat / Drink: how many are in the bags, lit when someone needs it.
        party = self._rest_party()
        for kind, label, key, x, attr in (("meal", "Eat", "F", 510, "eat_button_rect"),
                                          ("drink", "Drink", "Q", 668, "drink_button_rect")):
            count = sum(c.quantity for c in self._rest_stock(kind))
            wanted = any(self._rest_needs(m, kind) for m in party)
            busy = any(k == kind for m in party for k, _n, _l in m.consumable_regen_active())
            color = (50, 50, 56) if not count else (60, 120, 70) if busy else (30, 90, 110) if wanted else (40, 60, 70)
            rect = pygame.Rect(x, 630, 150, 28)
            setattr(self, attr, rect)
            self.renderer.draw_button(screen, rect, f"{label} ({key}): {count}", color=color)

    #: where the running food, drink and elixir buffs show: the badge strip, right of the encounter switch
    BUFF_CHIPS_X = 416
    BUFF_CHIP_W, WEEK_CHIP_W = 98, 108
    BUFF_SLOTS = (("food_buff", "Well fed"), ("drink_buff", "Refreshed"), ("guardian_buff", "Guardian"),
                  ("battle_buff", "Battle"), ("oil_buff", "Oil"), ("gadget_buff", "Gadget"))

    def _render_way_through(self, screen):
        """Standing on a way through (the round purple glow), say which key takes it. A friend of Kyle's walked over two of them and never knew that they were doors (30 Dec 2026)."""
        zm = self.zone_manager
        zone = zm.current_zone
        if zone is None or zone.get_interaction(zm.player_x, zm.player_y) not in ("portal", "boat"):
            return
        from world.mythic import door_refusal
        if door_refusal(zone.name, zm.player_x, zm.player_y):
            return
        text = "Press Space to go through"
        font = self.renderer._get_font(font_size=16)
        w = font.size(text)[0] + 28
        r = pygame.Rect((SCREEN_WIDTH - w) // 2, 592, w, 30)
        pygame.draw.rect(screen, (22, 28, 52), r, border_radius=8)
        pygame.draw.rect(screen, (190, 160, 90), r, 1, border_radius=8)
        self.renderer.draw_text(screen, text, (r.x + 14, r.y + 6), font_size=16, color=(240, 230, 200))

    def _render_buff_chips(self, screen):
        """The leader's running consumable buffs as small chips (icon, time left), food and drink first; hover one
        for what it gives and who else in the party has it (Kyle, 16 Nov 2026: "we need to have a way to see our
        food buff")."""
        from entities.consumable import bonus_text
        player = self.state_manager.player
        self.buff_chip_rects = []
        if player is None:
            return
        x = self.BUFF_CHIPS_X
        limit = 836                               # up to the Difficulty button
        from world import world_buff as WB
        week = self._render_week_chip(screen, x) if WB.on(self.state_manager.get_party()) else None
        x += self.WEEK_CHIP_W + 6 if week else 0
        helper = getattr(self.state_manager, "icon_ui_helper", None)
        mouse = pygame.mouse.get_pos()
        for slot, word in self.BUFF_SLOTS:
            buff = getattr(player, slot, None)
            if not buff:
                continue
            cons, left = buff
            if x + self.BUFF_CHIP_W > limit:
                break
            r = pygame.Rect(x, self.BADGE_Y, self.BUFF_CHIP_W, 38)
            pygame.draw.rect(screen, (30, 44, 34) if slot in ("food_buff", "drink_buff") else (34, 36, 50), r,
                             border_radius=8)
            pygame.draw.rect(screen, (120, 170, 110) if slot in ("food_buff", "drink_buff") else (120, 120, 170), r,
                             1, border_radius=8)
            if helper is not None:
                try:
                    surf = helper.get_item_icon_surface({"name": cons.name, "icon_id": getattr(cons, "icon_id", None)},
                                                        size=28)
                    if surf:
                        screen.blit(surf, (r.x + 5, r.y + 5))
                except Exception:                              # noqa: BLE001
                    pass
            secs = max(0, int(left or 0))
            when = f"{secs // 60}m" if secs >= 60 else f"{secs}s"
            self.renderer.draw_text(screen, word, (r.x + 36, r.y + 3), font_size=14, color=(220, 230, 210))
            self.renderer.draw_text(screen, when, (r.x + 36, r.y + 19), font_size=14, color=(170, 180, 170))
            self.buff_chip_rects.append((r, slot, cons, secs))
            x += self.BUFF_CHIP_W + 6
        if week and week.collidepoint(mouse):
            w, d = WB.now(), WB.days_left()
            self._chip_tip(screen, week, [w["name"], w["text"], f"{d} day{'s' if d != 1 else ''} left, and then {WB.after()['name'][0].lower() + WB.after()['name'][1:]}."])
        for r, slot, cons, secs in self.buff_chip_rects:
            if not r.collidepoint(mouse):
                continue
            party = self._rest_party()
            others = [m.name for m in party if m is not player and getattr(m, slot, None)]
            lines = [cons.name, bonus_text(getattr(cons, "stat_bonuses", None) or {}) or "",
                     f"{secs // 60}m {secs % 60:02d}s left"]
            if len(party) > 1:
                lines.append(f"Also on: {', '.join(others)}" if others else "Only on you")
            self._chip_tip(screen, r, [l for l in lines if l])

    def _chip_tip(self, screen, r, lines):
        """What a chip says when the mouse is on it, above it."""
        font = self.renderer._get_font(font_size=15)
        tw = max(font.size(l)[0] for l in lines) + 20
        tip = pygame.Rect(min(r.x, SCREEN_WIDTH - tw - 8), r.y - 22 * len(lines) - 14, tw, 22 * len(lines) + 10)
        pygame.draw.rect(screen, (20, 22, 30), tip, border_radius=6)
        pygame.draw.rect(screen, (150, 150, 170), tip, 1, border_radius=6)
        for i, l in enumerate(lines):
            self.renderer.draw_text(screen, l, (tip.x + 10, tip.y + 6 + 22 * i), font_size=15,
                                    color=(235, 225, 170) if i == 0 else (200, 205, 215))

    def _render_week_chip(self, screen, x):
        """This week's world buff (world/world_buff.py), always first in the row."""
        from pathlib import Path
        from world import world_buff as WB
        w = WB.now()
        r = pygame.Rect(x, self.BADGE_Y, self.WEEK_CHIP_W, 38)
        pygame.draw.rect(screen, (46, 38, 22), r, border_radius=8)
        pygame.draw.rect(screen, (196, 160, 84), r, 1, border_radius=8)
        art = self.__dict__.setdefault("_week_art", {})
        if w["id"] not in art:
            try:
                art[w["id"]] = pygame.transform.smoothscale(pygame.image.load(str(Path(__file__).resolve().parents[2] / "assets" / "icons" / (w["icon"] + ".png"))).convert_alpha(), (28, 28))
            except (pygame.error, OSError):
                art[w["id"]] = None
        if art[w["id"]] is not None:
            screen.blit(art[w["id"]], (r.x + 5, r.y + 5))
        self.renderer.draw_text(screen, w["word"], (r.x + 38, r.y + 3), font_size=14, color=(240, 220, 160))
        self.renderer.draw_text(screen, f"+{w['pct']}% exp", (r.x + 38, r.y + 19), font_size=13, color=(206, 188, 140))
        return r

    def _handle_tab_click(self, mouse_pos):
        """Dispatch a click against the right-edge tab column built in
        _render_tab_column(). "quest" has no rect (disabled/unbuilt), so
        it's simply absent from self.tab_rects and can never match here."""
        for action, rect in self.tab_rects.items():
            if not rect.collidepoint(mouse_pos):
                continue
            if action == "character":
                self.state_manager.states[GameState.CHARACTER_SHEET].set_subject(None)          # yours, whoever's was open last
                self.state_manager.transition_to(GameState.CHARACTER_SHEET)
            elif action == "inventory":
                self._open_inventory()
            elif action == "cast":
                for k in self.keys_pressed:
                    self.keys_pressed[k] = False
                cast_screen = self.state_manager.states.get(GameState.CAST)
                if cast_screen is not None:
                    cast_screen.set_subject(return_state=GameState.OVERWORLD)
                self.state_manager.transition_to(GameState.CAST)
            elif action == "map":
                self.state_manager.transition_to(GameState.MAP)
            elif action == "party":
                self.state_manager.transition_to(GameState.PARTY)
            elif action == "quest":
                self.state_manager.transition_to(GameState.QUEST_JOURNAL)
            elif action == "skills":
                self.state_manager.transition_to(GameState.SKILLS)
            elif action == "professions":
                self.state_manager.transition_to(GameState.PROFESSIONS)
            elif action == "soul":
                self._open_soul()
            elif action == "constellation":
                self._release_movement_keys()
                self.state_manager.states[GameState.CONSTELLATION].open()
                self.state_manager.transition_to(GameState.CONSTELLATION)
            elif action == "atlas":
                self.state_manager.transition_to(GameState.ATLAS)
            elif action == "collection":
                self._release_movement_keys()
                self.state_manager.transition_to(GameState.COLLECTION)
            elif action == "menu":
                self._open_menu()
            elif action == "teleport":
                self._release_movement_keys()
                self.teleport_menu_open = True
                self.teleport_scroll = 0
            elif action == "test_levels":
                self._open_testing()
            return

    def _open_menu(self):
        """The in-game menu over the world (ui/screens/menu_screen.open_in_game): Resume, Save, Load, Quit to Title."""
        self._release_movement_keys()
        menu = self.state_manager.states.get(GameState.MENU)
        if menu is not None and hasattr(menu, "open_in_game"):
            menu.open_in_game()
        self.state_manager.transition_to(GameState.MENU)

    def _render_tab_column(self, screen):
        """Right-edge vertical tab stack - see mockup Kyle provided. Menu
        sits alone above the stack (not part of the blue column in the
        mockup); everything else is one consistent labeled tab."""
        self.tab_rects = {}

        menu_rect = pygame.Rect(self.tab_column_x, self.tab_column_y, self.tab_w, 40)
        self.renderer.draw_button(screen, menu_rect, "Menu")
        self.tab_rects["menu"] = menu_rect

        entries = [
            ("character", "Character (C)"),
            ("inventory", "Inventory (B)"),
            ("cast", "Cast (N)"),
            ("map", "Map (M)"),
            ("party", "Party (P)"),
            ("quest", "Quest Journal (L)"),
            ("skills", "Skills (V)"),
            ("professions", "Professions (K)"),
            # Kyle, 14 Nov 2026: "need some way to easily find our soul to apply runes" - it was only
            # reachable from a party member's buttons on the Party screen.
            ("soul", "Soul (O)"),
            # the Collection (docs/collection_design.md). Kyle: "We should be able to see our stuff from
            # character. So anywhere."
            ("collection", "Collection (U)"),
            ("atlas", "Dungeon Atlas (J)"),
            ("constellation", "Constellation (X)"),
        ]

        y = menu_rect.bottom + 14
        from ui import theme as _theme
        tab_blue = _theme.STEEL
        for action, label in entries:
            rect = pygame.Rect(self.tab_column_x, y, self.tab_w, self.tab_h)
            # No "active" highlight needed any more - Cast (like Map,
            # Party, Inventory, and now Quest Journal) is a real
            # full-screen transition, not an overlay that can be open
            # while this tab column is still visible underneath it.
            self.renderer.draw_button(screen, rect, label, color=tab_blue)
            self.tab_rects[action] = rect
            y += self.tab_h + self.tab_gap

        # TEST BUTTON (Kyle): the Testing menu, which holds teleporting too (Kyle, 12 Dec 2026: "combine our
        # testing menu... we have testing and teleport"; the old Teleport button's town list is its Travel tab).
        # Flip DEBUG_LEVEL_BUTTON off before release.
        if DEBUG_LEVEL_BUTTON:
            y += self.tab_gap
            test_rect = pygame.Rect(self.tab_column_x, y, self.tab_w, self.tab_h)
            # the Testing menu (Kyle, 14 Nov 2026): travel, recruits, gold and levels,
            # professions, materials. +5 levels lives on in its Gold & Levels tab.
            # red while a testing switch (quests on accept, one-hit kills) is on, so one never gets left on
            from world import testing as _testing
            self.renderer.draw_button(screen, test_rect, "TEST (F10)",
                                      color=(150, 60, 60) if _testing.any_on() else (90, 60, 130))
            self.tab_rects["test_levels"] = test_rect
    
    def _open_soul(self):
        """The player's Soul, where runes are set (ui/screens/soul_screen.py)."""
        self._release_movement_keys()
        soul = self.state_manager.states.get(GameState.SOUL)
        if soul is not None:
            soul.start(self.state_manager.player, return_state=GameState.OVERWORLD)
            self.state_manager.transition_to(GameState.SOUL)

    def _open_testing(self):
        self._release_movement_keys()
        screen_ = self.state_manager.states.get(GameState.TESTING)
        if screen_ is not None:
            screen_.start(return_state=GameState.OVERWORLD)
            self.state_manager.transition_to(GameState.TESTING)

    def _debug_level_party(self, levels=5):
        """TEST ONLY: raise every party member (active + bench) by `levels`, capped at
        MAX_LEVEL, through the real Character.level_up() so stats, ability ranks, talent
        points and HP/mana all update exactly as a natural level-up would."""
        from config import MAX_LEVEL
        party = self.state_manager.get_party()
        members = list(party.members) + list(getattr(party, "bench", [])) if party else [self.state_manager.player]
        gained_total = 0
        for member in members:
            for _ in range(levels):
                if member.level >= MAX_LEVEL:
                    break
                member.level_up()
                gained_total += 1
            member.experience = 0
            # all_pets, not active_pet: Tinker and Necromancer now field
            # several at once (Character.extra_pets), and syncing only the
            # primary would leave every additional construct frozen at the
            # level it was summoned at.
            pets = getattr(member, "all_pets", None)
            if pets is None:
                pet = getattr(member, "active_pet", None)
                pets = [pet] if pet is not None else []
            for pet in pets:
                if pet is not None and hasattr(pet, "sync_to_owner_level"):
                    pet.sync_to_owner_level()
        player = self.state_manager.player
        if gained_total:
            self._notify(f"TEST: party +{levels} levels (you are now level {player.level}).", (200, 170, 255))
        else:
            self._notify(f"Everyone is already at the level cap ({MAX_LEVEL}).", (240, 200, 140))

    def _open_inventory(self):
        """
        Open the bag on the PLAYER. The inventory screen is shared with the
        party screen's "Gear" button, so the subject is reset explicitly -
        otherwise opening it from the overworld could still be pointed at
        whichever companion was geared last.
        """
        inventory = self.state_manager.states.get(GameState.INVENTORY)
        if inventory is not None and hasattr(inventory, "set_subject"):
            inventory.set_subject(None, return_state=GameState.OVERWORLD)
        self.state_manager.transition_to(GameState.INVENTORY)

    # ---- TRACKING, AND THE CAST BUTTON ------------------------------------------------------
    #: material_type -> (the trade that tracks it, marker colour). Same colours as the map.
    TRACKING = {"ore": ("mining", (235, 150, 60)), "herb": ("herbalism", (110, 220, 90)),
                "wood": ("woodcutting", (170, 120, 70)), "fish": ("fishing", (90, 190, 235))}
    #: An off-screen node is pointed at from this far away, in tiles.
    TRACK_RANGE = 28

    def tracked_nodes(self):
        """[(kind, colour, x, y)] for every unharvested node of a trade THE PLAYER HAS LEARNED.

        Kyle, 13 Nov: "We need fish tracking. Also for each tracking you ONLY learn it if you
        have the profession!!!" So this is the only gate there is: a miner tracks veins, a
        fisher tracks pools, and somebody with neither trade gets no markers at all. A fishing
        pool is tracked at the pool on the water, which is where it is drawn.
        """
        player = getattr(self.state_manager, "player", None)
        from world.party_trades import known as _party_knows
        known = _party_knows(player, getattr(self.state_manager, "get_party", lambda: None)()) if player is not None else set()
        gm = self.zone_manager.gathering_manager
        out = []
        for node in getattr(gm, "active_nodes", []) or []:
            if node.gathered:
                continue
            kind = (gm.materials.get(node.material_id) or {}).get("material_type")
            trade, colour = self.TRACKING.get(kind, (None, None))
            if trade is None or trade not in known:
                continue
            x, y = node.pool_tile if (kind == "fish" and node.pool_tile) else (node.x, node.y)
            out.append((kind, colour, x, y))
        return out

    def _render_tracking(self, screen):
        """A pulsing marker over each tracked node in view, and an arrow at the edge of the view
        toward the nearest one of each kind that is not."""
        nodes = self.tracked_nodes()
        if not nodes:
            return
        import math
        ts = self.tilemap_renderer.tile_size
        vr = self.viewport_rect
        pulse = 0.5 + 0.5 * math.sin(pygame.time.get_ticks() / 260.0)
        px, py = self.zone_manager.player_x, self.zone_manager.player_y
        nearest_off = {}
        for kind, colour, x, y in nodes:
            sx, sy = self.camera.world_to_screen(x, y, ts)
            cx, cy = sx + vr.x + ts // 2, sy + vr.y + ts // 2
            if vr.collidepoint(cx, cy):
                if kind == "fish":
                    r = int(ts * (1.25 + 0.2 * pulse))
                    pygame.draw.circle(screen, (10, 20, 30), (cx, cy), r + 1, 4)
                    pygame.draw.circle(screen, colour, (cx, cy), r, 2)
                top = cy - ts - int(4 * pulse) - (ts // 2 if kind == "fish" else ts)
                pts = [(cx, top - 6), (cx + 6, top), (cx, top + 6), (cx - 6, top)]
                pygame.draw.polygon(screen, (10, 10, 12), [(a + (2 if a > cx else -2 if a < cx else 0),
                                                            b + (2 if b > top else -2 if b < top else 0)) for a, b in pts])
                pygame.draw.polygon(screen, colour, pts)
            else:
                d = max(abs(x - px), abs(y - py))
                if d <= self.TRACK_RANGE and (kind not in nearest_off or d < nearest_off[kind][0]):
                    nearest_off[kind] = (d, colour, cx, cy)
        mx, my = vr.centerx, vr.centery
        for kind, (d, colour, cx, cy) in nearest_off.items():
            ang = math.atan2(cy - my, cx - mx)
            # walk out from the centre to just inside the frame
            k = min((vr.width / 2 - 18) / max(1e-6, abs(math.cos(ang))),
                    (vr.height / 2 - 18) / max(1e-6, abs(math.sin(ang))))
            ax, ay = mx + math.cos(ang) * k, my + math.sin(ang) * k
            tip = (ax + math.cos(ang) * 9, ay + math.sin(ang) * 9)
            left = (ax + math.cos(ang + 2.5) * 9, ay + math.sin(ang + 2.5) * 9)
            right = (ax + math.cos(ang - 2.5) * 9, ay + math.sin(ang - 2.5) * 9)
            pygame.draw.polygon(screen, (10, 10, 12), [tip, left, right], 0)
            pygame.draw.polygon(screen, colour, [tip, left, right], 0)
            pygame.draw.polygon(screen, (10, 10, 12), [tip, left, right], 2)

    # ---- THE CAST ------------------------------------------------------------------------------
    #: Seconds from throwing the line to the fish coming out.
    CAST_SECONDS = 1.8

    def _start_cast(self, node):
        """Throw a line at a pool. The fish arrives when the animation ends (_update_cast)."""
        if getattr(self, "_cast", None):
            return
        gm = self.zone_manager.gathering_manager
        from world.party_trades import gathering
        player = gathering(self.state_manager.player, self.state_manager.get_party(), "fishing", gm.skill_needed(node.material_id), lambda m: gm.teaches(node.material_id, m))
        if not player.knows_profession("fishing"):
            self._gather_node(node)          # says "you need to learn Fishing first"
            return
        need = self.zone_manager.gathering_manager.skill_needed(node.material_id)
        if player.profession_skills.get("fishing", 0) < need:
            self._notify(f"Requires Fishing ({need}) to fish here. Your skill is "
                         f"{player.profession_skills.get('fishing', 0)}.", (220, 120, 100))
            return
        zm = self.zone_manager
        self._cast = {"node": node, "t": 0.0, "at": (zm.player_x, zm.player_y)}

    def _update_cast(self, dt):
        cast = getattr(self, "_cast", None)
        if not cast:
            return
        zm = self.zone_manager
        if (zm.player_x, zm.player_y) != cast["at"] or cast["node"].gathered:
            self._cast = None                # walked off: the line comes in with nothing on it
            return
        cast["t"] += dt
        if cast["t"] < self.CAST_SECONDS:
            return
        node = cast["node"]
        self._cast = None
        self._gather_node(node)
        if self.recruit_message and "athered " in self.recruit_message[:40]:
            self.recruit_message += (" The pool is fished out." if node.gathered
                                     else " Something is still moving in the pool.")

    def _render_cast(self, screen):
        """The line, the bobber and the splash. Thrown in an arc over the first fifth of the cast,
        bobbing on the pool in the middle, pulled under with a ring of splash at the end."""
        cast = getattr(self, "_cast", None)
        if not cast or not cast["node"].pool_tile:
            return
        import math
        ts = self.tilemap_renderer.tile_size
        vr = self.viewport_rect
        f = min(1.0, cast["t"] / self.CAST_SECONDS)
        sx, sy = self.camera.world_to_screen(cast["at"][0], cast["at"][1], ts)
        hand = (sx + vr.x + ts // 2, sy + vr.y - ts // 3)
        wx, wy = self.camera.world_to_screen(cast["node"].pool_tile[0], cast["node"].pool_tile[1], ts)
        pool = (wx + vr.x + ts // 2, wy + vr.y + ts // 2)
        # the rod: a short pole from the hand toward the pool, tipped up
        ang = math.atan2(pool[1] - hand[1], pool[0] - hand[0])
        tip = (hand[0] + math.cos(ang) * ts * 0.9, hand[1] + math.sin(ang) * ts * 0.9 - ts * 0.6)
        pygame.draw.line(screen, (30, 20, 12), hand, tip, 5)
        pygame.draw.line(screen, (150, 105, 60), hand, tip, 3)
        throw = min(1.0, f / 0.2)
        bx = tip[0] + (pool[0] - tip[0]) * throw
        by = tip[1] + (pool[1] - tip[1]) * throw - math.sin(throw * math.pi) * ts * 1.4
        bite = max(0.0, (f - 0.82) / 0.18)
        if throw >= 1.0:
            by += math.sin(cast["t"] * 7.0) * 2.0 + bite * 7.0
        # the line sags between the rod tip and the bobber
        mid = ((tip[0] + bx) / 2, (tip[1] + by) / 2 + ts * 0.35 * throw)
        pts = [((1 - u) ** 2 * tip[0] + 2 * (1 - u) * u * mid[0] + u * u * bx,
                (1 - u) ** 2 * tip[1] + 2 * (1 - u) * u * mid[1] + u * u * by) for u in (i / 12 for i in range(13))]
        pygame.draw.lines(screen, (235, 235, 225), False, pts, 1)
        if throw >= 1.0:
            ring = int(6 + 5 * (0.5 + 0.5 * math.sin(cast["t"] * 5.0)))
            pygame.draw.ellipse(screen, (220, 240, 250), (bx - ring, by + 2 - ring // 3, ring * 2, ring * 2 // 3), 1)
        if bite > 0:
            for k in range(3):
                r = int(ts * (0.25 + 0.5 * bite) + k * 5)
                pygame.draw.ellipse(screen, (235, 248, 255), (pool[0] - r, pool[1] - r // 2, r * 2, r), 2)
            for k in range(6):
                a = k * math.pi / 3
                pygame.draw.circle(screen, (235, 248, 255),
                                   (int(pool[0] + math.cos(a) * ts * 0.5 * bite),
                                    int(pool[1] - abs(math.sin(a)) * ts * 0.7 * bite - 4)), 2)
        else:
            pygame.draw.circle(screen, (20, 20, 24), (int(bx), int(by)), 5)
            pygame.draw.circle(screen, (225, 60, 50), (int(bx), int(by)), 4)
            pygame.draw.circle(screen, (245, 245, 240), (int(bx), int(by) - 2), 2)

    def _render_cast_button(self, screen):
        """"Cast line (Space)" at the foot of the view whenever a pool is in reach. Click it or
        press Space. Shown to everyone: without Fishing it tells you to find a trainer."""
        self.cast_button_rect = None
        node = self.zone_manager.gathering_manager.fishing_node_near(
            self.zone_manager.player_x, self.zone_manager.player_y)
        if node is None or getattr(self, "_cast", None):
            return
        vr = self.viewport_rect
        rect = pygame.Rect(0, 0, 210, 34)
        rect.midbottom = (vr.centerx, vr.bottom - 14)
        pygame.draw.rect(screen, (18, 34, 48), rect, border_radius=6)
        pygame.draw.rect(screen, (90, 190, 235), rect, 2, border_radius=6)
        self.renderer.draw_text(screen, "Cast line (Space)", (rect.centerx, rect.y + 7), color=(220, 240, 250), center=True)
        self.cast_button_rect = rect

    def _notify(self, text, color=(120, 240, 140), duration=3.0):
        """Show a message over the map for as long as it takes to read, and never less than `duration`. One that you haven't had time to read isn't pushed off by the next: that waits its turn.
        Kyle, 27 Dec 2026: "it appears quickly and vanishes quickly. i read fast and i missed half of what was said"."""
        text = str(text or "")
        if not text:
            return
        waiting = self.__dict__.setdefault("_notices", [])
        if text == self.recruit_message or any(w[0] == text for w in waiting):
            return
        if self.recruit_message and len(self.recruit_message) > 45 and self.recruit_message_timer > 0.5:
            waiting.append((text, color, duration))
            del waiting[:-4]
            if len(waiting) > 1:                            # a short word ("Gathered 2 Icecap") doesn't hold up a queue
                waiting[:] = [w for w in waiting if len(w[0]) > 45] or waiting[-1:]
            return
        self._show_notice(text, color, duration)

    def _show_notice(self, text, color, duration):
        self.recruit_message = text
        self.recruit_message_color = color
        self.recruit_message_timer = max(duration, notice_time(text))

    def _next_notice(self):
        """The one on show has been read, or clicked away."""
        self.recruit_message, self.recruit_message_timer = None, 0.0
        waiting = self.__dict__.get("_notices")
        if waiting:
            self._show_notice(*waiting.pop(0))

    def _gather_node(self, node):
        """Gather a node the player is standing on: consume it, award the
        material to the player character, roll a real WoW-style skill-up
        (orange/yellow/green/grey against the material's skill_range,
        capped at the material's tier cap), and toast a confirmation.
        Materials go on the PLAYER specifically (not a party-shared pool)
        - matches how consumables/inventory are already per-character
        rather than shared like currency (see Character.add_consumable's
        Phase 6 comment above)."""
        # Check profession before consuming the node - if the player hasn't
        # learned this gathering profession, block the gather entirely and
        # leave the node on the ground so they can come back after training.
        gathering_manager = self.zone_manager.gathering_manager
        mat_def = gathering_manager.get_material_def(node.material_id)
        if mat_def is not None:
            prof = mat_def.get("profession", "")
            from world.party_trades import gathering
            player = gathering(self.state_manager.player, self.state_manager.get_party(), prof, gathering_manager.skill_needed(node.material_id), lambda m: gathering_manager.teaches(node.material_id, m))
            if prof and not player.knows_profession(prof):
                label = _trade_label(prof)
                self._notify(f"You need to learn {label} first. A trainer can teach you.", (220, 160, 80))
                return
            # GATHERING TIERS (Kyle, 11 Dec 2026): a node asks for its material's skill, like WoW's red nodes
            need = gathering_manager.skill_needed(node.material_id)
            have = player.profession_skills.get(prof, 0)
            if prof and have < need:
                self._notify(f"Requires {_trade_label(prof)} ({need}). Your skill is {have}.", (220, 120, 100))
                return

        material_id = self.zone_manager.gather_node(node)
        if material_id is None:
            return

        material = gathering_manager.make_material_instance(material_id)
        if material is None:
            return

        # you, or whoever's with you who can (world/party_trades.py)
        from world.party_trades import gathering, name as _who
        player = gathering(self.state_manager.player, self.state_manager.get_party(), material.profession, gathering_manager.skill_needed(material_id), lambda m: gathering_manager.teaches(material_id, m))
        by = _who(player, self.state_manager.player)
        got, theirs = (f"{by} gathered", f"{by}'s ") if by else ("Gathered", "")
        added = player.add_material(material)
        if not added:
            self._notify(f"Your bags are full, so you couldn't gather {material.name}.", (240, 140, 140))
            return

        from world.gathering_manager import TIER_SKILL_CAPS
        current_skill = player.profession_skills.get(material.profession, 0)
        skilled_up = gathering_manager.roll_skill_up(material_id, current_skill)
        label = _trade_label(material.profession)
        if skilled_up and current_skill >= player.profession_cap(material.profession):
            self._notify(f"{got} {material.name}. {theirs}{label} is at its cap, so see {'a' if by else 'your'} trainer to go further.", (220, 190, 120))
        elif skilled_up:
            cap = TIER_SKILL_CAPS.get(material.tier)
            if ((getattr(material, "skill_range", None) or [0])[0] or 0) > 300:
                cap = None          # a level-60 node: the trade's own cap (Master, 325) is the limit
            player.gain_profession_skill(material.profession, 1, cap=cap)
            self._notify(f"{got} {material.name}. ({theirs}{_trade_label(material.profession)} skill up!)", (140, 220, 160))
        else:
            self._notify(f"{got} {material.name}.", (140, 220, 160))

        # A vein sometimes has a crystal in it. Kyle, 2026-10-31: "Crystals can be
        # found in ore veins." roll_vein_crystal returns None for everything that
        # is not ore, so this needs no ore-only guard of its own. The crystal is a
        # bonus on top of the ore, grants no extra skill-up, and is skipped
        # silently if the bag is full - the ore was already collected and the
        # player has been told about it.
        crystal_id = gathering_manager.roll_vein_crystal(material_id)
        if crystal_id:
            crystal = gathering_manager.make_material_instance(crystal_id)
            if crystal is not None and player.add_material(crystal):
                self._notify(f"The vein also held {crystal.name}.", (170, 200, 240))

        # ...and, more rarely, a gemstone (world/gathering_manager.roll_vein_gem). Same rules
        # as the crystal: a bonus, no skill-up, skipped quietly if the bags are full.
        gem_id = gathering_manager.roll_vein_gem(material_id)
        if gem_id:
            gem = gathering_manager.make_material_instance(gem_id)
            if gem is not None and player.add_material(gem):
                self._notify(f"You prise a {gem.name} out of the vein!", (230, 200, 120))

        # The strange finds (world/harvest_finds.py): a quest starter now and then, and for fishing the junk, the
        # salvage, the mounts and the titles. Each line is already in the bag when it's told.
        try:
            from world.harvest_finds import on_gather
            for line in on_gather(player, material.profession, material_id, node=node):
                self._notify(line, (230, 200, 120))
        except Exception as exc:
            print(f"WARNING: harvest finds failed: {exc}")

        # Award a small amount of character XP for gathering.
        # Calibration: ~1% of the XP needed to level at the material's
        # effective level (half the skill cap of this material tier, mapped
        # linearly to level 1-60 against a 300-skill max cap).
        try:
            from config import get_exp_needed_for_level
            mat_skill_range = material.skill_range
            if mat_skill_range:
                skill_mid = (mat_skill_range[0] + mat_skill_range[-1]) / 2
            else:
                skill_mid = current_skill
            eff_level = max(1, int(skill_mid * 60 / 300) + 1)
            xp = max(3, int(get_exp_needed_for_level(eff_level) * 0.01))
            from world.challenges import craft_xp
            player.gain_experience(craft_xp(player, xp))
        except Exception:
            pass

    def _take_storied(self, sid):
        """Something that's been lying here with a story of its own: the scene, what it is, and whether you'll have it."""
        from ui.loot_window import LootWindow
        from world import storied

        def take(_item):
            item, words = storied.pick_up(self.state_manager.player, sid)
            return item is not None, words
        self.loot_window = LootWindow(self.renderer, self.state_manager, "You've found something", storied.everything()[sid]["scene"],
                                      [storied.make(sid, 1)], take, leave=True, sparkle=True)

    def _open_chest(self, chest_pos):
        """Open the chest here: it's rolled once (or it's empty, a real outcome, see chest_manager.py), and what's in it is laid out in the loot window to take
        (Kyle, 24 Dec 2026: "Should also do that with treasure chests"). A heroic chest can hold crafting materials, which go to the materials bag."""
        player = self.state_manager.player
        cm = self.zone_manager.chest_manager
        cm.last_bonus = None
        item = self.zone_manager.open_chest(chest_pos, player.level)
        bonus = getattr(cm, "last_bonus", None)          # a hidden cache's own pattern (world/recipe_finds.py)
        cm.last_bonus = None
        found = [i for i in (item, bonus) if i is not None]
        if not found:
            self._notify("The chest is empty.", (170, 170, 170))
            return

        def take(thing):
            if getattr(thing, "material_id", None):
                player.add_material(thing)
                return True, ""
            if player.add_to_inventory(thing):
                return True, ""
            return False, "Your bags are full."
        from ui.loot_window import LootWindow
        self.loot_window = LootWindow(self.renderer, self.state_manager, "A treasure chest", "The lid comes up with a creak, and here's what's inside.",
                                      found, take, leave=False)

    def update(self, dt):
        """Update state."""
        try:
            from world.unmapped.run import pop_notice
            said = pop_notice()
            if said:
                self._notify(said, color=(210, 190, 255), duration=6.0)
        except Exception:                   # noqa: BLE001
            pass
        try:                                # whether Asher's with you (world/asher.py)
            from world import asher as _asher
            if self.zone_manager.current_zone is not None:
                _asher.sync(self.state_manager.get_party(), self.zone_manager.current_zone.name, say=lambda t: self._notify(t, color=(150, 190, 240), duration=6.0))
        except Exception as exc:            # noqa: BLE001
            print(f"[asher] {exc}")
        try:                                # a speed run's time (world/speedruns.py)
            from world.speedruns import pop_notice as _speed_notice
            said = _speed_notice()
            if said:
                self._notify(said, color=(255, 214, 120), duration=7.0)
        except Exception:                   # noqa: BLE001
            pass
        if getattr(self, "unmapped_panel", None):
            return
        if getattr(self, "loot_window", None):
            for k in self.keys_pressed:             # the world waits, and a key held when it opened doesn't keep walking you
                self.keys_pressed[k] = False
            return
        if getattr(self, "build_mode", None):
            self.build_mode.update(dt)
            return
        if getattr(self, "town_game", None):
            self.town_game.update(dt)
            return
        if self.__dict__.get("_coop_inspect") is not None or \
                getattr(getattr(self.__dict__.get("_coop_chat_box"), "card", None), "view", None) is not None:
            # A friend's sheet or linked profession is open (ui/coop_view.py): the world waits, as it does while
            # your own screens are open, and a key held when it opened doesn't keep walking you.
            for k in self.keys_pressed:
                self.keys_pressed[k] = False
            return
        self._tick_town_games(dt)
        self._tick_town_visit()
        self._tick_achievements(dt)
        # Banter ticks out here because it is ambience that lives in the overworld - it has no input,
        # pauses nothing, and fades on its own.
        # Eating and drinking tick out here, where resting happens.
        party = self.state_manager.get_party()
        for member in ([self.state_manager.player] + list(getattr(party, "members", []))):
            if member is not None and hasattr(member, "tick_consumable_regen"):
                member.tick_consumable_regen(dt)

        from world.banter_manager import get_banter_manager
        get_banter_manager().update(dt)
        # SETTLERS TALK TO EACH OTHER in your town (world/town/scenes.py): a beat now and then where they gather
        try:
            from world.town import scenes as _scenes
            from world.town.town_map import TOWN_ZONE as _TZ
            _z = self.zone_manager.current_zone
            from world.town.state import visiting as _visiting
            _scenes.tick(dt, _visiting() is None and _z is not None
                         and (_z.name == _TZ or getattr(_z, "is_town_interior", False)))
        except Exception:      # noqa: BLE001
            pass
        # ZoneManager does not own the party, so hand it the live one - arrivals fire from inside the
        # transition and need it there before the player walks through a door.
        self.zone_manager.set_banter_party(self.state_manager.get_party())
        # RECRUITS DRINK FOR THEMSELVES under 40% mana, from the bags, and now and then say so (world/recruit_upkeep.py)
        try:
            from world.recruit_upkeep import get_upkeep
            for who, text in get_upkeep().tick(dt, self.state_manager.player, party, self._rest_stock):
                get_banter_manager().say(getattr(who, "recruit_id", None), who.name, text)
            pool = getattr(self.state_manager.player, "consumables", None)
            if pool and any(c.consumable_type == "drink" and c.quantity <= 0 for c in pool):
                pool[:] = [c for c in pool if not (c.consumable_type == "drink" and c.quantity <= 0)]
        except Exception:                                   # noqa: BLE001 - ambience never stops the game
            pass

        if self.recruit_message_timer > 0:
            _on = getattr(self, "_notice_rect", None)
            if not (self.recruit_message and _on and _on.collidepoint(pygame.mouse.get_pos())):      # it waits while the mouse is on it
                self.recruit_message_timer -= dt
            if self.recruit_message_timer <= 0:
                self._next_notice()
        self._update_cast(dt)

        # Buffs (Fortitude, Battle Shout, Mark of the Wild, ...) run on a
        # real-time 30-minute clock, so they have to keep ticking down out
        # here in the overworld too - not just while a fight is happening.
        # Real out-of-combat HP/Mana regen (tick_out_of_combat_regen) rides
        # the same per-frame loop, applied to the whole party - Spirit-based
        # regen isn't just a player perk, every party member benefits while
        # out of combat, same as buffs already do.
        self.seconds_since_last_move += dt
        from world.signatures import NEWS as _thought_up
        while _thought_up:
            self._notify(_thought_up.pop(0), (240, 214, 140), duration=6.0)
        from combat.status_effects import StatusEffectMixin
        is_standing_still = self.seconds_since_last_move >= StatusEffectMixin.STANDING_STILL_THRESHOLD
        party = self.state_manager.get_party()
        if party:
            # one lure burning anywhere in the party covers everyone; the strongest counts
            self.zone_manager.beast_lure_pct = max(
                [getattr(m, "beast_lure_pct", 0) for m in party.members
                 if getattr(m, "beast_lure_seconds", 0) > 0] or [0])
            for member in party.members:
                if member.consumable_cooldown > 0:
                    # counted in turns; outside a fight a turn is the same few seconds an ability's is
                    from combat.abilities import Ability as _Ab
                    member.consumable_cooldown = max(0.0, member.consumable_cooldown
                                                     - dt / _Ab.OVERWORLD_SECONDS_PER_TURN)
                member.update_buff_timers(dt)
                if hasattr(member, "tick_seconds"):
                    member.tick_seconds(dt)
                    member.tick_hots_seconds(dt)
                # Ability cooldowns drain out here too, which is what makes
                # it safe for an out-of-combat cast to SET one - see
                # Ability.tick_cooldown_seconds. Without this, cooldowns only
                # ever moved at the end of a combat turn.
                book = getattr(member, "ability_book", None)
                if book is not None and hasattr(book, "tick_all_cooldowns_seconds"):
                    book.tick_all_cooldowns_seconds(dt)
                if hasattr(member, "tick_out_of_combat_regen") and not self._unmapped_cursed("long_walk"):
                    member.tick_out_of_combat_regen(dt, is_moving=not is_standing_still)

        player = self.state_manager.player
        zone = self.zone_manager.current_zone
        player_pos = self.zone_manager.get_player_pos()
        
        # Continuous movement (WSAD with cooldown between tiles). No longer
        # needs a "cast panel expanded" guard here - Cast is a real
        # full-screen transition now (see cast_screen.py), so this update()
        # simply doesn't run at all while it's open, the same way it
        # doesn't run while Inventory/Party/Map are open.
        self.movement_cooldown -= dt
        self._slide_elapsed = getattr(self, "_slide_elapsed", 0.0) + dt
        if self.movement_cooldown <= 0:
            moved = False
            _step_from = self.zone_manager.get_player_pos()
            if self.keys_pressed['W']:
                if self.zone_manager.move_player(0, -1):
                    moved = True
                elif self._try_enter_building():
                    return
            elif self.keys_pressed['S']:
                if self._try_leave_building():
                    return
                if self.zone_manager.move_player(0, 1):
                    moved = True
            elif self.keys_pressed['A']:
                if self.zone_manager.move_player(-1, 0):
                    moved = True
            elif self.keys_pressed['D']:
                if self.zone_manager.move_player(1, 0):
                    moved = True
            
            if moved and self._take_stairs():
                return
            if moved:
                from world.travel_manager import get_travel_manager
                self.movement_cooldown = 0.1 / get_travel_manager().speed_mult()  # 100ms/tile on foot, faster mounted
                # The step is drawn as a slide over the same time the next step waits, so a held
                # key reads as walking rather than hopping.
                self._slide_from = _step_from
                self._slide_elapsed = 0.0
                self._slide_dur = self.movement_cooldown
                from world.quest_manager import get_quest_manager as _qm
                _said = _qm().__dict__.pop("step_lines", None)
                if _said:                          # something a quest had you do at a spot (ObjectiveType.STEPS)
                    self._notify(_said[-1], (240, 214, 150), duration=6.0)
                found = getattr(self.zone_manager, "last_secret_found", None)
                if found:
                    self.zone_manager.last_secret_found = None
                    self._notify(found, (230, 200, 120))
                # a cutscene's trigger (world/cutscenes.py): hand the screen over to it
                if self._play_pending_cutscene():
                    return
                self.seconds_since_last_move = 0.0

                # Out-of-combat resource regen/decay, once per tile actually
                # stepped (not time-based) - Energy/Rage only now (see
                # restore_resources_out_of_combat_step's docstring - Mana
                # moved to the real per-second tick_out_of_combat_regen
                # above, which also runs while standing still).
                if hasattr(player, "restore_resources_out_of_combat_step"):
                    player.restore_resources_out_of_combat_step()
                
                # Encounter trigger. Real dungeons/mini-dungeons use FIXED
                # spawn points throughout (you see the mob, you fight the
                # mob, it never comes back). Cave-like pockets (Skull Rock,
                # Dustwind Cave, ...) instead roll random trash per-tile
                # like the open world, but still have exactly one fixed
                # boss chamber - so the boss check always runs first in a
                # cave, and only cave-like ones fall through to the random
                # roll when no boss spawn is standing on this tile.
                # A SCRIPTED QUEST FIGHT (world/quest_fights.py) comes first and is the only fight a town can ever
                # start: a fixed spot, armed while a quest waits on it, its waves back to back.
                from world.quest_fights import runner as _fights
                _px, _py = self.zone_manager.get_player_pos()
                _fid = _fights().check(zone.name, _px, _py) if not self.zone_manager.is_in_cave() else None
                if _fid is None:
                    self._hunt_left = None
                else:
                    from world.raid_tiers import hunt_of as _hunt
                    if _hunt(_fid):                  # a leviathan, or one of the Unwound Hours' seven: which difficulty first
                        if self._hunt_left != _fid:
                            self.raid_door = ("hunt", _fid)
                            return
                        _fid = None
                if _fid:
                    foes = _fights().start(_fid, self.zone_manager.creature_manager, self.state_manager.get_party())
                    if foes:
                        if _fights().line():
                            self._notify(_fights().line(), (240, 190, 120), duration=5.0)
                        self.state_manager.current_enemy = foes[0]
                        self.state_manager.current_enemies = foes
                        self.state_manager.transition_to(GameState.COMBAT)
                        return
                    _fights().lost()
                if self.encounters_enabled:
                    party = self.state_manager.get_party()
                    party_size = len(party.members) if party else 1
                    enemies = []
                    if self.zone_manager.is_in_cave() and self._coop_run_pull(zone.name):
                        return              # the leader's game runs this pull (coop/dungeon.py)
                    if self.zone_manager.is_in_cave():
                        # Fixed cave spawns: the mobs you see are the mobs you
                        # fight - a lone boss/rare, or a PACK of 3-4 that pulls
                        # together (dungeon trash). This also catches the one
                        # pinned boss chamber in a random-roll cave.
                        spawn = self.zone_manager.check_fixed_spawn_group()
                        if spawn:
                            enemies = spawn
                        elif (not self.zone_manager.has_fixed_spawns()
                              and random.random() < self.zone_manager.encounter_chance()):
                            enemies = self.zone_manager.trigger_encounter_group(
                                player.level, party_size=party_size)
                    elif random.random() < self.zone_manager.encounter_chance():  # 2% open zone, 5% subzone
                        enemies = self.zone_manager.trigger_encounter_group(
                            player.level, party_size=party_size)
                    if enemies:
                        self.state_manager.current_enemy = enemies[0]
                        self.state_manager.current_enemies = enemies
                        self.state_manager.transition_to(GameState.COMBAT)
        
        # THE ONES THAT WALK (world/roaming.py): a giant on this map takes its step, and may have caught you
        if self._tick_roamers(dt, zone):
            return

        # Update camera to follow player (where the player is drawn, so a slide carries the view)
        dx, dy = self._slide_pos()
        self.camera.update(dx, dy, zone.width, zone.height, self.tilemap_renderer.tile_size)
        from world.roaming import get_roaming
        sx, sy = get_roaming().shake()              # its steps, felt through the ground
        self.camera.camera_x += sx
        self.camera.camera_y += sy

    @staticmethod
    def _roamers_here(zone):
        from world.roaming import get_roaming
        g = get_roaming()
        return g.here if g.zone == zone.name else ()

    def _tick_roamers(self, dt, zone):
        """Move whatever walks this map. True when it's caught you and the fight's begun."""
        from world.roaming import data, get_roaming
        try:
            in_cave = self.zone_manager.is_in_cave()
            busy = bool(self.talk or self.arg_modal or self.teleport_menu_open or self.heroic_door or self.raid_door or self.waystone_menu
                        or self.biome_picker or self.rest_picker or self.mount_picker or self.difficulty_open)
            if busy:
                return False                        # a window's open: the world waits
            hit = get_roaming().tick(dt, None if in_cave else zone, self.zone_manager.creature_manager,
                                     self.zone_manager.get_player_pos(), awake=self.encounters_enabled)
        except Exception as exc:                    # noqa: BLE001 - a giant never stops the game
            print(f"roamers: {exc}")
            return False
        if not hit:
            return False
        what, who = hit
        if what in ("near", "seen", "lost"):
            line = data()[who.name].get(what)
            if line:
                line = line.replace("{way}", who.way_from(self.zone_manager.get_player_pos()))
                if what != "near":
                    from world.banter_manager import get_banter_manager
                    get_banter_manager().fire(f"giant_{what}", self.state_manager.get_party(), zone=zone.name)
                self._notify(line, (255, 170, 110) if what == "seen" else (190, 200, 190), duration=4.0)
            return False
        foe = get_roaming().fight(who, self.zone_manager.creature_manager)
        if foe is None:
            return False
        self._release_movement_keys()
        self.state_manager.current_enemy = foe
        self.state_manager.current_enemies = [foe]
        self.state_manager.transition_to(GameState.COMBAT)
        return True

    def _slide_pos(self):
        """Where the player is DRAWN: part way from the last tile to this one while a step slides
        (motion step 1, claude/walk_cycle_prompts.md). Anything but a one-tile step - a portal, a
        hearth, a zone change, a teleport - snaps."""
        px, py = self.zone_manager.get_player_pos()
        src = getattr(self, "_slide_from", None)
        dur = getattr(self, "_slide_dur", 0.0)
        if not src or dur <= 0 or abs(src[0] - px) + abs(src[1] - py) != 1:
            return float(px), float(py)
        t = min(1.0, getattr(self, "_slide_elapsed", 0.0) / dur)
        return src[0] + (px - src[0]) * t, src[1] + (py - src[1]) * t
    
    # ------------------------------------------------------------------ the interactive party
    def _talk_ids(self):
        from world.bond_manager import get_bond_manager
        try:
            return [m.recruit_id for m in get_bond_manager()._members(self.state_manager.get_party())]
        except Exception:
            return []

    def _render_talk_faces(self, screen, x, y):
        """Recruits with something to say, as faces with a speech mark. Never inside a dungeon run."""
        from world.conversations import get_conversations
        from ui.recruit_portrait import get_recruit_face
        from world.zone_classification import is_dungeon_any
        self.talk_rects = []
        zone = getattr(getattr(self.zone_manager, "current_zone", None), "name", None)
        if zone and is_dungeon_any(zone):
            return
        cv = get_conversations()
        waiting = [rid for rid in self._talk_ids() if cv.waiting(rid)]
        if not waiting:
            return
        self.renderer.draw_text(screen, "Wants a word with you", (x, y), font_size=14, color=(214, 186, 110))
        y += 22
        mouse = pygame.mouse.get_pos()
        for i, rid in enumerate(waiting[:4]):
            r = pygame.Rect(x + i * 58, y, 50, 50)
            face = get_recruit_face(rid, 46)
            pygame.draw.rect(screen, (30, 28, 34), r, border_radius=6)
            if face is not None:
                screen.blit(face, (r.x + 2, r.y + 2))
            pygame.draw.rect(screen, (226, 190, 100) if r.collidepoint(mouse) else (150, 125, 70), r, 2,
                             border_radius=6)
            bubble = pygame.Rect(r.right - 18, r.y - 8, 22, 16)
            pygame.draw.ellipse(screen, (245, 236, 210), bubble)
            pygame.draw.polygon(screen, (245, 236, 210), [(bubble.x + 6, bubble.bottom - 3),
                                                          (bubble.x + 3, bubble.bottom + 4), (bubble.x + 11, bubble.bottom - 2)])
            for k in range(3):
                pygame.draw.circle(screen, (60, 50, 40), (bubble.x + 6 + k * 5, bubble.centery), 1)
            self.talk_rects.append((r, rid))

    def _render_quest_tracker(self, screen, area):
        """What you're in the middle of, in the room under the party (ui/quest_tracker.py)."""
        from ui.quest_tracker import QuestTracker
        from world.quest_manager import get_quest_manager
        if getattr(self, "quest_tracker", None) is None:
            self.quest_tracker = QuestTracker(self.renderer)
        zone = getattr(getattr(self.zone_manager, "current_zone", None), "name", None)
        self.quest_tracker.draw(screen, get_quest_manager(), self.state_manager.player, zone, area, self.state_manager.states[GameState.QUEST_JOURNAL])

    def _tracker_click(self, pos):
        tracker = getattr(self, "quest_tracker", None)
        what = tracker.click(pos) if tracker is not None else False
        if what is False:
            return False
        if what is None:
            from world.quest_manager import get_quest_manager
            qm = get_quest_manager()
            qm.tracker_folded = not getattr(qm, "tracker_folded", False)
            return True
        self._release_movement_keys()
        self.state_manager.transition_to(GameState.QUEST_JOURNAL)
        if what:
            journal, quest = self.state_manager.states[GameState.QUEST_JOURNAL], None
            from world.quest_manager import get_quest_manager
            quest = get_quest_manager().quests.get(what)
            journal._turn_to("dailies" if getattr(quest, "callboard", None) else "active")
            journal._pick("quest", what)
        return True

    def _render_pin(self, screen, zone):
        from ui.quest_tracker import draw_pin
        from world.quest_manager import get_quest_manager
        draw_pin(screen, self.renderer, get_quest_manager(), getattr(zone, "name", None), self.zone_manager.player_x, self.zone_manager.player_y,
                 self.camera, self.tilemap_renderer.tile_size, self.viewport_rect)

    def _open_talk(self, rid):
        from world.conversations import get_conversations
        conv = get_conversations().open(rid)
        if conv:
            self._release_movement_keys()
            self.talk = {"conv": conv, "reply": None}

    def _open_argument(self):
        from world.banter_manager import get_banter_manager
        from world.conversations import get_conversations
        banter = get_banter_manager()
        beat = banter.current
        ask = getattr(beat, "ask", None) if beat else None
        if not ask:
            return
        beat.ask_taken = True
        opts = get_conversations().ask_options(ask)
        if opts:
            self._release_movement_keys()
            # the window repeats what the asker actually said to the player, their own words
            said = next((t for rid, _n, t in reversed(beat.lines) if rid == ask.get("asker")), "")
            self.arg_modal = {"ask": ask, "options": opts, "reply": None, "line": said.strip('"')}

    def _close_party_talk(self):
        from world.conversations import get_conversations
        if self.arg_modal and self.arg_modal.get("reply") is None:
            get_conversations().wallflower(self.arg_modal["ask"])
        if self.talk is not None and self.talk.get("reply") is None:
            get_conversations().not_now(self.talk["conv"]["rid"])
        self.talk = None
        self.arg_modal = None

    def _party_talk_click(self, pos):
        from world.conversations import get_conversations
        cv = get_conversations()
        for rect, choice in self.arg_rects if self.arg_modal else self.talk_rects_window:
            if not rect.collidepoint(pos):
                continue
            if choice == "close":
                if self.talk is not None and self.talk.get("reply") is None:
                    cv.not_now(self.talk["conv"]["rid"])     # set aside, so it doesn't reopen on the same line
                self.talk, self.arg_modal = None, None
                return
            if self.talk is not None:
                rid = self.talk["conv"]["rid"]
                self.talk["reply"] = cv.choose(rid, choice) or "..."
            elif self.arg_modal is not None:
                lines = cv.resolve(self.arg_modal["ask"], choice)
                # they've said it here; don't show the same reaction again in the banter panel
                from world.bond_manager import get_bond_manager
                q = get_bond_manager().rel.queue
                if q and q[0][2] == lines:
                    q.pop(0)
                self.arg_modal["reply"] = lines or []
            return

    def _talk_window(self, screen, speaker_rid, line, options, reply_lines):
        """The shared window: who's talking, what they said, then the player's choices or their answer."""
        from ui import theme
        from ui.recruit_portrait import get_recruit_face
        from world.bond_manager import get_bond_manager
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((6, 5, 8, 160))
        screen.blit(overlay, (0, 0))
        w, h = 760, 430
        panel = pygame.Rect((SCREEN_WIDTH - w) // 2, (SCREEN_HEIGHT - h) // 2, w, h)
        self.renderer.draw_panel(screen, panel)
        bm = get_bond_manager()
        face = get_recruit_face(speaker_rid, 72)
        if face is not None:
            screen.blit(face, (panel.x + 24, panel.y + 24))
        self._diff_blit(screen, bm.name_of(speaker_rid), 22, theme.TEXT_HEADING, "bold",
                        topleft=(panel.x + 112, panel.y + 26))
        y = panel.y + 60
        font = self._diff_font(17, "italic")
        def wrap(text, width, f):
            out, cur = [], ""
            for word in text.split():
                cand = f"{cur} {word}".strip()
                if f.size(cand)[0] > width and cur:
                    out.append(cur)
                    cur = word
                else:
                    cur = cand
            return out + ([cur] if cur else [])
        for ln in wrap(f"\"{line}\"", w - 140, font):
            screen.blit(font.render(ln, True, theme.TEXT), (panel.x + 112, y))
            y += 24
        y = max(y + 14, panel.y + 120)
        rects = []
        mouse = pygame.mouse.get_pos()
        if reply_lines is None:
            ofont = self._diff_font(16)
            for label, choice in options:
                lines = wrap(label, w - 80, ofont)
                r = pygame.Rect(panel.x + 24, y, w - 48, 14 + 22 * len(lines))
                hover = r.collidepoint(mouse)
                pygame.draw.rect(screen, (50, 44, 34) if hover else (30, 28, 34), r, border_radius=6)
                pygame.draw.rect(screen, theme.FRAME_SELECTED if hover else theme.FRAME_INNER, r, 1, border_radius=6)
                for i, ln in enumerate(lines):
                    screen.blit(ofont.render(ln, True, theme.TEXT_HEADING if hover else theme.TEXT),
                                (r.x + 14, r.y + 7 + 22 * i))
                rects.append((r, choice))
                y = r.bottom + 8
        else:
            rfont = self._diff_font(16)
            for rid, text in reply_lines:
                self._diff_blit(screen, bm.name_of(rid).split()[0], 15, theme.ACCENT, "bold", topleft=(panel.x + 24, y))
                y += 22
                for ln in wrap(f"\"{text}\"", w - 60, rfont):
                    screen.blit(rfont.render(ln, True, theme.TEXT), (panel.x + 24, y))
                    y += 22
                y += 8
            done = pygame.Rect(panel.right - 24 - 120, panel.bottom - 24 - 38, 120, 38)
            self._diff_button(screen, done, "Done")
            rects.append((done, "close"))
        return rects

    def _render_party_talk(self, screen):
        conv = self.talk["conv"]
        reply = self.talk["reply"]
        self.talk_rects_window = self._talk_window(
            screen, conv["rid"], conv["line"], conv["options"],
            None if reply is None else [(conv["rid"], reply)])

    def _render_argument(self, screen):
        ask = self.arg_modal["ask"]
        line = self.arg_modal.get("line", "")
        self.arg_rects = self._talk_window(screen, ask["asker"], line, self.arg_modal["options"],
                                           self.arg_modal["reply"])

    def _render_banter(self, screen):
        from world.banter_manager import get_banter_manager
        if not hasattr(self, "_banter_panel"):
            from ui.banter_panel import BanterPanel
            self._banter_panel = BanterPanel(self.renderer)
        cast = getattr(self, "cast_button_rect", None)          # never over the fishing Cast button
        self.ask_chip = self._banter_panel.render(screen, get_banter_manager().current,
                                                  bottom=cast.top - 6 if cast is not None else None)

    def _coop_event(self, event):
        """True when co-op took the event."""
        from coop.exchange import get_exchange
        from coop.session import get_session
        co, ex = get_session(), get_exchange()
        if ex.trade is not None:
            if self.__dict__.get("_coop_trade_win") is None:
                from ui.coop_trade import TradeWindow
                self._coop_trade_win = TradeWindow()
            return self._coop_trade_win.handle_event(event, ex, self.state_manager.player)
        if self._coop_roll_frames().handle_event(event):
            return True
        insp = self.__dict__.get("_coop_inspect")
        if insp is not None:
            if insp.handle_event(event) == "close":
                self._coop_inspect = None
            return True
        menu = self.__dict__.get("_coop_menu")
        if menu is not None:
            said = menu.handle_event(event, ex)
            if said is not None:
                self._coop_menu = None
                self._coop_said(said)
                return True
        gf = self._coop_group_frames()
        said = gf.handle_event(event, self.state_manager)
        if said is not None:
            self._coop_said(said)
            return True
        if self.__dict__.get("_coop_gask") is None:
            from ui.coop_group import GroupAsk
            self._coop_gask = GroupAsk()
        said = self._coop_gask.handle_event(event, self.viewport_rect, 110 if ex.asked else 0)
        if said is not None:
            self._coop_said(said)
            return True
        if self.__dict__.get("_coop_uask") is None:
            from ui.coop_group import UnmappedAsk
            self._coop_uask = UnmappedAsk()
        said = self._coop_uask.handle_event(event, self.viewport_rect, self._coop_uask_below())
        if said is not None:
            self._coop_said(said)
            return True
        said = self._coop_craft_ask().handle_event(event, self.viewport_rect, self._coop_craft_below(),
                                                   crafter=self.state_manager.player,
                                                   at_station=self.zone_manager.get_sawmill_at_location() is not None)
        if said is not None:
            self._coop_said(said)
            return True
        if ex.asked:
            if self.__dict__.get("_coop_ask") is None:
                from ui.coop_trade import AskBanner
                self._coop_ask = AskBanner()
            if self._coop_ask.handle_event(event, ex, self.viewport_rect):
                return True
        if co.peers and event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            from ui.coop_overlay import CLICKABLE
            for rect, pid in reversed(CLICKABLE):
                if rect.collidepoint(event.pos) and pid in co.peers:
                    from ui.coop_trade import FriendMenu
                    self._coop_menu = FriendMenu(co.peers[pid], event.pos)
                    return True
        return False

    def _coop_craft_ask(self):
        if self.__dict__.get("_coop_cask") is None:
            from ui.coop_group import CraftAsk
            self._coop_cask = CraftAsk()
        return self._coop_cask

    def _coop_uask_below(self):
        """The Unmapped invite goes under a trade request and a group invite when they're up too."""
        from coop.exchange import get_exchange
        from coop.group import get_groups
        return 110 * (bool(get_exchange().asked) + (get_groups().asked is not None))

    def _coop_craft_below(self):
        """A crafting request waits its turn under any banner that's up already, never on top of one."""
        from coop.exchange import get_exchange
        from coop.group import get_groups
        from coop.unmapped import get_group_runs
        n = sum((bool(get_exchange().asked), get_groups().asked is not None, get_group_runs().asked is not None))
        return 110 * n

    def _render_coop_top(self, screen):
        """The friend menu, a trade request and the trade window, over everything else."""
        from coop.exchange import get_exchange
        from coop.session import get_session
        ex = get_exchange()
        toasts = get_session().toasts
        while toasts:
            text, colour = toasts.pop(0)
            self._notify(text, color=colour, duration=4.0)
        if ex.asked:
            if self.__dict__.get("_coop_ask") is None:
                from ui.coop_trade import AskBanner
                self._coop_ask = AskBanner()
            self._coop_ask.render(screen, self.renderer, ex, self.viewport_rect)
        if self.__dict__.get("_coop_gask") is None:
            from ui.coop_group import GroupAsk
            self._coop_gask = GroupAsk()
        self._coop_gask.render(screen, self.renderer, self.viewport_rect, 110 if ex.asked else 0)
        if self.__dict__.get("_coop_uask") is None:
            from ui.coop_group import UnmappedAsk
            self._coop_uask = UnmappedAsk()
        self._coop_uask.render(screen, self.renderer, self.viewport_rect, self._coop_uask_below())
        self._coop_craft_ask().render(screen, self.renderer, self.viewport_rect, self._coop_craft_below())
        self._coop_group_frames().render_menu(screen, self.renderer)
        menu = self.__dict__.get("_coop_menu")
        if menu is not None:
            menu.render(screen, self.renderer)
        if ex.trade is not None:
            if self.__dict__.get("_coop_trade_win") is None:
                from ui.coop_trade import TradeWindow
                self._coop_trade_win = TradeWindow()
            self._coop_trade_win.render(screen, self.renderer, getattr(self.state_manager, "icon_ui_helper", None),
                                        ex, self.state_manager.player, self.state_manager.get_party())
        else:
            self._coop_trade_win = None
        insp = self.__dict__.get("_coop_inspect")
        if insp is not None:
            if insp.peer_name.lower() not in {p.name.lower() for p in get_session().peers.values()} \
                    and insp._card() is None:
                self._coop_inspect = None                 # they left before answering
            else:
                insp.render(screen, self.renderer, getattr(self.state_manager, "icon_ui_helper", None))
        self._coop_roll_frames().draw(screen, self.renderer, getattr(self.state_manager, "icon_ui_helper", None),
                                      self.state_manager.player, top=self.viewport_rect.y + 64,
                                      right=self.viewport_rect.right - 10)
        self._coop_chat().draw_overlays(screen, self.renderer)

    def _coop_um_blocked(self):
        """In a co-op group leader's run of the Unmapped, the gate, shrines and the chest are theirs to use. True (and
        says so) when that's us."""
        try:
            from coop.unmapped import get_group_runs
            line = get_group_runs().blocked()
        except Exception:                                       # noqa: BLE001
            line = None
        if line:
            self._notify(line, color=(150, 210, 255), duration=3.0)
        return bool(line)

    def _coop_run_pull(self, zone_name):
        """In the group leader's dungeon run, a pack we walk into is the leader's game's to fight (coop/dungeon.py).
        True when it's been handed over."""
        try:
            from world.unmapped import UNMAPPED_ZONE
            if zone_name == UNMAPPED_ZONE:
                from coop.unmapped import get_group_runs
                gr = get_group_runs()
                if not gr.following():
                    return False
                px, py = self.zone_manager.get_player_pos()
                sp = self.zone_manager.cave_spawns.spawn_at(px, py)
                return bool(sp) and gr.pull(sp)
            from coop.dungeon import get_runs
            runs = get_runs()
            if not runs.following(zone_name):
                return False
            px, py = self.zone_manager.get_player_pos()
            sp = self.zone_manager.cave_spawns.spawn_at(px, py)
            return bool(sp) and runs.pull(zone_name, sp)
        except Exception as exc:                                # noqa: BLE001
            print(f"co-op run pull: {exc}")
            return False

    def _coop_run_door(self, dest):
        """The door of the dungeon our group leader is running: in we go, the way they went in. True when used."""
        try:
            from coop.dungeon import get_runs
            found = get_runs().run_at_door(dest[0])
        except Exception:                                       # noqa: BLE001
            found = None
        if not found:
            return False
        run, mode, leader = found
        here = getattr(self.zone_manager.current_zone, "name", None)
        from coop.dungeon import run_of
        if run_of(here) == run:
            return False            # a door between two parts of the run: already in it
        from world import heroic, timewalking
        tm = self._travel_manager()
        party = self.state_manager.get_party()
        if mode == "heroic":
            ok, msg = heroic.start(dest[0], heroic.market_clock(party), tm)
            if not ok:
                self._notify(msg, (240, 140, 140))
                return True
            timewalking.leave(party, tm)
        elif mode.startswith("mythic"):
            from world import mythic
            key = mode.partition("+")[2]
            mode = "mythic"
            ok, msg = mythic.start(run, heroic.market_clock(party), tm, key=int(key) if key.isdigit() else None, joining=True)
            if not ok:
                self._notify(msg, (240, 140, 140))
                return True
            timewalking.leave(party, tm)
        elif mode == "timewalk":
            heroic.leave(tm)
            ok, msg = timewalking.start(dest[0], timewalking.market_clock(party), party, tm)
            if not ok:
                self._notify(msg, (240, 140, 140))
                return True
        else:
            heroic.leave(tm)
            timewalking.leave(party, tm)
        how = {"heroic": "heroic ", "mythic": "mythic ", "timewalk": "timewalking "}.get(mode, "")
        self._notify(f"You join {leader}'s {how}run of {run}.", (150, 210, 255), duration=4.0)
        self.zone_manager.transition_to_zone(dest[0], dest[1], dest[2])
        return True

    def _coop_own_party(self, _player=None):
        """This game's own party (never a friend's character, even in the middle of a group fight)."""
        party = self.state_manager.get_party()
        members = getattr(party, "_coop_home", None) or party.members
        return [m for m in members if not getattr(m, "_coop_owner", None)]

    def _coop_roll_frames(self):
        rf = self.__dict__.get("_coop_rframes")
        if rf is None:
            from ui.coop_rolls import RollFrames
            rf = self._coop_rframes = RollFrames(party_of=self._coop_own_party)
        return rf

    def _coop_group_frames(self):
        gf = self.__dict__.get("_coop_gframes")
        if gf is None:
            from ui.coop_group import GroupFrames
            gf = self._coop_gframes = GroupFrames()
        return gf

    def _coop_said(self, said):
        """What a co-op menu said: a line for the notices, or ("inspect", peer) to open their card."""
        if isinstance(said, tuple) and said[0] == "inspect":
            from ui.coop_inspect import InspectWindow
            self._coop_inspect = InspectWindow(said[1], self.state_manager)
        elif isinstance(said, str) and said != "close":
            self._notify(said, color=(230, 200, 140), duration=4.0)

    def _coop_chat(self):
        box = self.__dict__.get("_coop_chat_box")
        if box is None:
            from ui.coop_overlay import ChatBox
            box = self._coop_chat_box = ChatBox()
        box.sm = self.state_manager
        return box

    def render(self, screen):
        """Draw overworld."""
        if getattr(self, "build_mode", None):
            self.build_mode.render(screen)
            return
        if getattr(self, "unmapped_panel", None):
            if getattr(self.unmapped_panel, "over_world", False):
                self._render_world(screen)
            self.unmapped_panel.render(screen)
            return
        self._render_world(screen)
        if getattr(self, "loot_window", None):
            self.loot_window.render(screen)
            return
        self._render_race_clock(screen)
        if getattr(self, "town_game", None):
            self.town_game.render(screen)
        try:
            self._render_coop_top(screen)
        except Exception as exc:                                # noqa: BLE001 - co-op never takes the map down
            print(f"co-op trade window: {exc}")

    def _render_world(self, screen):
        player = self.state_manager.player
        zone = self.zone_manager.current_zone
        player_pos = self.zone_manager.get_player_pos()
        
        # Get vendors, recruits, and ambient flavor NPCs in current zone
        vendors_in_zone = self.zone_manager.vendor_manager.get_vendors_in_zone(zone.name)
        
        # Get recruits via module function (not stored as zone_manager attribute)
        from world.recruit_manager import get_recruit_manager
        recruits_in_zone = get_recruit_manager().get_recruits_in_zone(zone.name)

        from world.ambient_npc_manager import get_ambient_npc_manager
        ambient_npcs_in_zone = get_ambient_npc_manager().get_npcs_in_zone(zone.name)

        # Quest indicators (gold/grey !/?) for every vendor and ambient
        # NPC in this zone who's a real quest giver - built fresh each
        # frame rather than cached, since a kill/turn-in mid-zone should
        # flip an NPC's marker immediately (e.g. finishing the last kill
        # for a quest turns its giver's "!" into "?" without needing to
        # leave and re-enter the zone).
        from world.quest_manager import get_quest_manager
        from world.travel_manager import services_for_npc
        quest_mgr = get_quest_manager()
        quest_mgr.refresh_gather_progress(player)       # FETCH / DELIVER quests flip to "?" as soon as the bag is full enough
        quest_mgr.viewer = player                       # specialisation quests show for the player's own trades
        # Kyle, 16 Dec 2026: "booty bay is too laggy to play". Asking every giver every frame was most of the frame in a
        # busy town. The markers are now worked out again the moment any quest changes status (a kill finishing one,
        # a hand-in, a bag filling: Quest.STATUS_VERSION), the zone changes or you level, and otherwise once a
        # second for the slow things (reputation, the day's board), so a "!" still turns "?" at once.
        from world.quest import Quest
        qi_key = (zone.name, player.level, Quest.STATUS_VERSION, len(quest_mgr.quests))
        now_ms = pygame.time.get_ticks()
        qi = getattr(self, "_quest_indicator_cache", None)
        if qi is not None and qi[0] == qi_key and now_ms - qi[1] < 1000:
            quest_indicators = qi[2]
        else:
            quest_indicators = {}
            for npc in list(vendors_in_zone) + list(ambient_npcs_in_zone):
                npc_id = getattr(npc, "vendor_id", None) or getattr(npc, "npc_id", None)
                if npc_id:
                    indicator = quest_mgr.get_indicator_for_npc(npc_id, player.level)
                    if indicator:
                        quest_indicators[npc_id] = indicator
                    elif "flight" in services_for_npc(npc):
                        quest_indicators[npc_id] = "green_exclaim"   # flight masters wear a green "!"
            self._quest_indicator_cache = (qi_key, now_ms, quest_indicators)
        
        # Draw tilemap with camera follow (includes vendors and recruits with npc_color)
        cave_spawn_positions = None
        if self.zone_manager.is_in_cave():
            cave_spawn_positions = self.zone_manager.cave_spawns.active_positions()
        gathering_node_positions = self.zone_manager.gathering_manager.active_nodes_render_data()
# THE WORLD IS DRAWN INSIDE ITS FRAME AND NOWHERE ELSE. Nothing clipped it, so a tall
        # building or an NPC near the edge of the view was painted across the player frame, the
        # buttons under the map and the black margin - visible in every screenshot as a figure
        # standing on the health bar. Seen 12 Nov while checking NPC placement.
        _old_clip = screen.get_clip()
        screen.set_clip(self.viewport_rect)
        try:
                    from world.market.market import bind_live as _bind_live
                    _bind_live(party=self.state_manager.get_party())       # the Pathfinder's Lantern looks in the whole party's bags
                    self.tilemap_renderer.render_tilemap(screen, zone, player_pos, camera=self.camera, viewport_rect=self.viewport_rect, vendors=vendors_in_zone, recruits=recruits_in_zone, ambient_npcs=ambient_npcs_in_zone, cave_spawns=cave_spawn_positions, gathering_nodes=gathering_node_positions, creature_manager=self.zone_manager.creature_manager, player=player, player_facing=self.zone_manager.player_facing, quest_indicators=quest_indicators, player_draw_pos=self._slide_pos(), roamers=self._roamers_here(zone))
                    self._render_tracking(screen)
                    self._render_pin(screen, zone)
                    self._render_cast(screen)
        finally:
            screen.set_clip(_old_clip)
        # CO-OP: friends in this zone, and the chat (coop/session.py, ui/coop_overlay.py)
        try:
            from ui import coop_overlay
            coop_overlay.draw_peers(screen, self.renderer, self.tilemap_renderer, self.camera, self.viewport_rect,
                                    zone.name)
            from ui import coop_maps
            coop_maps.draw_ground(screen, self.renderer, self.camera, self.viewport_rect,
                                  self.tilemap_renderer.tile_size, zone.name)
            # above the banter panel while a beat is up, so the two never sit on each other
            _bp = getattr(getattr(self, "_banter_panel", None), "last_rect", None)
            _chat_area = self.viewport_rect
            if _bp is not None:
                _top = _bp.top
                _chip = getattr(self, "ask_chip", None)       # "Diego wants your take", just above the panel
                if _chip is not None:
                    _top = min(_top, _chip.top)
                _chat_area = pygame.Rect(self.viewport_rect.x, self.viewport_rect.y, self.viewport_rect.width,
                                         max(80, _top - 4 - self.viewport_rect.y))
            self._coop_chat().draw(screen, self.renderer, _chat_area)
        except Exception as exc:                                # noqa: BLE001 - co-op never takes the map down
            print(f"co-op overlay: {exc}")
        self._render_cast_button(screen)
        
        # Draw large zone indicator at top center, with the zone's level band.
        #
        # CENTRED PROPERLY, not offset by a guessed 80px. The old position assumed a short name;
        # adding "- Level 44-47" to it made every long zone name run off toward the tab column.
        # draw_text already takes center=True, which measures the surface.
        # Centred on the MAP, not the screen (it sat 220px right of the map's middle), on a soft dark band inside
        # the map's top edge rather than over its frame (Kyle, 27 Nov 2026, UI pass).
        from ui.sky_light import clock_chip
        if not getattr(zone, "is_player_town", False):
            clock_chip(self.renderer, screen, zone.name, VIEWPORT_X + 8, VIEWPORT_Y + 40)
        _banner = zone_levels.banner(zone.name)
        # on a heroic or a mythic run the place is level 60 whatever its own level is, so it says which run you're on (24 Dec 2026)
        from world import heroic as _heroic_now, mythic as _mythic_now
        _affixes, _affix_tips = [], []
        if _heroic_now.active(zone.name):
            _affixes = _mythic_now.running()
            _banner = f"~ {zone.name} - {_mythic_now.label(zone.name) if _affixes else 'Heroic'} ~"
        _bf = self.renderer._get_font("large", None)
        _bw = _bf.size(_banner)[0]
        _cx = VIEWPORT_X + VIEWPORT_WIDTH // 2
        _band = pygame.Surface((_bw + 60, _bf.get_height() + 8), pygame.SRCALPHA)
        for _i in range(_band.get_width()):
            _edge = min(_i, _band.get_width() - _i) / 30.0
            pygame.draw.line(_band, (8, 12, 26, int(150 * min(1.0, _edge))), (_i, 0), (_i, _band.get_height()))
        screen.blit(_band, (_cx - _band.get_width() // 2, VIEWPORT_Y + 4))
        self.renderer.draw_text_shadow(screen, _banner, (_cx, VIEWPORT_Y + 8 + _bf.get_height() // 2), _bf,
                                       color=(232, 206, 140), center=True)
        if _affixes:
            _al, _af = _mythic_now.names_of(_affixes).replace(", ", "   "), self.renderer._get_font("small", None)
            _aw = _af.size(_al)[0]
            _strip = pygame.Surface((_aw + 28, _af.get_height() + 6), pygame.SRCALPHA)
            _strip.fill((8, 12, 26, 150))
            _ay = VIEWPORT_Y + 4 + _band.get_height()
            screen.blit(_strip, (_cx - _strip.get_width() // 2, _ay))
            self.renderer.draw_text_shadow(screen, _al, (_cx, _ay + _strip.get_height() // 2), _af, color=(130, 224, 140), center=True)
            # hover one to read what it does (Kyle, 27 Dec 2026: "should be able to hover over affix or mythic things to see what they do")
            _hx = _cx - _aw // 2
            for _aid in _affixes:
                _aname, _atext = _mythic_now.words_of(_aid)
                _wd = _af.size(_aname)[0]
                _affix_tips.append((pygame.Rect(_hx - 4, _ay, _wd + 8, _strip.get_height()), [(_aname, (130, 224, 140)), (_atext, (222, 214, 196))]))
                _hx += _wd + _af.size("   ")[0]
            _mk = _mythic_now.key_level(zone.name)
            _affix_tips.append((pygame.Rect(_cx - _bw // 2, VIEWPORT_Y + 4, _bw, _band.get_height()),
                                [(_mythic_now.label(zone.name), (232, 206, 140)), (f"The bosses drop item level {_mythic_now.item_level_for(zone.name)} gear and {_mythic_now.crowns_for(_mk)} Frontier Crowns each.", (222, 214, 196))]
                                + [(f"{n}: {t}", (190, 214, 190)) for n, t in map(_mythic_now.words_of, _affixes)]))
        self._affix_tips = _affix_tips
        # A HIDDEN ZONE WEARS A SKULL beside its name (world/hidden_zones.py). Kyle, 14 Nov:
        # "These new zones will still have the level range but maybe a skull next to them."
        # A FRONTIER ZONE (a hidden zone inside a hidden zone) wears two on each side.
        from world.hidden_zones import skulls
        n_sk = skulls(zone.name)
        if n_sk:
            from ui.skull_mark import skull
            w = self.renderer._get_font("large", None).size(zone_levels.banner(zone.name))[0]
            mark = skull(28)
            mw = mark.get_width()
            for i in range(n_sk):
                screen.blit(mark, (_cx - w // 2 - (mw + 8) * (i + 1), VIEWPORT_Y + 8))
                screen.blit(mark, (_cx + w // 2 + 8 + (mw + 8) * i, VIEWPORT_Y + 8))
        
        self._render_town_calendar(screen, zone)
        self._render_unmapped_card(screen, zone)

        # MAIL AND ENCOUNTERS, bottom left under the action buttons (Kyle, 16 Nov 2026: "Lets make the new mail
        # icon a bit more noticable this can be both moved to the bottom left. The Mail icon in the bottom left and
        # the Encounters icon moved beside it."). They used to sit in small text over the corner of the world view.
        self._render_status_badges(screen)
        self._render_xp_toggle(screen)
        self._render_travel_hud(screen)
        self._render_buff_chips(screen)
        self._render_way_through(screen)
        
        # Right-edge tab column - replaces the old flat Inventory/Character/
        # Menu buttons. Cast is included here too (transitions to
        # GameState.CAST, see cast_screen.py) since its own self-drawn edge
        # tab was removed in favor of this single consistent column.
        self._render_tab_column(screen)
        
        # THE PARTY PANEL (Kyle, 27 Nov 2026: "the general UI isn't nice with character names, levels, resources" and
        # "There's a lot of wasted space on the right"). It showed the hero alone, "HP: 559/559" over a bar that said
        # 559/559 again, and an empty column under it. Now the hero's frame and one for every party member, in one
        # style (ui/unit_frame.py), filling the column between the top of the map and the Difficulty button.
        from ui.unit_frame import draw_unit_frame
        info_x = VIEWPORT_X + VIEWPORT_WIDTH + 14
        panel_w = 236
        info_y = VIEWPORT_Y
        subtitle = None
        try:
            from world.travel_manager import get_travel_manager
            from world.collection import titled_name
            _t = get_travel_manager().active_title
            if _t:
                shown = titled_name(player.name, _t)
                if shown != player.name:
                    subtitle = shown
        except Exception:
            pass
        hero_rect = draw_unit_frame(self.renderer, screen, player, info_x, info_y, panel_w, big=True,
                                    subtitle=subtitle)
        info_y = hero_rect.bottom + 12
        party = self.state_manager.get_party()
        mates = [m for m in party.members if m is not player] if party else []
        if mates:
            from ui import theme as _theme
            self.renderer.draw_text(screen, "PARTY", (info_x + 2, info_y), font_size=11, color=_theme.TEXT_DIM)
            pygame.draw.line(screen, _theme.FRAME_INNER, (info_x + 46, info_y + 8), (info_x + panel_w, info_y + 8))
            info_y += 18
            for m in mates:
                r = draw_unit_frame(self.renderer, screen, m, info_x, info_y, panel_w)
                info_y = r.bottom + 6
        info_y += 4
        # CO-OP GROUP: one compact frame for each other player in your group (ui/coop_group.py)
        try:
            _zn = getattr(getattr(self.zone_manager, "current_zone", None), "name", None)
            info_y = self._coop_group_frames().draw(screen, self.renderer, info_x, info_y, panel_w, _zn)
        except Exception as exc:                                # noqa: BLE001 - co-op never takes the map down
            print(f"co-op group frames: {exc}")

        self._render_talk_faces(screen, info_x, info_y)
        if self.talk_rects:
            info_y += 82
        from world.town import get_town                         # the Home button's in that corner once you've a town
        self._render_quest_tracker(screen, pygame.Rect(info_x, info_y, panel_w, (624 if get_town().founded else 656) - info_y))

        # NO TILE-COLOUR LEGEND HERE ANY MORE. Grass/Water/Stone/NPC/Portal/Boss swatches were a
        # key to the placeholder colours from before the world had art. Kyle, 10 Nov: "I think
        # its time to remove THESE blocks from the UI screen." The map screen keeps its own
        # legend, which is where one belongs.
        
        # NO CONTROLS LINE EITHER. "WSAD: Move | Space: Interact | ... R: Ride | H: Hearth" sat
        # directly under the Mount (R) and Hearth (H) buttons, which already say their keys.
        # Kyle, 10 Nov: "we don't need BOTH of these here. people know how to move...."

        # under the zone's name banner, on a dark band, so the two never print over each other
        if self.recruit_message:
            # wrapped to the map's width (Kyle, 18 Dec 2026: a long rest message ran off the map and over the party)
            _down = 22 if getattr(self, "_affix_tips", None) else 0      # a mythic run's affixes are written there
            _f = self.renderer._get_font("normal", None)
            _lines = self.renderer.wrap_text(self.recruit_message, VIEWPORT_WIDTH - 72) or [self.recruit_message]
            _h = _f.get_height()
            _w = max(_f.size(_l)[0] for _l in _lines)
            _band = pygame.Surface((min(_w + 24, VIEWPORT_WIDTH - 24), _h * len(_lines) + 10), pygame.SRCALPHA)
            _band.fill((8, 8, 16, 190))
            self._notice_rect = screen.blit(_band, (VIEWPORT_X + 12, VIEWPORT_Y + 58 + _down))
            for _i, _l in enumerate(_lines):
                self.renderer.draw_text(screen, _l, (VIEWPORT_X + 24, VIEWPORT_Y + 63 + _down + _i * _h),
                                        color=self.recruit_message_color)

        # Drawn last so it always sits on top of everything else on this
        # screen, same "modal is always the topmost thing" convention as
        # inventory_screen.py's destroy-confirmation.
        for _rect, _tip in getattr(self, "_affix_tips", None) or ():
            if _rect.collidepoint(pygame.mouse.get_pos()):
                from ui.market_widgets import draw_tooltip as _tipcard
                _tipcard(self.renderer, screen, _tip, pygame.mouse.get_pos(), width=360)
                break
        if self.teleport_menu_open:
            self._render_teleport_menu(screen)
        if self.raid_door:
            self._render_raid_door(screen)
        if self.heroic_door:
            self._render_heroic_door(screen)
        if self.waystone_menu:
            self._render_waystone_menu(screen)
        if self.biome_picker:
            self.biome_picker.render(screen)
        if self.rest_picker:
            self._render_rest_picker(screen)
        if self.survival:
            self.survival.render(screen)
        if self.mount_picker:
            self._render_mount_picker(screen)
        if self.difficulty_open:
            self._render_difficulty(screen)

        # Last, so nothing in the HUD draws over it.
        self._render_banter(screen)
        if self.talk:
            self._render_party_talk(screen)
        if self.arg_modal:
            self._render_argument(screen)

    # ------------------------------------------------------------------ a raid's way in (world/raid_tiers.py)
    def _raid_door(self, dest, here):
        """Is this the way into a raid from outside it?"""
        from world.raid import raid_of_zone
        rid = raid_of_zone(dest[0])
        return rid is not None and raid_of_zone(here) != rid

    def _enter_raid(self, pick):
        from world.raid import raid_of_zone
        from world.raid_tiers import pick as choose
        dest, self.raid_door = self.raid_door, None
        if dest and dest[0] == "hunt":
            self._hunt_left = dest[1]                # stepping back from it doesn't ask again until you've walked away
            if pick is not None:
                self._start_hunt(dest[1], pick)
            return
        if not dest or pick is None:
            return
        ok, msg = choose(raid_of_zone(dest[0]), pick, self._travel_manager())
        self._notify(msg, (230, 200, 120) if ok else (240, 140, 140), duration=4.0)
        if ok:
            self.zone_manager.transition_to_zone(dest[0], dest[1], dest[2])

    def _start_hunt(self, fid, tier):
        from world.quest_fights import runner
        from world.raid_tiers import hunt_of, why_not
        no = why_not(hunt_of(fid), tier)
        if no:
            self._notify(no, (240, 140, 140), duration=4.0)
            return
        foes = runner().start(fid, self.zone_manager.creature_manager, self.state_manager.get_party(), tier=tier)
        if not foes:
            runner().lost()
            return
        self._hunt_left = None
        if runner().line():
            self._notify(runner().line(), (240, 190, 120), duration=5.0)
        self.state_manager.current_enemy, self.state_manager.current_enemies = foes[0], foes
        self.state_manager.transition_to(GameState.COMBAT)

    def _render_raid_door(self, screen):
        """The four difficulties, one to a row, each on a strip in its own colors: what it is, what it pays, and what you've killed there this week."""
        from ui import kit, tier_card
        from world.raid import raid_of_zone
        from world.raid_tiers import door_rows, hunt_of, title_of
        hunt = self.raid_door[0] == "hunt"
        rid = hunt_of(self.raid_door[1]) if hunt else raid_of_zone(self.raid_door[0])
        rows = door_rows(rid)
        w, tx, h = 860, 236, 74
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))
        box = pygame.Rect(0, 0, w, 84 + (h + 14) * len(rows) + 64)
        box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        kit.panel(screen, box, "case", .42, clasp=False)
        self.renderer.draw_text(screen, title_of(rid) or self.raid_door[0], (box.x + 28, box.y + 20), color=(240, 210, 150), size="large")
        self.raid_door_rects = []
        y = box.y + 76
        for i, (tier, label, words, on) in enumerate(rows):
            r = pygame.Rect(box.x + 28, y, w - 56, h)
            if tier != "normal" and on:
                tier_card.frame(screen, r, tier)
                tier_card.title(screen, self.renderer.bold(23), label, (r.x + 22, r.y + 22), tier)
            else:
                kit.card(screen, r, (120, 104, 70) if on else (58, 60, 70))
                self.renderer.draw_text_shadow(screen, label, (r.x + 22, r.y + 22), self.renderer.bold(23), color=(232, 224, 206) if on else (112, 114, 124))
            ls = self.renderer.wrap_text(words, r.w - (tx - 28) - 20, size="small")[:3]
            ty = r.y + (h - 19 * len(ls)) // 2
            for ln in ls:
                self.renderer.draw_text(screen, ln, (box.x + tx, ty), size="small", color=(226, 226, 232) if on else (142, 144, 154))
                ty += 19
            if on:
                self.renderer.draw_text(screen, str(i + 1), (r.x + 8, r.y + 6), size="small", color=(170, 160, 140))
                self.raid_door_rects.append((r, tier))
            y += h + 14
        stay = pygame.Rect(0, 0, 150, 38)
        stay.midbottom = (box.centerx, box.bottom - 16)
        self.renderer.draw_button(screen, stay, "Step back (Esc)" if hunt else "Stay out (Esc)")
        self.raid_door_rects.append((stay, None))

    def _enter_dungeon(self, pick):
        """The heroic door's answer: walk in as Normal, start a heroic run (once per market day), or stay."""
        from world import heroic
        dest, self.heroic_door = self.heroic_door, None
        if not dest or pick is None:
            return
        tm = self._travel_manager()
        from world import timewalking
        party = self.state_manager.get_party()
        if pick == "heroic":
            ok, msg = heroic.start(dest[0], heroic.market_clock(party), tm)
            self._notify(msg, (230, 170, 90) if ok else (240, 140, 140))
            if not ok:
                return
            timewalking.leave(party, tm)
        elif pick == "mythic":
            from world import mythic
            ok, msg = mythic.start(dest[0], heroic.market_clock(party), tm, key=self._key_picked(dest[0], tm))
            self._notify(msg, (120, 230, 120) if ok else (240, 140, 140), duration=6.0)
            if not ok:
                return
            timewalking.leave(party, tm)
        elif pick == "timewalk":
            heroic.leave(tm)
            ok, msg = timewalking.start(dest[0], timewalking.market_clock(party), party, tm)
            self._notify(msg, (150, 200, 240) if ok else (240, 140, 140))
            if not ok:
                return
        elif heroic.hidden_place(dest[0]):
            # a hidden place's door answered Normal: a dungeon's heroic run waits outside for you (world/heroic.py)
            heroic.enter_hidden_normally(tm)
        else:
            heroic.leave(tm)
            timewalking.leave(party, tm)
        self.zone_manager.transition_to_zone(dest[0], dest[1], dest[2])

    def _key_picked(self, run, tm):
        """The key level that the door's set to: whatever you last ran, until you turn it up or down (Kyle, 28 Dec 2026: "Let plays pick their m+. Don't keep forcing them higher and higher")."""
        from world import mythic
        keys = mythic.open_keys(run, tm)
        was = self.__dict__.get("_door_key") or (None, None)
        return was[1] if was[0] == run and was[1] in keys else max(keys[0], min(keys[-1], int(getattr(tm, "mythic_key", 0) or 0)))

    def _turn_key(self, by):
        from world import mythic
        run, tm = self.heroic_door[0], self._travel_manager()
        keys = mythic.open_keys(run, tm)
        self._door_key = (run, max(keys[0], min(keys[-1], self._key_picked(run, tm) + by)))

    def _timewalk_offered(self):
        """True when the dungeon at this door is on today's timewalking (world/timewalking.py)."""
        if not self.heroic_door:
            return False
        from world import timewalking
        party = self.state_manager.get_party()
        return timewalking.offers(self.heroic_door[0], self.state_manager.player, timewalking.market_clock(party))

    def _travel_manager(self):
        from world.travel_manager import get_travel_manager
        return get_travel_manager()

    def _render_heroic_door(self, screen):
        """The ways into a dungeon, one to a row: Normal, Heroic, Mythic where there is one (world/mythic.py), and Timewalking on its days.
        Each says what it is, or why it's shut today."""
        from ui import kit
        from world import heroic, mythic, timewalking
        zone = self.heroic_door[0]
        clock = heroic.market_clock(self.state_manager.get_party())
        tm = self._travel_manager()
        rows = [("normal", "Normal (N)", "The dungeon at its own level.", True)]
        shut = heroic.locked_today(zone, clock, tm)
        rows.append(("heroic", "Heroic (H)", "You've run its heroic today. It opens again at the next market day." if shut else
                     f"Everything is level 60 and elite. Bosses drop item level {heroic.item_level_for(zone)}. Once a day.", not shut))
        affixes = []
        if mythic.has_mythic(zone):
            no = mythic.why_not(zone, clock, tm)
            affixes = mythic.todays(clock)
            keys, key = mythic.open_keys(zone, tm), self._key_picked(zone, tm)
            nxt = f" Beat its wing to open {mythic.label(zone, key + 1)}." if key == keys[-1] and key < mythic.max_key(zone) else ""
            if not nxt and key == mythic.EARLY_KEY and mythic.max_key(zone) == key and mythic.cleared(zone, tm) >= key:
                nxt = " " + mythic.what_opens_more()
            rows.append(("mythic", f"{mythic.label(zone, key)} (M)", no or f"Stronger than heroic, with a wing and two bosses that aren't there otherwise. Bosses drop "
                         f"item level {mythic.item_level_for(zone, key)} and {mythic.crowns_for(key)} Frontier Crowns. Once a day.{nxt}", not no))
        if self._timewalk_offered():
            tshut = timewalking.locked_today(zone, clock, tm)
            rows.append(("timewalk", "Timewalking (T)", "You've run it today. It opens again at the next market day." if tshut else
                         f"You're level {timewalking.level_of(zone)} for the run, gear and all. Once a day.", not tshut))
        w, tx = 780, 220
        lines = [self.renderer.wrap_text(r[2], w - tx - 28, size="small") for r in rows]
        heights = [max(52, 12 + 20 * len(ls)) for ls in lines]
        notes = [(n, self.renderer.wrap_text(t, w - tx - 28, size="small")) for n, t in map(mythic.words_of, affixes)]
        nh = (34 + sum(max(1, len(ls)) * 19 + 5 for _n, ls in notes)) if notes else 0
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))
        box = pygame.Rect(0, 0, w, 78 + sum(heights) + 10 * len(rows) + nh + 62)
        box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        kit.panel(screen, box, "case", .42, clasp=False)
        self.renderer.draw_text(screen, zone, (box.x + 26, box.y + 20), color=(240, 210, 150), size="large")
        self.heroic_door_rects = []
        colors = {"normal": (45, 60, 80), "heroic": (110, 60, 30), "mythic": (34, 92, 52), "timewalk": (40, 80, 120)}
        y = box.y + 72
        for (pick, label, _t, on), ls, h in zip(rows, lines, heights):
            r = pygame.Rect(box.x + 24, y + (h - 44) // 2, 176, 44)
            if pick == "mythic" and on and len(keys) > 1:           # two small ones either side: an easier key, a harder key
                for by, bx, sign in ((-1, r.x, "-"), (1, r.right - 26, "+")):
                    b = pygame.Rect(bx, r.y, 26, 44)
                    can = keys[0] <= key + by <= keys[-1]
                    self.renderer.draw_button(screen, b, sign, color=colors[pick] if can else (46, 46, 54))
                    if can:
                        self.heroic_door_rects.append((b, ("key", by)))
                r = pygame.Rect(r.x + 28, r.y, 120, 44)
            self.renderer.draw_button(screen, r, label, color=colors[pick] if on else (46, 46, 54))
            if on:
                self.heroic_door_rects.append((r, pick))
            ty = y + (h - 20 * len(ls)) // 2
            for ln in ls:
                self.renderer.draw_text(screen, ln, (box.x + tx, ty), size="small", color=(215, 215, 220) if on else (150, 150, 158))
                ty += 20
            y += h + 10
        if notes:
            self.renderer.draw_text(screen, "On every mythic until the next market day", (box.x + 26, y + 4), size="small", color=(200, 170, 100))
            y += 30
            for name, ls in notes:
                self.renderer.draw_text(screen, name, (box.x + 26, y), size="small", color=(130, 220, 140))
                for ln in ls:
                    self.renderer.draw_text(screen, ln, (box.x + tx, y), size="small", color=(190, 190, 198))
                    y += 19
                y += 5
        stay = pygame.Rect(0, 0, 150, 38)
        stay.midbottom = (box.centerx, box.bottom - 16)
        self.renderer.draw_button(screen, stay, "Stay out (Esc)")
        self.heroic_door_rects.append((stay, None))

    # ------------------------------------------------------------------ inside your town's buildings (world/town/interiors.py)
    def _try_enter_building(self):
        """Walking up into a finished building's door from its doorstep takes you inside."""
        if not self._in_my_town():
            return False
        from world.town import interiors as I
        from world.town.town_map import to_world
        from world import town
        t = town.get_town()
        rec = I.door_rec(t, *to_world(*self.zone_manager.get_player_pos()))
        if rec is None:
            return False
        tm = I.install(self.zone_manager, rec, t)
        self._release_movement_keys()
        self.zone_manager.transition_to_zone(tm.name, *tm.arrival, via_portal=False)
        return True

    def _try_leave_building(self):
        """Walking down through the doorway takes you back out onto the doorstep."""
        z = self.zone_manager.current_zone
        if not getattr(z, "is_town_interior", False):
            return False
        x, y = self.zone_manager.get_player_pos()
        if (x, y + 1) not in z.exit_tiles and (x, y) not in z.exit_tiles:
            return False
        from world import town
        from world.town import interiors as I
        from world.town.settlers import door
        from world.town.town_map import to_map
        rec = I.rec_of(z.interior_uid)
        if self.zone_manager.get_zone_by_name(town.TOWN_ZONE) is None:
            town.install(self.zone_manager)
        wx, wy = door(rec) if rec else town.get_town().waystone_at()
        self._release_movement_keys()
        self.zone_manager.transition_to_zone(town.TOWN_ZONE, *to_map(wx, wy), via_portal=False)
        return True

    def _take_stairs(self):
        """Stepping onto the tile in front of the stairs takes you up, or back down."""
        z = self.zone_manager.current_zone
        if not getattr(z, "is_town_interior", False) or not getattr(z, "stairs_tile", None):
            return False
        if tuple(self.zone_manager.get_player_pos()) != tuple(z.stairs_tile):
            return False
        from world.town import interiors as I
        rec = I.rec_of(z.interior_uid)
        if rec is None:
            return False
        to = 0 if getattr(z, "floor", 0) else 1
        tm = I.install(self.zone_manager, rec, floor=to)
        self._release_movement_keys()
        self.zone_manager.transition_to_zone(tm.name, *I.stairs_arrival(rec, to), via_portal=False)
        return True

    def _open_interior_build(self):
        z = self.zone_manager.current_zone
        from world.town import interiors as I
        rec = I.rec_of(getattr(z, "interior_uid", None))
        if rec is None:
            return
        from ui.town_interior_build import InteriorBuild
        self.build_mode = InteriorBuild(self, rec, getattr(z, "floor", 0))

    # ------------------------------------------------------------------ the festival games (world/town/games.py)
    def _in_my_town(self):
        z = self.zone_manager.current_zone
        return z is not None and getattr(z, "is_player_town", False)

    def _unmapped_cursed(self, cid):
        """True while a run of the Unmapped carries this curse and you're inside it."""
        try:
            from world.unmapped import UNMAPPED_ZONE
            from world.unmapped.run import current
            run = current()
            return run is not None and cid in run.curses and \
                getattr(self.zone_manager.current_zone, "name", None) == UNMAPPED_ZONE
        except Exception:                   # noqa: BLE001
            return False

    def _unmapped_way_on(self):
        """The gate at the end of a depth: shut while its boss stands, the doors on once it's down."""
        from world.unmapped import run as R
        run = R.current()
        if run is None:
            return
        if self._coop_um_blocked():
            return
        if run.boss_alive(self.zone_manager):
            self._notify(f"The gate won't open while {run.boss} still stands.", color=(220, 180, 160))
            return
        said = run.clear()
        if not run.doors:
            run.roll_doors()
        if run.curse_offer:
            from ui.unmapped_panel import CursePanel
            self.unmapped_panel = CursePanel(self.renderer, run, said)
            return
        from ui.unmapped_panel import DoorsPanel
        self.unmapped_panel = DoorsPanel(self.renderer, run, said)

    def _unmapped_event(self):
        """A shrine or event along the depth."""
        from world.unmapped import run as R
        run = R.current()
        if run is None or not run.event or run.event["done"]:
            return
        if self._coop_um_blocked():
            return
        from ui.unmapped_panel import EventPanel
        self.unmapped_panel = EventPanel(self.renderer, run)

    def _unmapped_fight(self, monsters):
        self.state_manager.current_enemy = monsters[0]
        self.state_manager.current_enemies = monsters
        self.state_manager.transition_to(GameState.COMBAT)

    def _unmapped_chest(self):
        """The chest at the end of a depth: shut while the boss stands, then open, look first, or leave it."""
        from world.unmapped import run as R
        run = R.current()
        if run is None or not run.chest or run.chest["opened"]:
            return
        if self._coop_um_blocked():
            return
        if run.boss_alive(self.zone_manager):
            self._notify(f"The lid won't lift while {run.boss} still stands.", color=(220, 180, 160))
            return
        from ui.unmapped_panel import ChestPanel
        self.unmapped_panel = ChestPanel(self.renderer, run)

    def _unmapped_choice(self, panel):
        """What was picked on the gate's screen, the doors or a chest."""
        from world.unmapped import run as R
        from ui.unmapped_panel import ChestPanel, CursePanel, DoorsPanel, EventPanel
        if isinstance(panel, EventPanel):
            if panel.choice:
                lines, fight = panel.run.resolve_event(panel.choice)
                if lines:
                    self._notify(" ".join(lines), color=(240, 215, 150), duration=7.0)
                if fight:
                    self._unmapped_fight(fight)
            return
        if isinstance(panel, CursePanel):
            run = panel.run
            if panel.choice and panel.choice != "none":
                run.take_curse(panel.choice)
            run.curse_offer = None
            self.unmapped_panel = DoorsPanel(self.renderer, run, panel.said)
            return
        if isinstance(panel, ChestPanel):
            if panel.choice == "open":
                what, got = panel.run.open_chest(self.zone_manager)
                if what == "mimic":
                    self._notify("The chest opens its mouth.", color=(235, 150, 130), duration=3.0)
                    self._unmapped_fight(got)
                elif got:
                    self._notify(" ".join(got), color=(240, 215, 150), duration=6.0)
            return
        from world.unmapped.clips import place_name as _um_place
        from ui.unmapped_panel import GatePanel
        if isinstance(panel, GatePanel):
            if panel.choice is not None:
                got = R.start(self.zone_manager, self.state_manager.player, panel.choice,
                              affixes=getattr(panel, "affixes", None), party=self.state_manager.get_party())
                if got is None:
                    self._notify("The gate won't open. There's nowhere for it to go.", color=(220, 180, 160))
                else:
                    self._notify(f"Depth {got.depth}. This was part of {_um_place(got.clip)} once.",
                                 color=(210, 190, 255), duration=4.0)
                    # a group leader's run: the group's asked to come (coop/unmapped.py)
                    try:
                        from coop.unmapped import get_group_runs
                        get_group_runs().begin(got)
                    except Exception as exc:                    # noqa: BLE001
                        print(f"co-op group run: {exc}")
            return
        if panel.choice == "leave":
            R.leave(self.zone_manager)
        elif isinstance(panel.choice, int):
            run = R.current()
            if R.go_on(self.zone_manager, panel.choice):
                self._notify(f"Depth {run.depth}. This was part of {_um_place(run.clip)} once.",
                             color=(210, 190, 255), duration=4.0)

    def _use_house_room(self, npc):
        """A room in your own house (world/town/house.py): stand in front of its piece and press Space."""
        from world.town import house as Hs
        role, piece = npc.house_room, npc.house_piece
        sm = self.state_manager
        if role == "bedroom":
            self._notify(Hs.sleep(sm.get_party(), extra=[sm.player]), color=(220, 210, 170), duration=4.0)
        elif role == "cellar":
            sm.transition_to(GameState.BANK, current_banker=_CellarKeeper())
        elif role in ("kitchen", "workshop"):
            prof = sm.states.get(GameState.PROFESSIONS)
            if prof is not None:
                prof.set_subject(None, return_state=GameState.OVERWORLD)
                tab = ("cooking" if role == "kitchen" else "smelting" if piece in Hs.FORGE
                       else "sawmill" if piece in Hs.SAWMILL else Hs.TRADE_TAB.get(piece))
                if tab:
                    prof.active_tab = tab
            sm.transition_to(GameState.PROFESSIONS)
        elif role in ("trophy hall", "wardrobe", "stable yard"):
            col = sm.states.get(GameState.COLLECTION)
            if col is not None:
                col.tab = {"trophy hall": "achievement", "wardrobe": "form", "stable yard": "mount"}[role]
                col.scroll = 0
            sm.transition_to(GameState.COLLECTION)
        elif role == "study":
            sm.transition_to(GameState.MAIL)
        elif role == "library":
            sm.transition_to(GameState.ATLAS)

    def _start_town_game(self, game):
        from world.town import games as G
        if G.game_tonight() != game:
            self._notify("The game's packed up for the night.", color=(225, 215, 190))
            return
        if G.record(game):
            self._notify("You've had your go at this one this year. Come back next year and try again.",
                         color=(225, 215, 190), duration=4.0)
            return
        self._release_movement_keys()
        if game == "race":
            from world.travel_manager import get_travel_manager
            start = self.zone_manager.get_player_pos()
            self._notify(G.start_race(self.zone_manager.current_zone, tuple(start),
                                      mounted=bool(get_travel_manager().mounted)), color=(240, 215, 160),
                         duration=4.0)
            return
        from ui.town_games import ArcheryGame, CookingGame
        hero = self.state_manager.player
        self.town_game = (ArcheryGame if game == "archery" else CookingGame)(self.renderer, hero)

    def _tick_town_games(self, dt):
        """The footrace's clock and ribbons, and picking up lanterns on Lantern Night."""
        try:
            from world.town import games as G
            here = self._in_my_town()      # your town, or a friend's (co-op: no prize there, bragging only)
            pos = tuple(self.zone_manager.get_player_pos())
            from world.travel_manager import get_travel_manager
            said = G.race_tick(dt, pos, here, mounted=bool(get_travel_manager().mounted))
            if not said and here:
                said = G.lantern_tick(self.zone_manager.current_zone, pos)
            if said:
                self._notify(said, color=(240, 215, 160), duration=5.0)
        except Exception:          # noqa: BLE001 - a game never stops the overworld
            pass

    def _tick_achievements(self, dt):
        """Earn any achievement that's now done (world/achievements.py), and say so. Four times a second, a slice of
        the list, two milliseconds at most (A.check_step), so a lap takes about a second; a whole pass used to land in
        one frame every four seconds."""
        self._ach_t = getattr(self, "_ach_t", 0.0) + dt
        if self._ach_t < 0.25:
            return
        self._ach_t = 0.0
        from world import challenges
        party = self.state_manager.get_party()
        said = challenges.tick(party)
        from world import world_buff
        week = world_buff.fresh(party) if party is not None else None
        if week:
            self._notify(week, color=(240, 215, 160), duration=7.0)
        if said:
            self._notify(" ".join(said[:2]), color=(240, 200, 150), duration=6.0)
        if party is not None and party.player.level == 1 and self.__dict__.pop("offer_challenges", False):
            self.difficulty_open, self.difficulty_tab = True, "vows"        # a new climb: Atlas's "Begin Again" sets it
        try:
            from world import achievements as A
            new = A.check_step(self.state_manager.player, self.state_manager.get_party())
            if new:
                self._notify(" ".join(A.earned_line(a) for a in new[:2]) +
                             (f" And {len(new) - 2} more." if len(new) > 2 else ""), color=(240, 215, 160),
                             duration=6.0)
        except Exception:          # noqa: BLE001 - achievements never stop the game
            pass

    def _render_race_clock(self, screen):
        from world.town import games as G
        v = G.race_view()
        if not v:
            return
        ribbons, nxt, _start, secs = v
        left = len(ribbons) - nxt
        text = (f"Footrace: {secs:0.1f}s   " +
                (f"Ribbon {nxt + 1} of {len(ribbons)}" if left > 0 else "Back to the start!"))
        w = 360
        rect = pygame.Rect(420 - w // 2, 82, w, 34)       # under the zone's name, over the middle of the view
        self.renderer.draw_rect(screen, rect, (24, 24, 30))
        self.renderer.draw_rect(screen, rect, (200, 170, 100), fill=False)
        self.renderer.draw_text(screen, text, (rect.x + 14, rect.y + 7), color=(240, 215, 160))

    # ------------------------------------------------------------------ your town (world/town)
    def _use_waystone(self, stone):
        """A capital's waystone takes you to your town (founding it the first time); the town's takes you back."""
        from world import town
        t = town.get_town()
        zm = self.zone_manager
        if stone.town_waystone == "home":
            from world.town.visit import leave as _leave_visit
            from world.town.state import visiting as _visiting
            back = None
            if _visiting() is not None:
                back = _leave_visit(zm)            # a friend's waystone sends you back where you came from
            back = back or t.return_to or ("Orgrimmar",) + town.CAPITAL_WAYSTONES["Orgrimmar"]
            zone, x, y = back
            zm.transition_to_zone(zone, x, y + 1, via_portal=False)
            self._notify(f"The waystone takes you back to {zone}.", (225, 205, 150))
            return
        # friends in the co-op game: the stone asks which town (yours, or one of theirs)
        if not getattr(self, "_waystone_chosen", False):
            try:
                from coop.towns import get_towns
                friends = get_towns().friends()
            except Exception:                      # noqa: BLE001
                friends = []
            if friends:
                self.waystone_menu = stone
                return
        self._waystone_chosen = False
        if not t.deed:
            self._notify("A cold waystone. It doesn't answer you.", (180, 180, 180))
            return
        t.return_to = (zm.current_zone.name, stone.x, stone.y)
        if not t.founded:
            self.biome_picker = BiomePickerFor(self)
            return
        self._go_to_town()

    # ------------------------------------------------------------------ a friend's town (co-op, world/town/visit.py)
    def _waystone_pick(self, pick):
        stone, self.waystone_menu = self.waystone_menu, None
        if pick is None or stone is None:
            return
        if pick == "home":
            self._waystone_chosen = True           # straight through to your own town (or founding it)
            self._use_waystone(stone)
            return
        from coop.towns import get_towns
        towns = get_towns()
        if towns.ask(pick):
            self._waystone_from = (self.zone_manager.current_zone.name, stone.x, stone.y)
            p = towns.co.peers.get(pick)
            self._notify(f"You put your hand on the waystone and think of {p.name if p else 'your friend'}'s town.",
                         (225, 205, 150), duration=4.0)
        elif towns.note:
            self._notify(towns.note, (240, 170, 120))
            towns.note = None

    def _render_waystone_menu(self, screen):
        """Your town or a friend's, at a capital's waystone: the heroic door's box and buttons."""
        from world import town
        from coop.towns import get_towns
        friends = get_towns().friends()
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))
        t = town.get_town()
        rows = (["home"] if t.deed else []) + [p.id for p in friends[:8]]
        box = pygame.Rect(0, 0, 560, 150 + 52 * len(rows))
        box.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.renderer.draw_rect(screen, box, (25, 25, 30))
        self.renderer.draw_rect(screen, box, (200, 150, 70), fill=False)
        self.renderer.draw_text(screen, "The Waystone", (box.x + 24, box.y + 16), color=(240, 210, 150), size="large")
        self.renderer.draw_text(screen, "It's warm under your hand. Where do you want to go?",
                                (box.x + 24, box.y + 60), color=(210, 210, 210))
        self.waystone_rects = []
        y = box.y + 96
        for i, pick in enumerate(rows):
            r = pygame.Rect(box.x + 24, y, box.width - 48, 44)
            if pick == "home":
                label = (f"{t.name} (your town)" if t.founded else "Your own land") + f"  ({i + 1})"
                color = (110, 85, 40)
            else:
                p = get_towns().co.peers.get(pick)
                label = f"{p.name}'s town  ({i + 1})" if p else "A friend's town"
                color = (45, 60, 80)
            self.renderer.draw_button(screen, r, label, color=color)
            self.waystone_rects.append((r, pick))
            y += 52
        stay = pygame.Rect(0, 0, 140, 36)
        stay.midbottom = (box.centerx, box.bottom - 14)
        self.renderer.draw_button(screen, stay, "Stay (Esc)")
        self.waystone_rects.append((stay, None))

    def _tick_town_visit(self):
        """A friend's town arriving (you asked at a waystone), a line about it, or the owner leaving the game."""
        try:
            from coop.towns import get_towns
            towns = get_towns()
        except Exception:                          # noqa: BLE001
            return
        if towns.note:
            self._notify(towns.note, (240, 170, 120), duration=4.0)
            towns.note = None
        from world.town.state import visiting
        if towns.ready and self.state_manager.current_state == GameState.OVERWORLD:
            r, towns.ready = towns.ready, None
            self._arrive_in_friends_town(r)
        if visiting() is not None and towns.check_owner():
            who, towns.sent_home = towns.sent_home, None
            from world.town.visit import leave as _leave_visit
            zm = self.zone_manager
            back = _leave_visit(zm)
            if back:
                self._release_movement_keys()
                zm.transition_to_zone(back[0], int(back[1]), int(back[2]) + 1, via_portal=False)
            self._notify(f"{who} has left the game, so the waystone brings you back to "
                         f"{back[0] if back else 'where you were'}.", (225, 205, 150), duration=5.0)
        elif visiting() is None and towns.sent_home:
            towns.sent_home = None

    def _arrive_in_friends_town(self, r):
        from world.town.visit import arrive
        zm = self.zone_manager
        back = getattr(self, "_waystone_from", None) or (zm.current_zone.name, int(zm.player_x), int(zm.player_y))
        at = arrive(zm, r["data"], r["owner"], r["pid"], r["clock"], back)
        if at is None:
            self._notify(f"{r['owner']}'s town didn't come through. Try again in a moment.", (240, 170, 120))
            return
        self._release_movement_keys()
        from world.town import TOWN_ZONE, get_town
        zm.transition_to_zone(TOWN_ZONE, at[0], at[1], via_portal=False)
        self._notify(f"Welcome to {get_town().name}, {r['owner']}'s town. Their waystone will take you back.",
                     (225, 205, 150), duration=5.0)

    def _found_town(self, biome_id, name=None):
        from world import town
        if name:
            town.get_town().name = name
        town.get_town().found(biome_id)
        town.install(self.zone_manager)
        from world.town.intro import refresh_quests
        refresh_quests()
        self._go_to_town()
        self._notify(f"You've claimed your land and called it {town.get_town().name}. Your first tent is up.",
                     (225, 205, 150), duration=4.0)

    def _go_to_town(self):
        from world import town
        if self.zone_manager.get_zone_by_name(town.TOWN_ZONE) is None:
            town.install(self.zone_manager)
        town.tick(self.zone_manager)
        x, y = town.arrival_tile()
        self.zone_manager.transition_to_zone(town.TOWN_ZONE, x, y, via_portal=False)
        news = town.take_news()
        self._notify(" ".join(news[-2:]) if news else "This is your land. Press Z to build.", (225, 205, 150), duration=5.0)

    def _teleport_to(self, dest):
        """Put the party in front of that town's innkeeper. A teleport, not a walk through a door
        (via_portal=False), and it goes through transition_to_zone's own nearest-walkable net."""
        self.teleport_menu_open = False
        self._cast = None
        from world.zone_gates import refusal
        turned_away = refusal(dest["zone"], self.state_manager.player)
        if turned_away:
            self._notify(turned_away, (240, 170, 120), duration=4.0)
            return
        self.zone_manager.transition_to_zone(dest["zone"], dest["x"], dest["y"], via_portal=False)
        self._notify(f"Teleported to {dest['label']}.", (140, 210, 230))

    def _render_teleport_menu(self, screen):
        """Every town with an inn, in two columns by continent. Click one to go; Esc or Close to
        stay where you are."""
        from world.fast_travel import destinations, CONTINENT_TITLES
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 190))
        screen.blit(overlay, (0, 0))

        dests = destinations(self.zone_manager)
        groups = {}
        for d in dests:
            groups.setdefault(d["continent"], []).append(d)
        rows = max((len(v) for v in groups.values()), default=1)
        row_h, gap = 30, 6
        # columns narrow to fit the screen once there are five of them (the sea's towns, 10 Dec 2026)
        col_w = max(180, min(300, (SCREEN_WIDTH - 72) // max(1, len(groups)) - 24))
        step = row_h + gap
        # As many rows as fit on the screen; the rest scroll.
        visible = max(1, min(rows, (SCREEN_HEIGHT - 16 - 96 - 60) // step))
        self.teleport_max_scroll = max(0, rows - visible)
        self.teleport_scroll = max(0, min(self.teleport_scroll, self.teleport_max_scroll))
        bar_room = 24 if self.teleport_max_scroll else 0
        box_w = len(groups) * (col_w + 24) + 24 + bar_room
        box_h = 96 + visible * step + 60
        box = pygame.Rect((SCREEN_WIDTH - box_w) // 2, max(8, (SCREEN_HEIGHT - box_h) // 2), box_w, box_h)
        self.renderer.draw_rect(screen, box, (25, 25, 30))
        self.renderer.draw_rect(screen, box, (130, 110, 180), fill=False)
        self.renderer.draw_text(screen, "Teleport to a town", (box.x + 24, box.y + 14),
                                color=(210, 195, 240), size="large")

        here = self.zone_manager.current_zone.name if self.zone_manager.current_zone else None
        self.teleport_rects = []
        list_top = box.y + 90
        for c, (continent, towns) in enumerate(groups.items()):
            x = box.x + 24 + c * (col_w + 24)
            self.renderer.draw_text(screen, CONTINENT_TITLES.get(continent, continent),
                                    (x, box.y + 60), color=(200, 200, 100))
            for i, d in enumerate(towns[self.teleport_scroll:self.teleport_scroll + visible]):
                rect = pygame.Rect(x, list_top + i * step, col_w, row_h)
                colour = (60, 90, 60) if d["zone"] == here else (45, 45, 70)
                self.renderer.draw_button(screen, rect, d["label"], color=colour)
                self.teleport_rects.append((rect, d))
        track = pygame.Rect(box.right - 20, list_top, 10, visible * step - gap)
        self.teleport_bar.draw(screen, track, self.teleport_scroll, self.teleport_max_scroll, visible)
        self.teleport_close_rect = pygame.Rect(0, 0, 140, 36)
        self.teleport_close_rect.midbottom = (box.centerx, box.bottom - 14)
        self.renderer.draw_button(screen, self.teleport_close_rect, "Close")


def BiomePickerFor(screen):
    """The founding choice, knowing how deep this character has been in the Unmapped (for the strange biomes)."""
    from ui.town_founding import BiomePicker
    try:
        from world.unmapped.run import records as _um
        best = int(_um()["best"].get("60", 0))
    except Exception:          # noqa: BLE001
        best = 0
    return BiomePicker(screen.renderer, best_depth_60=best)


class _CellarKeeper:
    """Who the bank screen is opened by when it's your own cellar (world/town/house.py): it shows the cellar's tabs."""
    name = "Your Cellar"
    greeting = "Your cellar, where your things keep safe at home."
    cellar = True
