"""
Character sheet screen. Stats, leveling, prestige only - WoW-style split
from equipment per Kyle: this screen used to also embed a full equipment
grid + backpack (merged in from InventoryScreen's slot grid), which made
it and InventoryScreen (the "B: Bags" screen) near-duplicates of each
other. Equipment now lives ONLY in InventoryScreen; this screen's "Gear"
button opens that screen the same way PartyScreen's Gear button already
does (InventoryScreen.set_subject() + transition, return_state brings you
back here instead of the overworld).

The hotbar editor that used to live at the bottom of this screen has been
removed - the Skills screen (GameState.SKILLS) already has a full ability
book + hotbar editor and having two places to do the same thing was the
redundancy called out directly in the mockup notes ("This is not needed!
Since we have the Skills Tab!").
"""
import pygame
from config import SCREEN_WIDTH, SCREEN_HEIGHT, BUTTON_WIDTH, BUTTON_HEIGHT, BUTTON_PADDING
from config import COLOR_WHITE, COLOR_DARK_GRAY, COLOR_GOLD, COLOR_LIGHT_GRAY, get_exp_needed_for_level, PRESTIGE_LEVEL
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui import backdrops as _bd
from ui import theme as _bd_theme


#: THREE-COLUMN LAYOUT, defined once. __init__ places buttons against these
#: and render() draws against these; when the two worked it out separately the
#: prestige button ended up on top of the middle column.
COL_W = 280
COL_LEFT_X = 20
COL_MID_X = COL_LEFT_X + COL_W + 30      # 330
COL_RIGHT_X = COL_MID_X + COL_W + 30     # 640

#: Prestige sits under the right column's identity block, with a gap. Not
#: bottom-anchored: the sheet's bottom edge belongs to the middle column's
#: stat list, which already runs the full height.
PRESTIGE_LABEL_Y = 196
PRESTIGE_Y = 222
#: the can and can't equip lists, under the companion button
CAN_EQUIP_Y = 372


class CharacterSheetScreen(BaseScreen):
    """Character sheet: stats, leveling, prestige. Equipment lives in
    InventoryScreen (GameState.INVENTORY) - see module docstring."""

    def __init__(self, state_manager):
        super().__init__(state_manager)

        # Buttons
        self.close_button = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 50)
        self.skills_button = pygame.Rect(SCREEN_WIDTH - 240, 20, 110, 50)
        self.talents_button = pygame.Rect(SCREEN_WIDTH - 370, 20, 110, 50)
        self.gear_button = pygame.Rect(SCREEN_WIDTH - 500, 20, 110, 50)
        # TOTEMS for a Shaman, PETS for a class with pets (Kyle, 30 Nov 2026: "We should have a totem loadout screen
        # and pet screen in our UI. I had literally no idea"; "At least in the character profile"). Both screens were
        # reachable only by the overworld's G key, with nothing on screen to say so.
        self.companion_button = pygame.Rect(COL_RIGHT_X, PRESTIGE_Y + 70, 200, 50)
        # In the RIGHT column, not at screen centre.
        #
        # This was pygame.Rect(SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT - 80, ...),
        # which is 540..740 on a 1280 screen - straight through the middle
        # column (330..610), so the button and its label were drawn over
        # "Hit (Off Hand)" and "Hit (Ranged)" while the whole right-hand side
        # sat empty (Kyle's screenshot). Centre-of-screen is not a position in
        # a three-column layout; it is whatever column happens to be there.
        #
        # The column maths now lives in COL_* at module scope so this and
        # render() read the SAME numbers. They were computed independently
        # before, which is how they disagreed.
        self.prestige_button = pygame.Rect(COL_RIGHT_X, PRESTIGE_Y, 200, 50)

        self.core_stat_rects = []      # (stat_name, rect), for the hover tooltip
        #: LOOK ONLY: a co-op friend's characters on this same sheet (ui/coop_view.py). Kyle, 19 Dec 2026: "same
        #: screens, same style...dont reinvent the wheel." Gear opens their Gear screen, Compare their achievements
        #: and collection against yours, and a button for each of their party shows that one's sheet. Nothing here
        #: can change anything: Skills, Talents, Prestige and the loadouts aren't offered.
        self.view_only = False
        self.member_rects = []         # (rect, character) for the look-only party buttons

    def _view_event(self, event):
        sm = self.state_manager
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            sm.transition_to(GameState.OVERWORLD)
        elif event.type == pygame.MOUSEBUTTONDOWN and getattr(event, "button", 1) == 1:
            pos = event.pos
            if self.close_button.collidepoint(pos):
                sm.transition_to(GameState.OVERWORLD)
            elif self.gear_button.collidepoint(pos):
                inventory = sm.states.get(GameState.INVENTORY)
                if inventory is not None:
                    inventory.set_subject(sm.player, return_state=GameState.CHARACTER_SHEET)
                    sm.transition_to(GameState.INVENTORY)
            elif self.skills_button.collidepoint(pos):
                sm.compare()
            else:
                for rect, member in self.member_rects:
                    if rect.collidepoint(pos):
                        sm.show(member)

    def handle_event(self, event):
        """Handle button clicks and ESC."""
        if self.view_only:
            self._view_event(event)
            return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.state_manager.transition_to(GameState.OVERWORLD)
                return

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            player = self.state_manager.player

            if self.close_button.collidepoint(mouse_pos):
                self.state_manager.transition_to(GameState.OVERWORLD)
                return

            if self.skills_button.collidepoint(mouse_pos):
                self.state_manager.transition_to(GameState.SKILLS)
                return

            if self.talents_button.collidepoint(mouse_pos):
                # Set player and open talents screen
                talent_screen = self.state_manager.states[GameState.TALENTS]
                talent_screen.character = player
                # Default to first tree if available
                if player.talent_trees:
                    first_tree_id = list(player.talent_trees.keys())[0]
                    talent_screen.set_current_tree(first_tree_id)
                self.state_manager.transition_to(GameState.TALENTS)
                return

            if self.gear_button.collidepoint(mouse_pos):
                # Same handoff pattern PartyScreen's Gear button uses -
                # set_subject() to the player, return here on Close instead
                # of the overworld default.
                inventory = self.state_manager.states.get(GameState.INVENTORY)
                if inventory is not None:
                    inventory.set_subject(player, return_state=GameState.CHARACTER_SHEET)
                    self.state_manager.transition_to(GameState.INVENTORY)
                return

            if self.companion_button.collidepoint(mouse_pos):
                state = self._companion_state(player)
                if state is not None:
                    screen_ = self.state_manager.states[state]
                    screen_.character = player
                    screen_.return_state = GameState.CHARACTER_SHEET
                    self.state_manager.transition_to(state)
                return

            if self.prestige_button.collidepoint(mouse_pos):
                if player.prestige():
                    print(f"Prestige! Now level {player.prestige_level}, back to level 1")
                    # back at 1 inside a level-gated zone (Mulgore is 60): put outside its front door
                    from world.zone_gates import refusal, fallback_for
                    zm = self.state_manager._live_zone_manager()
                    here = zm.current_zone.name if zm and zm.current_zone else None
                    if here and refusal(here, player) and fallback_for(here):
                        zm.transition_to_zone(*fallback_for(here), via_portal=False)
                return

    def render(self, screen):
        """Draw character sheet."""
        _bd.fill(screen, "menu_armoury", _bd_theme.SCREEN_BG)
        player = self.state_manager.player
        stats = player.get_stat_sheet()

        # Three-column layout: identity/core/defense (left), resistances/
        # offense/procs (middle), portrait (right). Was one long left-hand
        # stack that clipped off the bottom of a 720px-tall screen once
        # RESISTANCES was added (Kyle's screenshot) - a real content-growth
        # problem, not a one-off bug, so this splits into columns instead
        # of just shaving pixels off row spacing.
        col_w, left_x = COL_W, COL_LEFT_X
        mid_x, right_x = COL_MID_X, COL_RIGHT_X

        self._draw_panel_bg(screen, left_x, 20, col_w, SCREEN_HEIGHT - 40)
        self._draw_panel_bg(screen, mid_x, 20, col_w, SCREEN_HEIGHT - 40)

        # ===== LEFT COLUMN: identity, core stats, defense =====
        y_pos = 36

        self.renderer.draw_text(screen, "CHARACTER SHEET", (left_x, 20), size="large")
        y_pos = 76

        self.renderer.draw_text(screen, f"{stats['name']}", (left_x, y_pos))
        y_pos += 30
        self.renderer.draw_text(screen, f"Class: {stats['class']}", (left_x, y_pos))
        y_pos += 25
        self.renderer.draw_text(screen, f"Level: {stats['level']} (Prestige: {stats['prestige']})", (left_x, y_pos))
        y_pos += 25

        # Experience bar - label stacked above the bar rather than beside it
        # (the old side-by-side layout assumed a wide single-column sheet;
        # at the new 280px column width there's no room next to the bar
        # without it overlapping the panel edge or the row above).
        exp_needed = get_exp_needed_for_level(stats['level'])  # Single source of truth (config.py)
        self.renderer.draw_text(screen, f"EXP: {stats['experience']}/{exp_needed}", (left_x, y_pos))
        y_pos += 22
        self.renderer.draw_health_bar(screen, (left_x, y_pos), stats['experience'], exp_needed, width=col_w)
        y_pos += 40

        # Core Stats
        self.renderer.draw_text(screen, "CORE STATS", (left_x, y_pos), color=COLOR_GOLD)
        y_pos += 30

        # Rects are recorded each frame so hovering a core stat can show what
        # that stat actually feeds into (see _draw_stat_tooltip).
        self.core_stat_rects = []
        for stat_name, value in stats['core_stats'].items():
            base_value = stats['base_stats'][stat_name]
            gear_bonus = value - base_value
            if gear_bonus > 0:
                self.renderer.draw_text(screen, f"{stat_name.capitalize()}: {int(value)} (+{int(gear_bonus)} gear)", (left_x, y_pos), color=(120, 220, 120))
            else:
                self.renderer.draw_text(screen, f"{stat_name.capitalize()}: {int(value)}", (left_x, y_pos))
            self.core_stat_rects.append((stat_name, pygame.Rect(left_x, y_pos - 2, 260, 24)))
            y_pos += 22

        y_pos += 15

        # Defense Stats
        self.renderer.draw_text(screen, "DEFENSE", (left_x, y_pos), color=COLOR_GOLD)
        y_pos += 28

        def_stats = stats['defense']
        # Hoisted: the left column's avoidance rows need it, and it used to be
        # bound further down in the middle-column section.
        derived = stats['derived_stats']
        self.renderer.draw_text(screen, f"Health: {def_stats['health']}/{def_stats['health_max']}", (left_x, y_pos))
        y_pos += 22
        self.renderer.draw_health_bar(screen, (left_x, y_pos), def_stats['health'], def_stats['health_max'], width=200)
        y_pos += 28

        # Resource bar - driven by CLASS_RESOURCE_MAP (combat/abilities.py),
        # same fix as combat_screen.py's resource bar. See that file for the
        # full explanation of why the old hardcoded per-class checks broke
        # once the roster expanded past the original 4 launch classes.
        from combat.abilities import get_class_resource, ResourceType
        resource = get_class_resource(player.char_class)

        if resource == ResourceType.MANA:
            self.renderer.draw_text(screen, f"Mana: {def_stats['mana']}/{def_stats['mana_max']}", (left_x, y_pos))
            y_pos += 22
            self.renderer.draw_health_bar(screen, (left_x, y_pos), def_stats['mana'], def_stats['mana_max'], width=200, height=15, bar_color=(50, 150, 220))
            y_pos += 28
        elif resource == ResourceType.RAGE:
            self.renderer.draw_text(screen, f"Rage: {player.display_rage}/{round(player.max_rage)}", (left_x, y_pos))
            y_pos += 22
            self.renderer.draw_health_bar(screen, (left_x, y_pos), player.current_rage, player.max_rage, width=200, height=15, bar_color=(220, 50, 50))
            y_pos += 28
        elif resource == ResourceType.ENERGY:
            self.renderer.draw_text(screen, f"Energy: {player.display_energy}/{round(player.max_energy)}", (left_x, y_pos))
            y_pos += 22
            self.renderer.draw_health_bar(screen, (left_x, y_pos), player.current_energy, player.max_energy, width=200, height=15, bar_color=(220, 220, 50))
            y_pos += 28

        # Show the actual mitigation these ratings buy, not just the raw
        # number - armor has diminishing returns so the rating alone is
        # meaningless without the percentage next to it.
        self.renderer.draw_text(
            screen,
            f"Armor: {def_stats['armor']}  ({player.get_physical_reduction_percent():.1f}% phys)",
            (left_x, y_pos))
        y_pos += 22
        self.renderer.draw_text(
            screen,
            f"Magic Resistance: {def_stats['magic_resistance']}  ({player.get_magic_reduction_percent():.1f}% magic)",
            (left_x, y_pos))
        y_pos += 22

        # AVOIDANCE LIVES WITH DEFENSE, which is where a player looks for it.
        # These three were the tail of the middle column, below PROCS, and on a
        # 720px screen they ran past the panel: Dodge sat outside its own
        # border, Block on the very last pixel row, and Parry was off-screen
        # entirely (Kyle's screenshot). The left column's DEFENSE block had
        # ~160px of empty space under it the whole time.
        self.renderer.draw_text(screen, f"Dodge: {derived['dodge']}", (left_x, y_pos))
        y_pos += 22
        self.renderer.draw_text(screen, f"Block: {derived['block']}", (left_x, y_pos))
        y_pos += 22
        self.renderer.draw_text(screen, f"Parry: {derived['parry']}", (left_x, y_pos))
        y_pos += 28

        # MP5 AND HP5 (a friend of Kyle's, 22 Dec 2026: "I tried to find a stat for mp5 and hp5 but couldn't locate
        # them"). They were on a recruit's sheet and not on this one. By the names people look for, with what they come
        # to after Spirit and talents.
        self.renderer.draw_text(screen, "REGENERATION", (left_x, y_pos), color=COLOR_GOLD)
        y_pos += 24
        if player.mana_per_turn() > 0:
            self.renderer.draw_text(screen, f"MP5 (mana a turn): {round(player.mana_per_turn())}  "
                                            f"({round(player.mana_per_turn(casting=True))} casting)", (left_x, y_pos))
            self.core_stat_rects.append(("mana_per_turn", pygame.Rect(left_x, y_pos - 2, 260, 22)))
            y_pos += 20
        self.renderer.draw_text(screen, f"HP5 (health a turn): {round(player.hp5_total())}", (left_x, y_pos))
        self.core_stat_rects.append(("hp5", pygame.Rect(left_x, y_pos - 2, 260, 22)))

        # Real per-school resistances (Fire/Frost/Nature/Shadow/Arcane/
        # Holy - see Character.get_resistance/get_resistance_percent).
        # Always shows all 6 schools now, including zeroes (Kyle: "I still
        # would like it to show if anything is there, even a box that says
        # Shadow Resistance: 0") - reversed from the earlier nonzero-only
        # filter, which was matching real WoW's clutter-avoidance
        # convention but hid the section entirely for any character with
        # no resistance sources yet, which reads as "broken" rather than
        # "correctly empty" mid-development.
        # ===== MIDDLE COLUMN: resistances, offense, procs =====
        # Own column now (was the tail of the left stack) - a full 6-school
        # RESISTANCES block plus OFFENSIVE plus PROCS never fit under
        # CORE STATS + DEFENSE in one 720px-tall column, which is exactly
        # what pushed OFFENSIVE off-screen in Kyle's screenshot.
        mid_y = 36
        self.renderer.draw_text(screen, "COMBAT STATS", (mid_x, mid_y), size="large", font_size=26)
        mid_y += 46
        self._draw_divider(screen, mid_x, mid_y, col_w)
        mid_y += 14

        from combat.status_effects import DamageSchool
        school_labels = [
            (DamageSchool.FIRE, "Fire Resistance"),
            (DamageSchool.FROST, "Frost Resistance"),
            (DamageSchool.NATURE, "Nature Resistance"),
            (DamageSchool.SHADOW, "Shadow Resistance"),
            (DamageSchool.ARCANE, "Arcane Resistance"),
            (DamageSchool.HOLY, "Holy Resistance"),
        ]
        self.renderer.draw_text(screen, "RESISTANCES", (mid_x, mid_y), color=COLOR_GOLD)
        mid_y += 26
        for school, label in school_labels:
            value = player.get_resistance(school)
            pct = player.get_resistance_percent(school)
            # A NEGATIVE RESISTANCE IS A VULNERABILITY, and it has to read
            # as one. get_resistance_percent is signed now that resistance
            # can go below zero (Kyle, 6 Nov: "we can also have negative
            # resistances... on an ice elemental it can hit for 150"), so
            # the plain "(-50.0%)" this used to print reads as though the
            # player resists minus fifty percent rather than taking half
            # again as much damage.
            if pct < 0:
                note = f"{value}  (VULNERABLE, +{-pct:.0f}% taken)"
            else:
                note = f"{value}  ({pct:.1f}%)"
            self.renderer.draw_text(
                screen, f"{label}: {note}",
                (mid_x, mid_y), font_size=16)
            mid_y += 21
        mid_y += 10
        self._draw_divider(screen, mid_x, mid_y, col_w)
        mid_y += 20

        # Offensive stats
        self.renderer.draw_text(screen, "OFFENSIVE", (mid_x, mid_y), color=COLOR_GOLD)
        mid_y += 28

        self.renderer.draw_text(screen, f"Attack Power: {derived['attack_power']}", (mid_x, mid_y))
        mid_y += 22
        self.renderer.draw_text(screen, f"Spell Power: {derived['spell_power']}", (mid_x, mid_y))
        mid_y += 22
        self.renderer.draw_text(screen, f"Ranged Power: {derived['ranged_attack_power']}", (mid_x, mid_y))
        mid_y += 22
        self.renderer.draw_text(screen, f"Healing Power: {derived['healing_power']}", (mid_x, mid_y))
        mid_y += 24
        self._draw_divider(screen, mid_x, mid_y, col_w)
        mid_y += 20

        self.renderer.draw_text(screen, "PROCS & UTILITY", (mid_x, mid_y), color=COLOR_GOLD)
        mid_y += 28
        self.renderer.draw_text(screen, f"Crit (Phys): {derived['crit_physical']}", (mid_x, mid_y))
        mid_y += 22
        self.renderer.draw_text(screen, f"Crit (Spell): {derived['crit_spell']}", (mid_x, mid_y))
        mid_y += 22
        self.renderer.draw_text(screen, f"Haste: {derived['haste']}", (mid_x, mid_y))
        mid_y += 23
        # HIT, four ways. A dual-wielder, a caster and an archer face
        # completely different miss chances off the same hit rating, so one
        # number could not tell any of them what they needed - Kyle: "we
        # need to show hit % for spells, mainhand and offhand too. WoW has
        # this." Ranged joined them on 6 Nov: "if a hunter is using 2
        # weapons and shoots a gun, the gun should be impacted by hit chance
        # associated with the gun and not with the fact it has two weapons."
        # The off-hand figure is the WHITE swing's, and it is the only
        # attack in the game that pays the dual-wield penalty.
        # 15 Nov 2026 (Kyle): two chase stats - Hit (weapons, abilities, ranged) and Spell Hit - each against its
        # cap with any overcap shown, then every chance at your level and against a boss 3 levels up.
        for label, key in (("Hit", "hit_rating"), ("Spell Hit", "spell_hit_rating"),
                           ("Main Hand", "hit_main_hand"), ("Off Hand", "hit_off_hand"),
                           ("Abilities", "hit_ability"), ("Spells", "hit_spell"), ("Ranged", "hit_ranged")):
            self.renderer.draw_text(screen, f"{label}: {derived[key]}", (mid_x, mid_y), size="small")
            mid_y += 18
        # Shown next to Hit Rating deliberately - the two are the same kind
        # of stat on the same kind of scale (30 against 27), one per role.
        self.renderer.draw_text(
            screen, f"Spell Penetration: {derived['spell_penetration']}",
            (mid_x, mid_y), size="small")
        mid_y += 19
        self.renderer.draw_text(
            screen, f"Armor Penetration: {derived['armor_penetration']}",
            (mid_x, mid_y), size="small")
        mid_y += 19
        # EXPERTISE (Kyle, 1 Dec 2026: "theres no stat on the menu for expertise"): each point takes a percent off
        # what a monster dodges and parries, the same sum combat uses (entities/monster.expertise_of)
        from entities.monster import expertise_of
        exp = expertise_of(player)
        self.renderer.draw_text(
            screen, f"Expertise: {exp:g} (-{exp:g}% enemy dodge and parry)", (mid_x, mid_y), size="small")
        # Dodge / Block / Parry used to follow here and overflowed the panel;
        # they are now in the left column's DEFENSE block. See the note there.

        # ===== RIGHT COLUMN: identity =====
        # There was an empty 220x260 frame here labelled "Portrait WIP"
        # (Kyle: "remove WIP thing"). No portrait art exists, so the frame
        # was a box reserving space for nothing while announcing to the
        # player that the game was unfinished. Gone - the name and level now
        # start at the top of the column where the frame used to begin.
        shown = stats['name']
        if player is self.state_manager.player and not self.view_only:
            # a Collection title (world/collection.py) is the leader's alone
            try:
                from world.travel_manager import get_travel_manager
                from world.collection import titled_name
                shown = titled_name(shown, get_travel_manager().active_title)
            except Exception:
                pass
        self.renderer.draw_text(
            screen, self.renderer.truncate(shown, SCREEN_WIDTH - right_x - 20, size="large"), (right_x, 40), size="large",
            color=COLOR_GOLD)
        self.renderer.draw_text(
            screen, f"Level {stats['level']} {stats['class']}",
            (right_x, 76), color=COLOR_LIGHT_GRAY)

        # Quick equipped-item count + a nudge toward the Gear screen, so the
        # sheet still shows *something* about gear without re-embedding the
        # whole equipment grid InventoryScreen already owns.
        equipped = sum(1 for slot in player.equipment.to_dict().values() if slot)
        gear_y = 112
        self.renderer.draw_text(
            screen, f"Equipped items: {equipped}/17", (right_x, gear_y),
            color=COLOR_LIGHT_GRAY)
        self.renderer.draw_text(
            screen, "See Gear for equipment & backpack",
            (right_x, gear_y + 24), font_size=16, color=(140, 140, 160))

        self._render_can_equip(screen, player, right_x)

        if self.view_only:
            self._render_view_buttons(screen, player, right_x)
            mouse_pos = pygame.mouse.get_pos()
            self._draw_stat_tooltip(screen, player, mouse_pos)
            return

        # Prestige button - shown ONLY once eligible. The old "available at
        # Level 100" line was both wrong (the cap is PRESTIGE_LEVEL, 60) and
        # unwanted clutter on the sheet at every level below the cap.
        if player.level >= PRESTIGE_LEVEL:
            self.renderer.draw_text(
                screen, "Gain +1 Prestige Level & talent point!",
                (right_x, PRESTIGE_LABEL_Y), font_size=16, color=COLOR_LIGHT_GRAY)
            self.renderer.draw_button(
                screen, self.prestige_button, "PRESTIGE!", color=(100, 150, 100))

        # Top-right buttons
        self.renderer.draw_button(screen, self.gear_button, "Gear")
        _state = self._companion_state(player)
        if _state is not None:
            self.renderer.draw_button(screen, self.companion_button,
                                      "Totem Loadout" if _state == GameState.TOTEM else "Pets")
        self.renderer.draw_button(screen, self.skills_button, "Skills")
        self.renderer.draw_button(screen, self.talents_button, "Talents")
        self.renderer.draw_button(screen, self.close_button, "Close")

        # Core stat hover tooltip - drawn last so it sits above everything.
        mouse_pos = pygame.mouse.get_pos()
        self._draw_stat_tooltip(screen, player, mouse_pos)


    def _render_can_equip(self, screen, player, x):
        """What this class can wear and hold, and what it can't (23 Dec 2026, a player: "a listing somewhere in the character sheet that
        lists what they can/can't equip"). Asked of entities/proficiency.py, the same rules the Gear screen turns things away by."""
        from entities.proficiency import equip_lists
        can, cannot, notes = equip_lists(player)
        width, y = SCREEN_WIDTH - x - 24, CAN_EQUIP_Y
        self._draw_divider(screen, x, y - 14, width)
        for title, colour, groups in (("CAN EQUIP", (150, 215, 150), can), ("CAN'T EQUIP", (225, 140, 130), cannot)):
            self.renderer.draw_text(screen, title, (x, y), color=COLOR_GOLD)
            y += 26
            for label, names in groups:
                if not names:
                    continue
                for line in self.renderer.wrap_text(f"{label}: {', '.join(names)}", width, font_size=15):
                    self.renderer.draw_text(screen, line, (x, y), font_size=15, color=colour)
                    y += 19
            y += 8
        for note in notes:
            for line in self.renderer.wrap_text(note, width, font_size=14):
                self.renderer.draw_text(screen, line, (x, y), font_size=14, color=(150, 150, 170))
                y += 17

    def _render_view_buttons(self, screen, player, right_x):
        """The look-only sheet's buttons: Gear, Compare and Close along the top in the usual places, and their party
        down the right column, the one on show in gold."""
        sm = self.state_manager
        self.renderer.draw_button(screen, self.gear_button, "Gear")
        self.renderer.draw_button(screen, self.skills_button, "Compare")
        self.renderer.draw_button(screen, self.close_button, "Close")
        members = list(getattr(sm.get_party(), "members", []) or [])
        self.member_rects = []
        if len(members) < 2:
            return
        owner = members[0].name
        self.renderer.draw_text(screen, f"{owner}'s party", (right_x, PRESTIGE_LABEL_Y), font_size=16,
                                color=COLOR_LIGHT_GRAY)
        y = PRESTIGE_Y
        for m in members:
            rect = pygame.Rect(right_x, y, 260, 44)
            label = self.renderer.truncate(f"{m.name}, level {m.level}", rect.width - 24)
            self.renderer.draw_button(screen, rect, label, text_color=COLOR_GOLD if m is player else None)
            self.member_rects.append((rect, m))
            y += 52

    @staticmethod
    def _companion_state(player):
        """GameState.TOTEM for a Shaman, GameState.PET for a class with pets, or None."""
        from core.class_names import class_key
        if player is None:
            return None
        if class_key(player.char_class) == "shaman":
            return GameState.TOTEM
        from ui.screens.pet_screen import PetScreen
        if PetScreen._pet_type_for_class(None, player.char_class) or PetScreen.own_summons(player):
            return GameState.PET     # a recruit's own animal counts too (Taras's Kashtan, Rhys's Tegan)
        return None

    def _draw_panel_bg(self, screen, x, y, w, h):
        """Subtle panel background + border so each column reads as a
        distinct card instead of three blocks of text floating on the
        same background - cheap visual polish, no new assets needed."""
        rect = pygame.Rect(x - 12, y, w + 24, h)
        self.renderer.draw_rect(screen, rect, (22, 22, 28))
        self.renderer.draw_rect(screen, rect, (70, 70, 80), fill=False)

    def _draw_divider(self, screen, x, y, w):
        """Thin gold-tinted rule between sections within a column."""
        pygame.draw.line(screen, (90, 75, 40), (x, y), (x + w, y), 1)

    def _draw_stat_tooltip(self, screen, player, mouse_pos):
        """Explain what a hovered core stat actually does for this character."""
        hovered = None
        for stat_name, rect in self.core_stat_rects:
            if rect.collidepoint(mouse_pos):
                hovered = stat_name
                break
        if not hovered:
            return

        if hovered in ("mana_per_turn", "hp5"):
            from ui.stat_tooltips import stat_tooltip
            self._draw_tooltip_lines(screen, [t for t, _kind in stat_tooltip(player, hovered)], mouse_pos)
            return
        lines = player.get_stat_contributions(hovered)
        if not lines:
            return
        self._draw_tooltip_lines(screen, [hovered.capitalize()] + lines, mouse_pos)

    def _draw_tooltip_lines(self, screen, lines, mouse_pos):
        """A title and what's under it, in a box by the mouse."""
        import textwrap
        lines = lines[:1] + [w for t in lines[1:] for w in (textwrap.wrap(t, 44, subsequent_indent=" " * (len(t) - len(t.lstrip()))) or [""])]
        box_w = 320
        box_h = 20 * len(lines) + 16
        x = min(mouse_pos[0] + 16, SCREEN_WIDTH - box_w - 10)
        y = min(mouse_pos[1] + 16, SCREEN_HEIGHT - box_h - 10)
        rect = pygame.Rect(x, y, box_w, box_h)

        self.renderer.draw_rect(screen, rect, (15, 15, 20))
        self.renderer.draw_rect(screen, rect, COLOR_GOLD, fill=False)

        ty = y + 8
        for i, line in enumerate(lines):
            self.renderer.draw_text(screen, line, (x + 10, ty),
                                    color=COLOR_GOLD if i == 0 else COLOR_WHITE)
            ty += 20
